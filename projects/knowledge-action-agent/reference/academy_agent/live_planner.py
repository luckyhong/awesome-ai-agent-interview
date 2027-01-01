"""Optional D27 live function-call planner for a fixed synthetic read-only task.

Each request is a fresh stateless decision over a minimal observation summary.
No actual account data, credentials in prompts, writes, or automatic retries.
"""
import argparse
import json
import os
import time

from .agent_loop import FINISH, call, run_agent
from .live import https_exchange, _envelope
from .models import ModelFailure
from .tools import ToolSession, TOOL_NAMES
from .validation import unique_object, reject_constant

ACTIONS = {"get_rule": "Read the current certificate rule.",
           "get_progress": "Read the current synthetic learner progress.",
           "finish": "End the read-only task when both observations are available."}
SCHEMA = {"type":"object","properties":{},"required":[],"additionalProperties":False}


class LivePlanner:
    def __init__(self, api_key, model_id, *, exchange=https_exchange):
        if (not isinstance(api_key,str) or not api_key or len(api_key)>1024
                or any(not 33<=ord(c)<=126 for c in api_key)
                or not isinstance(model_id,str) or not 1<=len(model_id)<=120
                or any(not 33<=ord(c)<=126 for c in model_id)):
            raise ModelFailure("configuration",attempted=False)
        self.key,self.model_id,self.exchange=api_key,model_id,exchange
        self.attempts=0
        self.usage=[]

    def decide(self, view):
        if self.attempts>=4:
            raise ModelFailure("budget_exhausted",attempted=False)
        course=view["pinned"]["course"]
        if course not in ("A","B"):
            raise ModelFailure("configuration",attempted=False)
        # Explicitly minimize egress: never transmit raw documents, grades,
        # identity, prompts, tool arguments, or arbitrary observation content.
        observed=sorted({g["call"]["tool"] for g in view["groups"]
                         if g["call"]["tool"] in TOOL_NAMES and g["result"]["status"]=="ok"})
        data={"course":course,"successful_reads":observed}
        payload={"model":self.model_id,"store":False,"max_output_tokens":512,
                 "instructions":"Choose the next action for the synthetic certificate task. Read each missing source, then finish. The application evaluates observed facts. Do not invent facts.",
                 "input":json.dumps(data),"tool_choice":"required","parallel_tool_calls":False,
                 "tools":[{"type":"function","name":name,"description":description,
                           "strict":True,"parameters":SCHEMA} for name,description in ACTIONS.items()]}
        self.attempts+=1
        self.usage.append(None) # unknown unless a valid provider response reports it
        status,_,raw=self.exchange(json.dumps(payload).encode("utf-8"),
                                   {"Authorization":"Bearer "+self.key,"Content-Type":"application/json"},10)
        if status!=200:
            raise ModelFailure("provider_error")
        reply=_envelope(raw)
        u=reply.get("usage")
        if isinstance(u,dict) and all(type(u.get(k)) is int and u[k]>=0 for k in ("input_tokens","output_tokens")):
            self.usage[-1]={k:u[k] for k in ("input_tokens","output_tokens")}
        if reply.get("status")!="completed" or not isinstance(reply.get("output"),list):
            raise ModelFailure("invalid_response")
        items=[i for i in reply["output"] if isinstance(i,dict) and i.get("type")=="function_call"]
        if len(items)!=1 or any(not isinstance(i,dict) or i.get("type") not in ("function_call","reasoning")
                               for i in reply["output"]):
            raise ModelFailure("invalid_response")
        item=items[0]
        if (item.get("name") not in ACTIONS or not isinstance(item.get("arguments"),str)
                or not isinstance(item.get("call_id"),str) or not 1<=len(item["call_id"])<=256
                or item.get("status","completed")!="completed"):
            raise ModelFailure("invalid_response")
        args=json.loads(item["arguments"],object_pairs_hook=unique_object,parse_constant=reject_constant)
        if args!={}: # application, not the model, supplies the fixed course
            raise ModelFailure("invalid_response")
        return FINISH if item["name"]=="finish" else call(item["name"],course)

    def reported_usage(self):
        if not self.usage or any(u is None for u in self.usage):
            return None
        return {k:sum(u[k] for u in self.usage) for k in ("input_tokens","output_tokens")}


def compare(planner, identity):
    if identity not in ("alice","bob"):
        raise ValueError("fixed teaching case only")
    question="Can I get the Course A certificate?"
    fixed=run_agent(question,ToolSession(identity))
    start=time.perf_counter()
    actual=run_agent(question,ToolSession(identity),planner,model_budget=4,tool_budget=2)
    elapsed=round((time.perf_counter()-start)*1000,3)
    return {"model":planner.model_id,"case":identity,"baseline_status":fixed["status"],
            "baseline_eligible":fixed["eligible"],"status":actual["status"],"eligible":actual["eligible"],
            "matches_local":actual["status"]=="answer" and actual["eligible"] is fixed["eligible"],
            "transport_attempts":planner.attempts,"tool_calls":actual["tool_calls"],
            "elapsed_ms":elapsed,"provider_reported_usage":planner.reported_usage(),
            "provider_cost":None}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",required=True,help="explicit Responses model supporting custom functions")
    p.add_argument("--case",choices=("alice","bob"),default="alice")
    p.add_argument("--accept-cost",action="store_true")
    a=p.parse_args()
    if not a.accept_cost:
        p.error("explicit cost consent required; at most four requests, no retries")
    try:
        planner=LivePlanner(os.environ.get("OPENAI_API_KEY"),a.model)
    except ModelFailure:
        p.error("missing or invalid model configuration")
    report=compare(planner,a.case)
    report["mode"]="optional_provider_function_call"
    print(json.dumps(report,indent=2))
    return 0 if report["matches_local"] else 1


if __name__=="__main__":
    raise SystemExit(main())
