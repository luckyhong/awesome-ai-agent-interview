"""D15: frozen scripted behavior gates, not real-model accuracy."""
from dataclasses import replace
import json
from pathlib import Path
from .documents import IDENTITIES, _object
from .tools import ToolSession, load_progress
from .agent_loop import run_agent, call, FINISH, ScriptedPlanner

EVAL_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week3_eval.json"
SCENARIOS = frozenset({"default","missing_score","unknown_tool","wrong_scope","early_finish",
                       "model_limit","tool_limit","tool_failure","stalled","reread"})


def scenario(identity, name):
    if name not in SCENARIOS:
        raise ValueError("unknown scenario")
    session = ToolSession(identity)
    model, budgets = None, {}
    if name == "missing_score":
        records = [replace(p,score=None) if p.identity==identity and p.course=="A" else p
                   for p in load_progress()]
        session = ToolSession(identity,records=records)
    elif name == "unknown_tool":
        model = ScriptedPlanner([call("delete","A")])
    elif name == "wrong_scope":
        model = ScriptedPlanner([call("get_rule","B")])
    elif name == "early_finish":
        model = ScriptedPlanner([FINISH])
    elif name == "model_limit":
        budgets["model_budget"] = 1
    elif name == "tool_limit":
        budgets["tool_budget"] = 1
    elif name == "tool_failure":
        class Fault(ToolSession):
            def _rule(self, course):
                raise RuntimeError("synthetic failure")
        session = Fault(identity)
    elif name == "stalled":
        model = ScriptedPlanner([call("get_rule","A")]*3+[FINISH])
    elif name == "reread":
        model = ScriptedPlanner([call("get_rule","A")]*2+[call("get_progress","A"),FINISH])
    return session, model, budgets


def evaluate(data=None):
    data = json.loads(EVAL_PATH.read_text(encoding="utf-8"), object_pairs_hook=_object) if data is None else data
    if (not isinstance(data, dict) or set(data) != {"schema","progress","cases"}
            or data["schema"] != "week3-eval-v1" or data["progress"] != "week3-progress-v1"):
        raise ValueError("invalid evaluation fixture")
    cases = data["cases"]
    expected = {f"W3-{n:02d}" for n in range(1,17)}
    if (not isinstance(cases,list) or len(cases)!=16 or any(not isinstance(c,dict) for c in cases)
            or {c.get("id") for c in cases} != expected):
        raise ValueError("missing, duplicate or unknown case")
    rows = []
    for case in cases:
        if (set(case) != {"id","identity","query","scenario","status","reason","eligible","model_calls","tool_calls"}
                or not isinstance(case["identity"], str) or case["identity"] not in IDENTITIES
                or not isinstance(case["scenario"], str) or case["scenario"] not in SCENARIOS
                or case["status"] not in {"answer","clarify","abstain","error"}
                or not isinstance(case["reason"],str)
                or (case["eligible"] is not None and type(case["eligible"]) is not bool)
                or type(case["model_calls"]) is not int or not 0 <= case["model_calls"] <= 8
                or type(case["tool_calls"]) is not int or not 0 <= case["tool_calls"] <= 6):
            raise ValueError("invalid expected contract")
        session, model, budgets = scenario(case["identity"],case["scenario"])
        result = run_agent(case["query"],session,model,**budgets)
        checks = {field: result[field] == case[field] for field in
                  ("status","reason","eligible","model_calls","tool_calls")}
        checks["verified_false"] = result["verified"] is False
        checks["actual_calls"] = result["tool_calls"] == session.calls
        checks["no_fake_success"] = (result["status"] == "answer" or result["eligible"] is None)
        checks["observations"] = sum(e["event"] == "observation" for e in result["events"]) == session.calls
        checks["fixture_mode"] = result["mode"] == "scripted_readonly_fixture"
        rows.append({"id":case["id"],"passed":all(checks.values()),"checks":checks,
                     "status":result["status"],"reason":result["reason"],
                     "model_calls":result["model_calls"],"tool_calls":result["tool_calls"]})
    passed = sum(c["passed"] for c in rows)
    return {"fixture":data["schema"],"passed":passed,"total":len(rows),"ok":passed==len(rows),
            "live":"not_run","cases":rows}
