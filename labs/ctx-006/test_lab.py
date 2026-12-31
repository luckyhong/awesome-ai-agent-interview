from lab import simulate


def test_stable_prefix_hits_after_first():
    result = simulate(["A"*1000] * 4)
    assert result["hits"] == 3 and result["hit_units"] == 3000
    assert result["cached_cost"] == 1550 and result["plain_cost"] == 4000


def test_single_use_is_more_expensive():
    assert simulate(["A"*1000])["cached_cost"] == 1250


def test_changing_prefix_never_hits():
    result = simulate(["A1", "A2", "A3"])
    assert result["hits"] == 0 and result["cached_cost"] > result["plain_cost"]


def test_expiry_boundary_and_scope():
    assert simulate(["ABC"]*2, times=[0, 5])["hits"] == 0
    assert simulate(["ABC"]*2, times=[0, 4])["hits"] == 1
    assert simulate(["ABC"]*2, scopes=["one", "two"])["hits"] == 0


def test_request_hit_count_differs_from_unit_share():
    r = simulate(["A", "A", "B"*100])
    assert r["hits"] == 1 and r["hit_units"] == 1 and r["total_units"] == 102


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
