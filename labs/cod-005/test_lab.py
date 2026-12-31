from lab import NonRetryableError, RetryableError, call_with_retry


def test_retries_then_succeeds():
    state = {"n": 0}
    sleeps = []

    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise RetryableError("busy", retry_after=1)
        return "ok"

    assert call_with_retry(flaky, sleep_fn=sleeps.append) == "ok"
    assert state["n"] == 3
    assert sleeps == [1, 1]


def test_non_retryable_stops():
    def boom():
        raise NonRetryableError("bad request")
    try:
        call_with_retry(boom)
    except NonRetryableError:
        return
    raise AssertionError("确定性错误不该重试")


def test_wait_budget_does_not_retry_early():
    seen = []
    def fail():
        seen.append(1)
        raise RetryableError("busy", retry_after=20)
    try:
        call_with_retry(fail, sleep_fn=lambda _: None, max_wait=10)
    except RetryableError:
        assert len(seen) == 1
    else:
        raise AssertionError("retry should not proceed")


def test_jitter_cap_and_exhaustion():
    waits = []
    def fail():
        raise RetryableError("busy")
    try:
        call_with_retry(fail, max_retries=3, sleep_fn=waits.append,
                        jitter=lambda a,b:b, cap=2)
    except RetryableError:
        assert waits == [1,2,2]
    else:
        raise AssertionError("retry must exhaust")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
