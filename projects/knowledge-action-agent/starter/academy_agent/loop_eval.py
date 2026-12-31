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
    raise NotImplementedError("TODO: evaluate")
