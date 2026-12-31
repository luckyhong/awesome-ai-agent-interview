"""Scripted reflection fixture: a boundary test supplies actionable feedback.

No language model; the candidate change is pre-written. The fixed behavioral checks reject a misleading repair. Both strategies have the same attempt budget.
"""


def candidate(mode, progress):
    if mode == "exclusive":
        return progress > 80
    if mode == "inclusive":
        return progress >= 80
    if mode == "always":
        return True
    raise ValueError("unknown candidate")


CASES = ((79, False), (80, True), (81, True))


def evaluate(mode):
    return [(p, expected) for p, expected in CASES
            if candidate(mode, p) != expected]


def run(strategy, budget=2, misleading=False):
    if strategy not in {"retry", "reflect"} or budget < 1:
        raise ValueError("invalid strategy or budget")
    mode, trace = "exclusive", []
    for _ in range(budget):
        failures = evaluate(mode)
        trace.append((mode, failures))
        if not failures:
            return True, trace
        if strategy == "reflect":
            # Teaching fixture, not an LLM: repair uses a specific boundary.
            # A misleading suggestion to accept all input is independently tested.
            mode = "always" if misleading else "inclusive"
    return False, trace


if __name__ == "__main__":
    for strategy, misleading in [("retry", False), ("reflect", False), ("reflect", True)]:
        result, trace = run(strategy, misleading=misleading)
        print(strategy, "misleading=", misleading, "pass=", result, trace)
