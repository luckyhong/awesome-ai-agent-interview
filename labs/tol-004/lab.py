"""Lab: 重试与退避 —— 重试几次、等多久，成功率和延迟怎么算。

零依赖，python3 lab.py 直接跑。配套题目：
questions/05-tool-use-function-calling/04-error-retry-fallback.md

核心账：单次失败率 20% 时重试 2 次，成功率从 80% 抬到 99.2%，
但代价是尾部延迟——退避等的时间全压在那 20% 倒霉请求上。
抖动不改变期望，它防的是所有客户端同一秒一起重试的惊群。
"""
import random


def success_rate(fail_rate: float, retries: int) -> float:
    """重试 retries 次后的总成功率（假设每次失败相互独立）。"""
    return 1 - fail_rate ** (retries + 1)


def backoff_schedule(base: float = 0.5, cap: float = 8.0, retries: int = 4) -> list[float]:
    """指数退避的等待序列（无抖动版）：base, 2*base, 4*base... 封顶 cap。"""
    return [min(cap, base * 2 ** i) for i in range(retries)]


def expected_wait(fail_rate: float, schedule: list[float]) -> float:
    """平均每个请求多等的秒数：第 i 次退避只发生在前 i+1 次全失败时。"""
    return sum(fail_rate ** (i + 1) * w for i, w in enumerate(schedule))


def jittered(schedule: list[float], rng: random.Random) -> list[float]:
    """全抖动：实际等待在 [0, 退避值] 里随机取。期望减半，惊群消失。"""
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
    print(f"平均每请求多等 {expected_wait(f, sched):.3f} 秒——均值好看，")
    print(f"但真倒霉走满 4 次重试的请求要多等 {sum(sched):.1f} 秒，P99 就死在这里。")
    rng = random.Random(42)
    print(f"\n加全抖动后的一次实际等待：{[round(x, 2) for x in jittered(sched, rng)]}")
    cb = CircuitBreaker()
    for t in range(6):
        print(f"t={t}s 放行={cb.allow(t)}", end="  ")
        cb.record(ok=False, now=t)
    print("\n连续失败 5 次后熔断，冷却期内直接拒绝——下游已经死了，别再补刀。")
