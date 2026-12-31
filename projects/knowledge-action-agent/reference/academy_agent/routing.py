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
    question = validate_question(question).strip()
    if not POLICY.search(question):
        return Route("abstain")
    courses = {match.upper() for match in COURSE.findall(question)}
    if len(courses) != 1:
        return Route("clarify")
    course = next(iter(courses))
    if course not in COURSES:
        return Route("abstain")
    if RULE.fullmatch(question):
        return Route("policy", course)
    if ELIGIBILITY.fullmatch(question):
        return Route("eligibility", course)
    return Route("abstain")


def execute_scoped(session, course, name, arguments):
    code = validate_tool(name, arguments)
    if code:
        return tool_error(code)
    # A permitted tool does not imply permission for every resource.
    if not isinstance(course, str) or course not in COURSES or arguments["course"] != course:
        return tool_error("scope_denied")
    return session.execute(name, arguments)
