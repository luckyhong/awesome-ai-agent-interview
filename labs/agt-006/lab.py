"""Bounded, scripted tool loop; fixtures are statuses, not live API calls."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    tool: str
    status: str


def run(steps, max_steps=5, stall_limit=2):
    if max_steps < 1 or stall_limit < 1:
        raise ValueError("positive limits required")
    last, repeats, calls = None, 0, 0
    for count, step in enumerate(steps):
        if count >= max_steps:
            return "budget", calls
        if step.tool != "get_job":
            return "unknown_tool", calls
        calls += 1
        if step.status == "succeeded":
            return "done", calls
        if step.status in {"failed", "canceled"}:
            return step.status, calls
        if step.status not in {"queued", "running"}:
            return "unknown_status", calls
        # Single task and identical query in this fixture. Count repeated
        # unchanged observations, not merely repeated requests.
        repeats = repeats + 1 if step.status == last else 0
        last = step.status
        if repeats >= stall_limit:
            return "stalled", calls
    return "awaiting", calls


if __name__ == "__main__":
    for label, statuses in [
        ("progress", ["queued", "running", "succeeded"]),
        ("stall", ["running", "running", "running"]),
        ("budget", ["queued", "running"] * 3),
    ]:
        print(label, run([Step("get_job", s) for s in statuses]))
    print("unknown tool", run([Step("delete_job", "succeeded")]))
