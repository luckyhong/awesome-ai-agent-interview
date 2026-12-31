from lab import Step, run


def steps(*statuses):
    return [Step("get_job", s) for s in statuses]


def test_progress_not_false_positive():
    assert run(steps("queued", "running", "succeeded")) == ("done", 3)


def test_no_progress_stops():
    assert run(steps("running", "running", "running", "succeeded")) == ("stalled", 3)


def test_budget_limits_changed_statuses():
    assert run(steps("queued", "running", "queued", "running"), max_steps=3) == ("budget", 3)


def test_unknown_tool_never_executed():
    assert run([Step("delete_job", "succeeded")]) == ("unknown_tool", 0)


def test_failure_not_success():
    assert run(steps("failed")) == ("failed", 1)
    assert run(steps("unrecognized")) == ("unknown_status", 1)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
