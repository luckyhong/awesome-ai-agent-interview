"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import TokenBucket, FakeClock


def test_burst_capped_by_capacity():
    clock = FakeClock()
    b = TokenBucket(capacity=10, refill_per_sec=2, clock=clock)
    assert sum(b.try_acquire() for _ in range(15)) == 10


def test_refill_rate():
    clock = FakeClock()
    b = TokenBucket(capacity=10, refill_per_sec=2, clock=clock)
    for _ in range(10):
        assert b.try_acquire()
    assert not b.try_acquire()
    clock.advance(3)
    assert sum(b.try_acquire() for _ in range(15)) == 6


def test_no_unbounded_saving():
    clock = FakeClock()
    b = TokenBucket(capacity=10, refill_per_sec=2, clock=clock)
    clock.advance(3600)
    assert sum(b.try_acquire() for _ in range(15)) == 10


def test_wait_seconds_is_retry_after():
    clock = FakeClock()
    b = TokenBucket(capacity=10, refill_per_sec=2, clock=clock)
    for _ in range(10):
        b.try_acquire()
    assert abs(b.wait_seconds() - 0.5) < 1e-9


def test_token_cost():
    clock = FakeClock()
    b = TokenBucket(capacity=200_000, refill_per_sec=200_000 / 60, clock=clock)
    assert sum(b.try_acquire(cost=30_000) for _ in range(10)) == 6


def test_oversized_and_invalid():
    b=TokenBucket(10,2,FakeClock())
    assert not b.try_acquire(11) and b.wait_seconds(11)==float("inf")
    for cost in (-1,0,float("nan")):
        try: b.try_acquire(cost)
        except ValueError: pass
        else: raise AssertionError("invalid cost")
    assert b.tokens==10


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
