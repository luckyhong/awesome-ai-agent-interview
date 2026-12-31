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
    raise NotImplementedError("TODO: parse_decision")


def call(tool, course):
    return json.dumps({"kind": "call", "tool": tool, "arguments": {"course": course}})


FINISH = '{"kind":"finish"}'


class FixturePlanner:
    """A deterministic planner that sees the actual returned observations."""

    def decide(self, view):
        raise NotImplementedError("TODO: decide")


class ScriptedPlanner:
    """Explicit sequence for testing bad proposals, failures and termination."""

    def __init__(self, replies):
        self.replies = iter(replies)
        self.views = []

    def decide(self, view):
        self.views.append(copy.deepcopy(view))
        return next(self.replies, FINISH)


def eligibility(groups, course):
    raise NotImplementedError("TODO: eligibility")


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
    # TODO D13: loop while model calls remain.
    # 1. Build the model view; a failure returns context_budget without a call.
    # 2. Increment model_calls, obtain raw decision, parse it strictly.
    # 3. Finish only via eligibility(groups, route.course).
    # 4. Validate tool and scope, then check tool attempt budget, then dispatch.
    # 5. Append one complete call/result group and one allowlisted observation event.
    # 6. Stop on failed observation or _stalled(groups); otherwise continue.
    # 7. Exhausted model budget is an explicit error, not an answer.
    raise NotImplementedError("TODO: run_agent loop")
