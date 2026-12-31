from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from lab import Ledger


def test_concurrent_reservations():
    ledger = Ledger({"a": 1000})
    barrier = Barrier(2)
    def run(request):
        barrier.wait()
        return ledger.reserve("a", request, 700)
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sum(pool.map(run, ["one", "two"])) == 1
    assert ledger.used("a") == 700


def test_tenant_separation_and_duplicate():
    ledger = Ledger({"a": 1000, "b": 1000})
    assert ledger.reserve("a", "1", 700)
    assert not ledger.reserve("a", "1", 700)
    assert ledger.reserve("b", "1", 700)
    assert not ledger.reserve("c", "1", 700)


def test_unknown_usage_keeps_reservation():
    ledger = Ledger({"a": 1000})
    assert ledger.reserve("a", "1", 700)
    ledger.settle("a", "1", None)
    assert not ledger.reserve("a", "2", 400)
    ledger.settle("a", "1", 500)
    assert ledger.reserve("a", "2", 400)


def test_actual_over_estimate_blocks_new_work():
    ledger = Ledger({"a": 1000})
    assert ledger.reserve("a", "1", 700)
    ledger.settle("a", "1", 1100)
    assert ledger.used("a") == 1100
    assert not ledger.reserve("a", "2", 1)
    ledger.settle("a", "1", 1100)
    assert ledger.used("a") == 1100


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
