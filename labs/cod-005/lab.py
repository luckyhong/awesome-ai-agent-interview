"""Lab: 可注入 sleep 的重试。不真的等待，也不连 API。

python3 lab.py
"""


class RetryableError(Exception):
    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after


class NonRetryableError(Exception):
    pass


def call_with_retry(call_fn, max_retries=3, sleep_fn=lambda _s: None):
    last = None
    for attempt in range(max_retries + 1):
        try:
            return call_fn()
        except NonRetryableError:
            raise
        except RetryableError as exc:
            last = exc
            if attempt == max_retries:
                break
            sleep_fn(exc.retry_after if exc.retry_after is not None else 2 ** attempt)
    raise RetryableError(f"重试耗尽：{last}")


if __name__ == "__main__":
    state = {"n": 0}

    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise RetryableError("429")
        return "ok"

    print(call_with_retry(flaky), "attempts", state["n"])
