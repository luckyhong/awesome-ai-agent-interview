"""D02: transport-independent model contract and repeatable local fixtures."""
from dataclasses import dataclass
from typing import Protocol
import json
from pathlib import Path

FIXTURE_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "questions.json"


@dataclass(frozen=True)
class RawReply:
    text: str
    usage: dict[str, int] | None = None


class ModelFailure(Exception):
    def __init__(self, code, retry_after=None, *, attempted=True):
        super().__init__(code)
        self.code = code
        self.retry_after = retry_after
        self.attempted = attempted


class Model(Protocol):
    def complete(self, question: str, timeout: float) -> RawReply: ...


def key(question):
    return question.strip().casefold()


def load_fixture():
    payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    return payload["version"], {key(q): reply for q, reply in payload["questions"].items()}


class FixtureModel:
    """No network. Match an authored sample or abstain."""
    def __init__(self, answers=None):
        self.answers = load_fixture()[1] if answers is None else answers
        self.calls = []

    def complete(self, question, timeout):
        self.calls.append((question, timeout))
        reply = self.answers.get(key(question), {
            "kind": "abstain",
            "text": "No matching teaching fixture. I cannot verify an answer.",
        })
        return RawReply(json.dumps(reply, ensure_ascii=False))


class ScriptedModel:
    """A test double, not a provider. Calls can be counted after failures."""
    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = []

    def complete(self, question, timeout):
        self.calls.append((question, timeout))
        if not self.outcomes:
            raise ModelFailure("model_error")
        value = self.outcomes.pop(0)
        if isinstance(value, Exception):
            raise value
        return value
