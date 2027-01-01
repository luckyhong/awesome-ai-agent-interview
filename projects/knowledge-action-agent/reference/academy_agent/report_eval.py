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
    if data is None:
        from .documents import _object
        data=json.loads(EVAL_PATH.read_text(encoding="utf-8"),object_pairs_hook=_object)
    if (not isinstance(data,dict) or set(data)!={"schema","cases"} or data["schema"]!="week4-eval-v1"
            or not isinstance(data["cases"],list) or len(data["cases"])!=len(CASES)):
        raise ValueError("invalid baseline")
    results=[]
    with tempfile.TemporaryDirectory(prefix="academy report eval ") as tmp:
        for i,(case,name) in enumerate(zip(data["cases"],CASES),1):
            if (not isinstance(case,dict) or set(case)!={"id","scenario","outcome","rows"}
                    or case["id"]!=f"W4-{i:02d}" or case["scenario"]!=name
                    or not isinstance(case["outcome"],str) or not isinstance(case["rows"],list)
                    or len(case["rows"])!=3 or any(type(n) is not int or n<0 for n in case["rows"])):
                raise ValueError("invalid case")
            actual=scenario(name,Path(tmp)/f"{i}.sqlite3")
            results.append({"id":case["id"],"actual":actual,
                            "passed":actual=={"outcome":case["outcome"],"rows":case["rows"]}})
    passed=sum(row["passed"] for row in results)
    return {"ok":passed==len(results),"passed":passed,"total":len(results),
            "live":"not_run","mode":"local_sqlite_fixture","cases":results}
