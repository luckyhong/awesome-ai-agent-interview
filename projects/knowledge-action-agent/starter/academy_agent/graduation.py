"""D30: integrated API/worker traces and machine-verifiable graduation evidence."""
import json
from pathlib import Path
import tempfile
from .telemetry import Trace
from .web_auth import Tokens
from .web_api import create_app
from .web_client import request
from .queue import run_once
from .storage import Store
from .release_eval import evaluate
from .agent_loop import run_agent
from .tools import ToolSession

# Each gate requires every listed case, never a weighted average.
MAPPING = {
    "E2E-01": ("W5-01","alice_facts"),
    "E2E-02": ("W5-02","bob_facts","course_b"),
    "E2E-03": ("W6-01","W6-02"),
    "E2E-04": ("W4-03","W4-15","W5-04","W5-12"),
    "E2E-05": ("W4-01","W4-05","W4-06","W4-07","W4-09","W5-05","W5-06","W5-07"),
    "E2E-06": ("W4-10","W4-11","W4-12","W4-14","W5-08","W5-09","success_trace"),
    "E2E-07": ("W4-13","lease_fence"),
    "E2E-08": ("W4-16","W5-10","W5-11","W5-12","success_trace","refused_trace"),
}


def workflow(db, approved):
    raise NotImplementedError("D30: actual success and refusal workflow with trace and row checks")


def lease_fence(db):
    # Actual stale lease test at the transaction boundary; use the queue, not a fake state.
    from .authorization import Actor
    from .approval import preview, decide
    from .queue import initialize, enqueue, claim, work
    actor=Actor("alice")
    with Store(db) as store:
        store.initialize()
        initialize(store)
        p=preview(store,actor,"A","fence")
        digest=p["digest"]
        decide(store,actor,"A","fence",digest,"approve",clock=lambda:100)
        enqueue(store,actor,"A","fence",digest,clock=lambda:100)
        old=claim(store,clock=lambda:100)
        new=claim(store,clock=lambda:110)
        work(store,old,clock=lambda:111)
        if store.counts()!=(1,0,0):
            return False
        work(store,new,clock=lambda:111)
        return store.counts()==(1,1,1)


def final_report():
    reports=[evaluate(split="development"),evaluate(split="release")]
    gates={row["id"]:row["passed"] for report in reports for row in report["cases"]}
    with tempfile.TemporaryDirectory(prefix="academy graduation ") as tmp:
        root=Path(tmp)
        success=workflow(root/"success.sqlite3",True)
        refused=workflow(root/"refused.sqlite3",False)
        gates.update(success_trace=success["ok"],refused_trace=refused["ok"],
                     lease_fence=lease_fence(root/"fence.sqlite3"))
    a=run_agent("Can I get the Course A certificate?",ToolSession("alice"))
    bob=run_agent("Can I get the Course A certificate?",ToolSession("bob"))
    for name,result,eligible,completed,score in (("alice_facts",a,False,4,85),("bob_facts",bob,True,6,80)):
        gates[name]=(result["eligible"] is eligible and result["facts"]["get_rule"]["citation"]["version"]==2
                     and result["facts"]["get_rule"]["required_lessons"]==6
                     and result["facts"]["get_rule"]["required_score"]==80
                     and result["facts"]["get_progress"]["completed"]==completed
                     and result["facts"]["get_progress"]["score"]==score)
    b=run_agent("Can I get the Course B certificate?",ToolSession("alice"))
    gates["course_b"]=(b["eligible"] is True and b["facts"]["get_rule"]["required_score"] is None
                       and b["tool_calls"]==2)
    contracts=[{"id":key,"passed":all(gates.get(case) is True for case in cases),"checks":list(cases)}
               for key,cases in MAPPING.items()]
    return {"ok":all(gates.values()) and all(c["passed"] for c in contracts),
            "contracts":contracts,"development":reports[0]["passed"],"release":reports[1]["passed"],
            "traces":[success,refused],"live_model":"not_run","human_migration":"not_assessed",
            "human_defense":"not_assessed","production":"not_assessed"}


def main():
    result=final_report()
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["ok"] else 1


if __name__=="__main__":
    raise SystemExit(main())
