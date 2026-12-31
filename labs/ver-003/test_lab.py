from lab import compare


def test_joint_improvement_and_critical_regression():
    baseline = {str(i): (i < 16, False) for i in range(20)}
    candidate = {str(i): (i != 0 and i < 19, i == 0) for i in range(20)}
    result = compare(baseline, candidate)
    assert (result["n"], result["before"], result["after"], result["delta_pp"]) == (20, 16, 18, 10)
    assert result["improved"] == ["16", "17", "18"]
    assert result["regressed"] == result["critical"] == ["0"]


def test_changed_denominator_rejected():
    try:
        compare({"a": (True, False), "b": (False, False)}, {"a": (True, False)})
    except ValueError:
        return
    raise AssertionError("missing task silently ignored")


def test_inconsistent_outcome_rejected():
    try:
        compare({"a": (True, False)}, {"a": (True, True)})
    except ValueError:
        return
    raise AssertionError("critical failure counted as pass")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
