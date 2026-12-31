"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import (avg_qps, peak_qps, concurrency, workers_needed,
                 bandwidth_mbps, storage_gb_per_day, token_cost_per_task,
                 estimate)


def test_qps():
    assert abs(avg_qps(10_000, 5) - 0.5787) < 1e-3
    assert abs(peak_qps(10_000, 5, 4) - 2.3148) < 1e-3


def test_littles_law():
    # 峰值 2.31 QPS × 90 秒 ≈ 208 并发；0.2 秒接口只有 0.46
    assert abs(concurrency(2.3148, 90) - 208.3) < 0.5
    assert concurrency(2.3148, 0.2) < 0.5


def test_workers():
    assert workers_needed(208.3, per_worker=20, headroom=1.5) == 16


def test_bandwidth_and_storage():
    assert bandwidth_mbps(100, 10) == 8.0          # 100 QPS × 10 KB = 8 Mbps
    assert storage_gb_per_day(10_000, 5, 2) == 100.0


def test_token_cost():
    # 输入 2 万 × $1/M + 输出 3000 × $5/M = $0.035
    assert abs(token_cost_per_task(20_000, 3_000, 1.0, 5.0) - 0.035) < 1e-9


def test_estimate():
    r = estimate()
    assert r["tasks_per_day"] == 50_000
    assert abs(r["cost_per_day"] - 1750) < 1e-6
    assert abs(r["cost_per_month"] - 52_500) < 1e-6
    assert r["workers"] == 16


def test_queue_time_not_worker_occupancy():
    r=estimate(queue_wait_s=30)
    assert abs(r["peak_concurrency"]-208.333333)<.01
    assert abs(r["mean_running"]-138.888889)<.01
    assert r["workers"]==11


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
