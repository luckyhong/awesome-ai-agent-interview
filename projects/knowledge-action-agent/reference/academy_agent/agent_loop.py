"""D13–D15: model proposals, scoped execution, observations, explicit exit."""
import copy
import json

from .contracts import validate_question
from .validation import unique_object, reject_constant
from .evidence import answer
from .routing import route_question, execute_scoped
from .stage import STAGE
from .tools import validate_tool, TOOL_NAMES


def parse_decision(raw):
    if not isinstance(raw, str) or not 1 <= len(raw.encode("utf-8")) <= 4096:
        raise ValueError("invalid decision size")
    data = json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)
    json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf-8")
    if not isinstance(data, dict):
        raise ValueError("invalid decision")
    if data == {"kind": "finish"}:
        return data
    if set(data) != {"kind", "tool", "arguments"} or data["kind"] != "call":
        raise ValueError("invalid decision shape")
    return data


def call(tool, course):
    return json.dumps({"kind": "call", "tool": tool, "arguments": {"course": course}})


FINISH = '{"kind":"finish"}'


class FixturePlanner:
    """A deterministic planner that sees the actual returned observations."""

    def decide(self, view):
        course = view["pinned"]["course"]
        observed = {g["call"]["tool"] for g in view["groups"] if g["result"]["status"] == "ok"}
        if "get_rule" not in observed:
            return call("get_rule", course)
        if "get_progress" not in observed:
            return call("get_progress", course)
        return FINISH


class ScriptedPlanner:
    """Explicit sequence for testing bad proposals, failures and termination."""

    def __init__(self, replies):
        self.replies = iter(replies)
        self.views = []

    def decide(self, view):
        self.views.append(copy.deepcopy(view))
        return next(self.replies, FINISH)


def eligibility(groups, course):
    """Compute from observed tool data, never model-provided eligibility."""
    observed = {}
    for group in groups:
        if group["result"]["status"] == "ok":
            data = group["result"]["data"]
            if data.get("course") == course:
                observed[group["call"]["tool"]] = data
    if set(observed) != {"get_rule", "get_progress"}:
        return "abstain", "insufficient_evidence", None, None
    rule, progress = observed["get_rule"], observed["get_progress"]
    if rule["required_score"] is not None and progress["score"] is None:
        return "abstain", "missing_score", None, None
    if rule["required_lessons"] > progress["total"]:
        return "abstain", "inconsistent_evidence", None, None
    eligible = progress["completed"] >= rule["required_lessons"] and (
        rule["required_score"] is None or progress["score"] >= rule["required_score"])
    return "answer", ("eligible" if eligible else "requirements_not_met"), eligible, observed


def _view(pinned, groups, limit):
    if STAGE >= 14:
        from .history import build_context, ContextBudgetError
        try:
            return build_context(pinned, groups, limit)
        except ContextBudgetError:
            return None
    return copy.deepcopy({"pinned": pinned, "groups": groups})


def _stalled(groups):
    if STAGE >= 15:
        from .loop_guard import stalled
        return stalled(groups)
    return False


def run_agent(question, session, model=None, *, model_budget=5, tool_budget=4, context_limit=3000):
    """Bounded local task. No external model, network or writes."""
    if (type(model_budget) is not int or not 0 <= model_budget <= 8
            or type(tool_budget) is not int or not 0 <= tool_budget <= 6
            or type(context_limit) is not int or not 1 <= context_limit <= 12000):
        raise ValueError("invalid budget")
    question = validate_question(question)
    route = route_question(question)
    start_calls = session.calls
    model_calls, groups, events = 0, [], []

    def result(status, reason, eligible=None, facts=None, policy=None):
        return {"status": status, "reason": reason, "eligible": eligible,
                "mode": "scripted_readonly_fixture", "verified": False,
                "model_calls": model_calls, "tool_calls": session.calls - start_calls,
                "facts": facts, "policy": policy, "events": events}

    if route.kind == "clarify":
        return result("clarify", "specify_one_course")
    if route.kind == "abstain":
        return result("abstain", "unsupported_intent")
    if route.kind == "policy":
        # Existing D10 evidence path, without the action loop.
        policy = answer(session.documents, session.identity, question)
        return result(policy["status"], "policy_lookup", policy=policy)

    model = FixturePlanner() if model is None else model
    pinned = {"identity": session.identity, "course": route.course,
              "task": "eligibility", "allowed_tools": sorted(TOOL_NAMES),
              "constraints": "read-only; same course; identity fixed; finish requires observed data"}
    while model_calls < model_budget:
        view = _view(pinned, groups, context_limit)
        if view is None:
            # A known context budget failure does not call the planner.
            return result("error", "context_budget")
        model_calls += 1
        try:
            raw = model.decide(view)
        except Exception:
            return result("error", "model_failure")
        try:
            decision = parse_decision(raw)
        except (ValueError, TypeError, UnicodeError, RecursionError):
            return result("error", "invalid_decision")
        if decision["kind"] == "finish":
            status, reason, eligible, facts = eligibility(groups, route.course)
            events.append({"event": "finish", "status": status, "reason": reason})
            return result(status, reason, eligible, facts)

        name, arguments = decision["tool"], decision["arguments"]
        code = validate_tool(name, arguments)
        if code:
            return result("error", code)
        if arguments["course"] != route.course:
            return result("error", "scope_denied")
        if session.calls - start_calls >= tool_budget:
            return result("error", "tool_budget_exhausted")
        observed = execute_scoped(session, route.course, name, arguments)
        # Calls and observations form an atomic group; save a copy for the ledger.
        group = {"call": {"tool": name, "arguments": copy.deepcopy(arguments)},
                 "result": copy.deepcopy(observed)}
        groups.append(group)
        events.append({"event": "observation", "tool": name, "course": route.course,
                       "status": observed["status"], "error_code": observed["error_code"]})
        if observed["status"] != "ok":
            if observed["error_code"] == "evidence_missing":
                return result("abstain", "evidence_missing")
            return result("error", observed["error_code"])
        if _stalled(groups):
            return result("error", "no_progress")
    return result("error", "model_budget_exhausted")
