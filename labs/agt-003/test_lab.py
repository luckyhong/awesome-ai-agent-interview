from lab import run


def test_retry_repeats_boundary_failure():
    ok, trace = run("retry")
    assert not ok and len(trace) == 2
    assert trace[0][1] == trace[1][1] == [(80, True)]


def test_actionable_feedback_repairs_boundary():
    ok, trace = run("reflect")
    assert ok and len(trace) == 2 and trace[-1][1] == []


def test_misleading_feedback_rejected():
    ok, trace = run("reflect", misleading=True)
    assert not ok and trace[-1][1] == [(79, False)]


def test_budget_limits_attempts():
    assert run("reflect", budget=1)[0] is False


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
