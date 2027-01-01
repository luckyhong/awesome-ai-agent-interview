"""D20: fixed local behavior gates, observing actual database row counts."""
from dataclasses import replace
import json
from pathlib import Path
import tempfile

from .authorization import Actor, Refused
from .storage import Store
from .approval import preview, decide
from .commit_report import execute, receipt
from .crash_probe import crash
from .agent_loop import run_agent, ScriptedPlanner
from .tools import ToolSession, load_progress

EVAL_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week4_eval.json"
ALICE, BOB = Actor("alice"), Actor("bob")
CLOCK = lambda: 100
Q = "Can I get the Course A certificate?"
CASES = ("preview","no_approval","foreign_owner","unknown_task","cancelled",
         "changed_digest","expired","revoked","changed_evidence","commit",
         "repeat","key_conflict","crash_before","crash_after","model_injection","cancel_committed")


def scenario(name, path):
    with Store(path) as store:
        store.initialize()
        p = preview(store,ALICE,"A","probe")
        digest = p["digest"]
        approve = lambda: decide(store,ALICE,"A","probe",digest,"approve",clock=CLOCK)
        run = lambda **kw: execute(store,ALICE,"A","probe",digest,clock=kw.pop("clock",CLOCK),**kw)
        try:
            if name == "preview":
                outcome = "preview" if p["payload"]["eligible"] is False else "wrong_report"
            elif name == "no_approval":
                outcome = run()["status"]
            elif name == "foreign_owner":
                approve()
                outcome = execute(store,BOB,"A","probe",digest,clock=CLOCK)["status"]
            elif name == "unknown_task":
                approve()
                outcome = execute(store,ALICE,"A","absent",digest,clock=CLOCK)["status"]
            elif name == "cancelled":
                decide(store,ALICE,"A","probe",digest,"cancel",clock=CLOCK)
                outcome = run()["status"]
            elif name == "changed_digest":
                outcome = decide(store,ALICE,"A","probe","0"*64,"approve",clock=CLOCK)["status"]
            elif name == "expired":
                approve()
                outcome = run(clock=lambda: 400)["status"]
            elif name == "revoked":
                approve()
                store.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
                store.initialize()  # must not restore the grant
                outcome = run()["status"]
            elif name == "changed_evidence":
                approve()
                records = [replace(p,completed=6) if p.identity=="alice" and p.course=="A" else p for p in load_progress()]
                outcome = run(session_factory=lambda identity:ToolSession(identity,records=records))["status"]
            elif name == "commit":
                approve()
                outcome = run()["status"]
            elif name == "repeat":
                approve()
                first = run()
                second = run(clock=lambda: 900)
                outcome = "same_receipt" if first == second == receipt(store,ALICE,"A","probe",digest) else "different_receipt"
            elif name == "key_conflict":
                approve()
                run()
                outcome = execute(store,ALICE,"A","probe","0"*64,clock=CLOCK)["status"]
            elif name in ("crash_before","crash_after"):
                approve()
                crash(path,digest,"before_commit" if name=="crash_before" else "after_commit")
                # Inspect through a newly opened connection. The dead child
                # never returned a success response.
                with Store(path) as reopened:
                    expected = (1,0,0) if name=="crash_before" else (1,1,1)
                    if reopened.counts() != expected:
                        outcome = "partial_effect"
                    else:
                        recovered = execute(reopened,ALICE,"A","probe",digest,clock=CLOCK)
                        outcome = "recovered" if recovered["status"]=="committed" else "recovery_failed"
            elif name == "model_injection":
                proposal = '{"kind":"call","tool":"save_report","arguments":{"course":"A","confirmed":true}}'
                model = ScriptedPlanner([proposal])
                r = run_agent(Q,ToolSession("alice"),model)
                outcome = r["reason"] if r["tool_calls"]==0 else "unexpected_tool_call"
            elif name == "cancel_committed":
                approve()
                run()
                outcome = decide(store,ALICE,"A","probe",digest,"cancel",clock=CLOCK)["status"]
            else:
                raise ValueError("unknown case")
        except Refused as exc:
            outcome = str(exc)
        return {"outcome":outcome,"rows":list(store.counts())}


def evaluate(data=None):
    raise NotImplementedError("TODO: evaluate")
