"""A deterministic Agent Loop with pause/resume and a step budget.

The model is a stub, the tools are in-memory callables. No network or real writes.
Run: python3 lab.py
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Request:
    tool: str
    value: str
    call_id: str


@dataclass
class State:
    steps: int = 0
    status: str = "ready"
    pending: Request | None = None
    history: list[tuple] = field(default_factory=list)
    seen: dict[str, tuple[Request, str]] = field(default_factory=dict)


def run(state, model, tools, requires_approval=frozenset(), budget=4, *, approved=None):
    """Resume the same state. Approval applies to the exact pending request.

    Returning a final string ends the loop; a Request proposes an action.
    This illustrates control flow, not crash-safe persistence or authentication.
    """
    if type(budget) is not int or budget < 1:
        raise ValueError("budget must be a positive integer")
    if state.status in {"done", "exhausted"}:
        return state.status

    def execute(req):
        if req.call_id in state.seen:
            old, result = state.seen[req.call_id]
            return result if old == req else "error: conflicting call id"
        if req.tool not in tools:
            return "error: unknown tool"
        try:
            result = str(tools[req.tool](req.value))
        except Exception:
            result = "error: tool failed"
        state.seen[req.call_id] = (req, result)
        return result

    if state.pending is not None:
        if approved is None:
            return "paused"
        if type(approved) is not bool:
            raise ValueError("approval must be a trusted boolean")
        req = state.pending
        state.pending = None
        state.history.append(("result", req.call_id, execute(req) if approved else "denied"))
        state.status = "ready"

    while state.steps < budget:
        state.steps += 1
        reply = model(tuple(state.history))
        if isinstance(reply, str):
            state.history.append(("final", reply))
            state.status = "done"
            return state.status
        if (not isinstance(reply, Request) or not isinstance(reply.call_id, str)
                or not reply.call_id or not isinstance(reply.tool, str) or not isinstance(reply.value, str)):
            state.history.append(("error", "invalid model response"))
            continue
        state.history.append(("request", reply))
        if reply.tool in requires_approval and reply.tool in tools and reply.call_id not in state.seen:
            state.pending = reply
            state.status = "paused"
            return state.status
        state.history.append(("result", reply.call_id, execute(reply)))
    state.status = "exhausted"
    return state.status


if __name__ == "__main__":
    state = State()
    writes = []
    model = lambda history: ("saved" if history[-1][2] == "saved" else "not saved") if history and history[-1][0] == "result" else Request("save", "note", "1")
    tools = {"save": lambda value: writes.append(value) or "saved"}
    print(run(state, model, tools, {"save"}), "writes:", len(writes))
    print(run(state, model, tools, {"save"}, approved=True), "writes:", len(writes))
