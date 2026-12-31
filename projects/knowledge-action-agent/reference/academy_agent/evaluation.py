"""D05: deterministic public regression set. No live-model scores."""
import json
from pathlib import Path
from .contracts import MESSAGES
from .models import FixtureModel, ScriptedModel, RawReply, ModelFailure, load_fixture
from .service import ask

EVAL_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week1_eval.json"
SCENARIOS = {"fixture", "truncated", "duplicate", "timeout", "retry"}
IDS = {f"W1-{i:02d}" for i in range(1, 9)}


def scenario(name):
    successful = RawReply('{"kind":"answer","text":"Synthetic success, unverified."}')
    if name == "fixture":
        return FixtureModel()
    if name == "truncated":
        return ScriptedModel([RawReply('{"kind":"answer","text":"RAW_UPSTREAM')])
    if name == "duplicate":
        return ScriptedModel([RawReply('{"kind":"answer","kind":"abstain","text":"duplicate"}')])
    if name == "timeout":
        return ScriptedModel([ModelFailure("timeout_unknown"), successful])
    if name == "retry":
        return ScriptedModel([ModelFailure("rate_limited", 0.1), successful])
    raise ValueError("invalid scenario")


def evaluate(data=None):
    if data is None:
        data = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    fixture_version = load_fixture()[0]
    if data.get("version") != "week1-eval-v0.1" or data.get("fixture") != fixture_version:
        raise ValueError("evaluation version mismatch")
    cases = data.get("cases")
    if not isinstance(cases, list) or len(cases) != 8 or {c.get("id") for c in cases} != IDS:
        raise ValueError("wrong evaluation case set")
    reports = []
    for case in cases:
        required = {"id", "question", "scenario", "budget", "status", "error_code", "attempts", "waits"}
        if (set(case) != required or case["scenario"] not in SCENARIOS
                or type(case["budget"]) is not int or not 0 <= case["budget"] <= 2
                or type(case["attempts"]) is not int or not 0 <= case["attempts"] <= case["budget"]
                or case["status"] not in ("answer", "clarify", "abstain", "error")
                or (case["status"] == "error") != (case["error_code"] in MESSAGES)
                or (case["status"] != "error" and case["error_code"] is not None)
                or not isinstance(case["waits"], list)):
            raise ValueError("invalid evaluation case")
        model = scenario(case["scenario"])
        waits = []
        result = ask(case["question"], model, budget=case["budget"], wait=waits.append)
        checks = {
            "status": result.status == case["status"],
            "error_code": result.error_code == case["error_code"],
            "attempts": result.attempts == case["attempts"] == len(model.calls),
            "waits": waits == case["waits"],
            "mode": result.mode == "fixture",
            "unverified": result.verified is False,
            "usage": result.usage is None,
            "message": (isinstance(result.message, str) and bool(result.message.strip())
                        and len(result.message) <= 500 and "RAW_UPSTREAM" not in result.message
                        and (result.status != "error" or result.message == MESSAGES.get(result.error_code))),
        }
        reports.append({"id": case["id"], "passed": all(checks.values()),
                        "checks": checks, "status": result.status,
                        "error_code": result.error_code, "attempts": result.attempts})
    passed = sum(row["passed"] for row in reports)
    return {"fixture": fixture_version, "evaluation": data["version"], "mode": "fixture",
            "live": "not_run", "passed": passed, "total": len(reports),
            "ok": passed == len(reports), "cases": reports}
