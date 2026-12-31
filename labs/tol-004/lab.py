"""Lab: 重试与退避 —— 重试几次、等多久，成功率和延迟怎么算。

零依赖，python3 lab.py 直接跑。配套题目：
questions/05-tool-use-function-calling/04-error-retry-fallback.md

核心账：单次失败率 20% 时重试 2 次，成功率从 80% 抬到 99.2%，
但追加等待分布有长尾。这里假设各次失败独立，不是真实延迟。
全抖动均匀取 [0, cap]，等待期望减半；用于分散重试，不保证消除拥塞。
"""
import random


def success_rate(fail_rate: float, retries: int) -> float:
    """重试 retries 次后的总成功率（假设每次失败相互独立）。"""
    if not 0 <= fail_rate <= 1 or retries < 0:
        raise ValueError("invalid failure probability or retries")
    return 1 - fail_rate ** (retries + 1)


def backoff_schedule(base: float = 0.5, cap: float = 8.0, retries: int = 4) -> list[float]:
    """指数退避的等待序列（无抖动版）：base, 2*base, 4*base... 封顶 cap。"""
    return [min(cap, base * 2 ** i) for i in range(retries)]


def expected_wait(fail_rate: float, schedule: list[float]) -> float:
    """平均每个请求多等的秒数：第 i 次退避只发生在前 i+1 次全失败时。"""
    if not 0 <= fail_rate <= 1 or any(w < 0 for w in schedule):
        raise ValueError("invalid failure probability or schedule")
    return sum(fail_rate ** (i + 1) * w for i, w in enumerate(schedule))


def wait_quantile(fail_rate, schedule, q):
    """Quantile of added wait only. Independent Bernoulli failures."""
    if not 0 <= fail_rate <= 1 or not 0 < q <= 1 or any(w < 0 for w in schedule):
        raise ValueError("invalid distribution")
    elapsed = 0.0
    for i, wait in enumerate(schedule):
        if 1 - fail_rate ** (i + 1) >= q:
            return elapsed
        elapsed += wait
    return elapsed


def jittered(schedule: list[float], rng: random.Random) -> list[float]:
    """全抖动：实际等待在 [0, 退避值] 里随机取。期望减半，分散同时重试；并非消除拥塞。"""
    return [rng.uniform(0, w) for w in schedule]


class CircuitBreaker:
    """熔断器最小版：连续失败到阈值就开闸，冷却期内直接拒绝，不再打下游。"""

    def __init__(self, threshold: int = 5, cooldown: float = 30.0):
        self.threshold, self.cooldown = threshold, cooldown
        self.failures, self.open_until = 0, 0.0

    def allow(self, now: float) -> bool:
        return now >= self.open_until

    def record(self, ok: bool, now: float) -> None:
        if ok:
            self.failures = 0
        else:
            self.failures += 1
            if self.failures >= self.threshold:
                self.open_until = now + self.cooldown


if __name__ == "__main__":
    f = 0.2
    print(f"单次失败率 {f:.0%}：")
    for r in range(5):
        print(f"  重试 {r} 次  成功率 {success_rate(f, r):.2%}")
    sched = backoff_schedule()
    print(f"\n退避序列（秒）：{sched}")
    print(f"平均追加等待 {expected_wait(f, sched):.4f} 秒")
    print(f"等待 P99={wait_quantile(f, sched, .99):.1f} 秒；最大={sum(sched):.1f} 秒")
    rng = random.Random(42)
    print(f"\n加全抖动后的一次实际等待：{[round(x, 2) for x in jittered(sched, rng)]}")
    cb = CircuitBreaker()
    for t in range(6):
        print(f"t={t}s 放行={cb.allow(t)}", end="  ")
        if cb.allow(t):
            cb.record(ok=False, now=t)
    print("\n连续失败 5 次后熔断，冷却期内直接拒绝——只演示顺序冷却，不含并发探测。")
