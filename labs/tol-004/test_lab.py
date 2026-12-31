"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
import random

from lab import success_rate, backoff_schedule, expected_wait, jittered, CircuitBreaker, wait_quantile


def test_success_rate():
    assert abs(success_rate(0.2, 0) - 0.8) < 1e-9
    assert abs(success_rate(0.2, 2) - 0.992) < 1e-9
    assert abs(success_rate(0.2, 3) - 0.9984) < 1e-9


def test_backoff():
    assert backoff_schedule() == [0.5, 1.0, 2.0, 4.0]
    assert backoff_schedule(base=1.0, cap=3.0, retries=4) == [1.0, 2.0, 3.0, 3.0]


def test_expected_wait():
    assert abs(expected_wait(0.2, backoff_schedule()) - 0.1624) < 1e-9


def test_jitter_bounds():
    sched = backoff_schedule()
    for x, cap in zip(jittered(sched, random.Random(1)), sched):
        assert 0 <= x <= cap


def test_circuit_breaker():
    cb = CircuitBreaker(threshold=5, cooldown=30.0)
    for t in range(5):
        assert cb.allow(t)
        cb.record(ok=False, now=t)
    assert not cb.allow(5)      # 已熔断
    assert cb.allow(35)         # 冷却结束（开闸时刻 4+30=34）
    cb.record(ok=True, now=35)
    assert cb.failures == 0


def test_wait_quantiles():
    schedule = backoff_schedule()
    assert wait_quantile(0.2, schedule, .99) == 1.5
    assert wait_quantile(0.2, schedule, .999) == 7.5
    assert wait_quantile(0, schedule, 1) == 0
    assert wait_quantile(1, schedule, .99) == 7.5


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
