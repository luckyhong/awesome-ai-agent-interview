"""D11: a small allowlisted read-only tool boundary for synthetic data."""
from dataclasses import dataclass
import json
from pathlib import Path
import re

from .documents import IDENTITIES, _object, load_documents
from .evidence import answer

PROGRESS_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week3_progress.json"
COURSES = frozenset({"A", "B"})
TOOL_NAMES = frozenset({"get_rule", "get_progress"})
# This grammar is for the controlled bilingual teaching corpus only. Matching
# both languages prevents a silent discrepancy between policy translations.
EXAM_RULE = re.compile(
    r"课程 ([A-Z]) 证书规则：完成 ([0-9]{1,3}) 节且考试达到 ([0-9]{1,3}) 分。 "
    r"Course \1 certificate rule: complete \2 lessons and score at least \3\."
)
NO_EXAM_RULE = re.compile(
    r"课程 ([A-Z]) 证书规则：完成 ([0-9]{1,3}) 节，无需考试。 "
    r"Course \1 certificate rule: complete \2 lessons; no exam required\."
)


@dataclass(frozen=True)
class Progress:
    identity: str
    course: str
    completed: int
    total: int
    score: int | None


def load_progress(path=PROGRESS_PATH):
    raise NotImplementedError("TODO: load_progress")


def validate_tool(name, arguments):
    raise NotImplementedError("TODO: validate_tool")


def parse_rule(text, course):
    raise NotImplementedError("TODO: parse_rule")


def valid_observation(name, course, result):
    raise NotImplementedError("TODO: valid_observation")


def tool_error(code):
    return {"status": "error", "error_code": code, "data": None}


class ToolSession:
    """Trusted fixture identity supplied at construction, never in model args."""

    def __init__(self, identity, *, documents=None, records=None):
        if not isinstance(identity, str) or identity not in IDENTITIES:
            raise ValueError("unknown fixture identity")
        self.identity = identity
        self.documents = load_documents() if documents is None else tuple(documents)
        self.records = load_progress() if records is None else tuple(records)
        self.calls = 0

    def _rule(self, course):
        raise NotImplementedError("TODO: _rule")

    def _progress(self, course):
        # Model-provided identity is never accepted. No cross-subject lookup.
        raise NotImplementedError("TODO: _progress")

    def execute(self, name, arguments):
        raise NotImplementedError("TODO: execute")
