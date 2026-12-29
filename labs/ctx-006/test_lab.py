from lab import simulate


def test_stable_prefix_hits_after_first():
    result = simulate(["ABC"] * 4)
    assert result["hits"] == 3
    assert result["cached_cost"] < result["plain_cost"]


def test_changing_prefix_never_hits():
    result = simulate(["A1", "A2", "A3"])
    assert result["hits"] == 0
    assert result["cached_cost"] > result["plain_cost"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
