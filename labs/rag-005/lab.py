"""Fixed-evidence retrieval loop, no real model, no tool calls."""
REQUIRED = {"progress", "exam"}


def retrieve_fixture(query):
    return {"progress": {"progress"}, "exam": {"exam"}}.get(query, set())


def run(queries, budget=2):
    if budget < 1:
        raise ValueError("positive budget required")
    seen = set()
    calls = 0
    for query in queries:
        if calls >= budget:
            return "budget", seen, calls
        new = retrieve_fixture(query) - seen
        calls += 1
        if not new:
            return "no_progress", seen, calls
        seen.update(new)
        if REQUIRED <= seen:
            return "supported", seen, calls
    return "incomplete", seen, calls


if __name__ == "__main__":
    for queries, budget in [(["progress", "exam"], 2), (["progress", "exam"], 1),
                            (["progress", "progress"], 2)]:
        outcome, evidence, calls = run(queries, budget)
        print(queries, budget, outcome, sorted(evidence), calls)
