"""Lab: 可注入 sleep 的重试。不真的等待，也不连 API。

python3 lab.py
"""

import math
import random
import time


class RetryableError(Exception):
    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after


class NonRetryableError(Exception):
    pass


def call_with_retry(call_fn, max_retries=3, sleep_fn=time.sleep, *,
                    jitter=random.uniform, cap=8, max_wait=30):
    if type(max_retries) is not int or not 0 <= max_retries <= 20 or not math.isfinite(cap) or cap <= 0 or not math.isfinite(max_wait) or max_wait < 0:
        raise ValueError("invalid retry policy")
    waited = 0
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
            if exc.retry_after is not None:
                if not math.isfinite(exc.retry_after) or exc.retry_after < 0:
                    raise ValueError("invalid Retry-After")
                delay = exc.retry_after
            else:
                delay = jitter(0, min(cap, 2 ** attempt))
            if not 0 <= delay <= max_wait - waited:
                raise RetryableError("retry wait budget exhausted") from exc
            sleep_fn(delay)
            waited += delay
    raise RetryableError(f"重试耗尽：{last}")


if __name__ == "__main__":
    state = {"n": 0}

    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise RetryableError("429")
        return "ok"

    print(call_with_retry(flaky, sleep_fn=lambda _: None, jitter=lambda a,b:b), "attempts", state["n"])
