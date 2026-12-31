"""Matched comparison over synthetic task outcomes, not a benchmark."""


def compare(baseline, candidate):
    if not baseline or baseline.keys() != candidate.keys():
        raise ValueError("same non-empty task IDs required")
    for rows in (baseline, candidate):
        if any(type(ok) is not bool or type(critical) is not bool or (ok and critical)
               for ok, critical in rows.values()):
            raise ValueError("outcomes must be bool; critical failure cannot pass")
    n = len(baseline)
    before = sum(ok for ok, _ in baseline.values())
    after = sum(ok for ok, _ in candidate.values())
    return {
        "n": n, "before": before, "after": after,
        "delta_pp": 100 * (after - before) / n,
        "improved": sorted(k for k in baseline if not baseline[k][0] and candidate[k][0]),
        "regressed": sorted(k for k in baseline if baseline[k][0] and not candidate[k][0]),
        "critical": sorted(k for k, (_, critical) in candidate.items() if critical),
    }


if __name__ == "__main__":
    baseline = {str(i): (i < 16, False) for i in range(20)}
    candidate = {str(i): (i != 0 and i < 19, i == 0) for i in range(20)}
    print(compare(baseline, candidate))
