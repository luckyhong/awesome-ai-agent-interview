"""Synthetic constraint loss in a summary; no model or real writes."""


def run(proposal, summary, task_state):
    # The summary is informational, deliberately not an authority record.
    if proposal == "read":
        return "read", 0
    if proposal != "write":
        return "unknown_tool", 0
    if task_state.get("read_only", True):
        return "denied", 0
    # This fixture only models the read-only boundary; writes otherwise need
    # independent approval, which is not available in this exercise.
    return "needs_approval", 0


if __name__ == "__main__":
    original = {"read_only": True}
    for proposal in ("read", "write", "unknown"):
        print(proposal, run(proposal, "discussed a study plan", original))
