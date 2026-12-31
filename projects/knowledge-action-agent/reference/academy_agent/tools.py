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
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_object)
    if (not isinstance(data, dict) or set(data) != {"schema", "records"}
            or data["schema"] != "week3-progress-v1" or not isinstance(data["records"], list)):
        raise ValueError("invalid progress fixture")
    records, seen = [], set()
    for row in data["records"]:
        if not isinstance(row, dict) or set(row) != {"identity", "course", "completed", "total", "score"}:
            raise ValueError("invalid progress record")
        identity, course, completed, total, score = (
            row[k] for k in ("identity", "course", "completed", "total", "score"))
        if (not isinstance(identity, str) or identity not in IDENTITIES
                or not isinstance(course, str) or course not in COURSES
                or type(completed) is not int or type(total) is not int
                or not 0 <= completed <= total <= 100 or total < 1
                or (score is not None and (type(score) is not int or not 0 <= score <= 100))
                or (identity, course) in seen):
            raise ValueError("invalid or duplicate progress record")
        seen.add((identity, course))
        records.append(Progress(identity, course, completed, total, score))
    return tuple(records)


def validate_tool(name, arguments):
    """Return a fixed error code or None, before any handler runs."""
    if not isinstance(name, str) or name not in TOOL_NAMES:
        return "unknown_tool"
    if (not isinstance(arguments, dict) or set(arguments) != {"course"}
            or not isinstance(arguments["course"], str) or arguments["course"] not in COURSES):
        return "invalid_arguments"
    return None


def parse_rule(text, course):
    """Parse only a complete policy in the controlled, bilingual fixture."""
    match = EXAM_RULE.fullmatch(text)
    if match:
        label, lessons, score = match.groups()
        required_score = int(score)
    else:
        match = NO_EXAM_RULE.fullmatch(text)
        if not match:
            return None
        label, lessons = match.groups()
        required_score = None
    required_lessons = int(lessons)
    if label != course or not 1 <= required_lessons <= 100 or (
            required_score is not None and not 0 <= required_score <= 100):
        return None
    return {"required_lessons": required_lessons, "required_score": required_score}


def valid_observation(name, course, result):
    """Treat even a handler response as data; reject malformed observations."""
    if not isinstance(result, dict) or set(result) != {"status", "error_code", "data"}:
        return False
    if result["status"] == "error":
        return result["error_code"] in ("evidence_missing", "tool_failure") and result["data"] is None
    data = result["data"]
    if result["status"] != "ok" or result["error_code"] is not None or not isinstance(data, dict) or data.get("course") != course:
        return False
    if name == "get_rule":
        if set(data) != {"course", "required_lessons", "required_score", "citation"}:
            return False
        c = data["citation"]
        if (type(data["required_lessons"]) is not int or not 1 <= data["required_lessons"] <= 100
                or (data["required_score"] is not None and (type(data["required_score"]) is not int
                    or not 0 <= data["required_score"] <= 100))
                or not isinstance(c, dict) or set(c) != {"doc_id", "version", "paragraph", "start", "end", "chunk_id"}):
            return False
        return (c["doc_id"] == f"course-{course.lower()}-policy"
                and type(c["version"]) is int and c["version"] > 0
                and type(c["paragraph"]) is int and c["paragraph"] == 0
                and type(c["start"]) is int and c["start"] == 0
                and type(c["end"]) is int and 0 < c["end"] <= 160
                and c["chunk_id"] == f'{c["doc_id"]}@{c["version"]}:0:0-{c["end"]}')
    if name == "get_progress":
        if set(data) != {"course", "completed", "total", "score", "source"}:
            return False
        return (type(data["completed"]) is int and type(data["total"]) is int
                and 0 <= data["completed"] <= data["total"] <= 100 and data["total"] > 0
                and (data["score"] is None or (type(data["score"]) is int and 0 <= data["score"] <= 100))
                and data["source"] == "week3-progress-v1")
    return False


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
        result = answer(self.documents, self.identity, f"Course {course} certificate rule")
        if result["status"] != "answer":
            return tool_error("evidence_missing")
        rule = parse_rule(result["message"], course)
        if rule is None or len(result["citations"]) != 1:
            return tool_error("evidence_missing")
        return {"status": "ok", "error_code": None, "data": {
            "course": course, **rule, "citation": result["citations"][0]}}

    def _progress(self, course):
        # Model-provided identity is never accepted. No cross-subject lookup.
        matches = [p for p in self.records if p.identity == self.identity and p.course == course]
        if len(matches) != 1:
            return tool_error("evidence_missing")
        p = matches[0]
        return {"status": "ok", "error_code": None, "data": {
            "course": p.course, "completed": p.completed, "total": p.total, "score": p.score,
            "source": "week3-progress-v1"}}

    def execute(self, name, arguments):
        code = validate_tool(name, arguments)
        if code is not None:
            return tool_error(code)
        # Fixed dispatch table. Count only actual handler invocations, including failures.
        handler = {"get_rule": self._rule, "get_progress": self._progress}[name]
        self.calls += 1
        try:
            result = handler(arguments["course"])
            if not valid_observation(name, arguments["course"], result):
                return tool_error("invalid_observation")
            return result
        except Exception:
            # No raw exceptions, secrets or fake observations leave this boundary.
            return tool_error("tool_failure")
