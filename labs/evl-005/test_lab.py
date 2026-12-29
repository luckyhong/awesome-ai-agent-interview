from lab import mrr, recall_at_k


def test_recall_needs_k():
    retrieved = ["d2", "d9", "d1"]
    assert recall_at_k(retrieved, ["d1"], 1) == 0
    assert recall_at_k(retrieved, ["d1"], 3) == 1


def test_mrr_rewards_higher_rank():
    assert mrr(["d1", "d2"], ["d1"]) == 1
    assert mrr(["d2", "d1"], ["d1"]) == 0.5
    assert mrr(["d2", "d3"], ["d1"]) == 0


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
