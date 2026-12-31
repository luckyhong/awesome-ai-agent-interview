"""D12: narrow intent routing and application-owned resource scope."""
from dataclasses import dataclass
import re

from .contracts import validate_question
from .evidence import COURSE, POLICY, RULE
from .tools import COURSES, validate_tool, tool_error

ELIGIBILITY = re.compile(
    r"(?:can i get|am i eligible for) (?:the )?course\s+[a-z]\s+certificate[?？]?|"
    r"我(?:能|可以)(?:拿到?|获得)课程\s*[a-z]\s*(?:的)?证书(?:吗)?[?？]?|"
    r"我是否符合课程\s*[a-z]\s*(?:的)?证书资格[?？]?", re.I)


@dataclass(frozen=True)
class Route:
    kind: str
    course: str | None = None


def route_question(question):
    raise NotImplementedError("TODO: route_question")


def execute_scoped(session, course, name, arguments):
    raise NotImplementedError("TODO: execute_scoped")
