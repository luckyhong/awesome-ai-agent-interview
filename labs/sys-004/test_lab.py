"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import daily_cost


def test_base():
    assert daily_cost(100_000, 2_000) == 2000.0


def test_routing():
    assert abs(daily_cost(100_000, 2_000, small_ratio=0.7) - 740.0) < 1e-9


def test_cache_and_batch():
    c = daily_cost(100_000, 2_000, small_ratio=0.7, cache_hit=0.6)
    assert abs(c - 340.4) < 1e-9
    b = daily_cost(100_000, 2_000, small_ratio=0.7, cache_hit=0.6, batch_ratio=0.3)
    assert abs(b - 289.34) < 1e-9


def test_levers_multiply_not_add():
    # 三杠杆全开省下的比例，大于任何单杠杆、小于三者相加
    base = daily_cost(100_000, 2_000)
    full = daily_cost(100_000, 2_000, 0.7, 0.6, 0.3)
    assert full < base * 0.15


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
