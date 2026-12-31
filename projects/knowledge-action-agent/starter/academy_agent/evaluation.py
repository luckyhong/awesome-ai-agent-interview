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
    # TODO D05: evaluate the frozen case set; fail closed
    raise NotImplementedError('D05: evaluate the frozen case set; fail closed')
