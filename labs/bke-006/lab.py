"""Lab: 令牌桶限流器 —— LLM API 的限流长什么样，自己写一个就懂了。

零依赖，python3 lab.py 直接跑。配套题目见
questions/17-backend-foundations/06-concurrency-and-rate-limit.md。

先预测：桶容量 10、每秒补 2 个令牌。t=0 时一口气来 15 个请求，
能放行几个？等 3 秒再来 15 个，又能放行几个？
"""
import time
import math


class TokenBucket:
    """令牌桶：容量决定能扛多大的突发，补充速率决定长期平均流量。"""

    def __init__(self, capacity: float, refill_per_sec: float, clock=time.monotonic):
        if not math.isfinite(capacity) or not math.isfinite(refill_per_sec) or capacity <= 0 or refill_per_sec <= 0:
            raise ValueError("positive finite capacity and refill expected")
        self.capacity = capacity
        self.refill_per_sec = refill_per_sec
        self.tokens = capacity
        self.clock = clock
        self.updated_at = clock()

    def _refill(self) -> None:
        now = self.clock()
        elapsed = now - self.updated_at
        if elapsed < 0:
            raise ValueError("clock moved backwards")
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_per_sec)
        self.updated_at = now

    def try_acquire(self, cost: float = 1.0) -> bool:
        """够令牌就扣掉放行，不够就拒绝（对应 API 的 429）。"""
        if not math.isfinite(cost) or cost <= 0:
            raise ValueError("cost must be positive and finite")
        self._refill()
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False

    def wait_seconds(self, cost: float = 1.0) -> float:
        """还要等多久才够——这就是 429 响应里 retry-after 的来历。"""
        if not math.isfinite(cost) or cost <= 0:
            raise ValueError("cost must be positive and finite")
        self._refill()
        if self.tokens >= cost:
            return 0.0
        return math.inf if cost > self.capacity else (cost - self.tokens) / self.refill_per_sec


class FakeClock:
    """假时钟：不用真等，手动拨时间，方便自检和演示。"""

    def __init__(self):
        self.now = 0.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


if __name__ == "__main__":
    clock = FakeClock()
    bucket = TokenBucket(capacity=10, refill_per_sec=2, clock=clock)

    burst = sum(bucket.try_acquire() for _ in range(15))
    print(f"t=0s  突发 15 个请求：放行 {burst} 个，拒绝 {15 - burst} 个（桶容量就是突发上限）")
    print(f"      下一个请求要等 {bucket.wait_seconds():.1f} 秒 —— 这就是 retry-after")

    clock.advance(3)
    burst = sum(bucket.try_acquire() for _ in range(15))
    print(f"t=3s  又来 15 个请求：放行 {burst} 个（3 秒只补了 6 个令牌）")

    clock.advance(100)
    print(f"t=103s 空闲很久后桶里有 {bucket.tokens if bucket._refill() is None else 0:.0f} 个令牌"
          f"（封顶在容量 10，不会无限攒）")

    # LLM API 按 token 扣费的版本：一次请求吃掉的令牌数 = 输入 token 数
    clock2 = FakeClock()
    tpm = TokenBucket(capacity=200_000, refill_per_sec=200_000 / 60, clock=clock2)
    ok = sum(tpm.try_acquire(cost=30_000) for _ in range(10))
    print(f"\n按 token 扣费：每请求 3 万输入 token、桶容量 20 万，10 个并发放行 {ok} 个")
    print("所以上下文越长，并发越低——这不是玄学，是算术。")
