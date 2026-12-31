from lab import recall_at_k, precision_at_k, reciprocal_rank, all_evidence, macro


def test_recall_needs_k():
    assert recall_at_k(["C", "A", "D"], ["A", "B"], 1) == 0
    assert recall_at_k(["C", "A", "D"], ["A", "B"], 3) == .5


def test_first_hit_not_all_evidence():
    assert reciprocal_rank(["A", "C"], ["A", "B"]) == 1
    assert all_evidence(["A", "C"], ["A", "B"], 2) is False
    assert all_evidence(["A", "B"], ["A", "B"], 2) is True


def test_duplicates_and_fixed_slots():
    assert precision_at_k(["A", "A"], ["A", "B"], 3) == 1/3
    assert recall_at_k(["A", "A"], ["A", "A", "B"], 2) == .5


def test_empty_ground_truth_is_undefined():
    assert recall_at_k(["A"], [], 1) is None
    assert reciprocal_rank(["A"], []) is None
    assert all_evidence(["A"], [], 1) is None
    assert macro([1, None, 0]) == (.5, 2)
    assert macro([None]) == (None, 0)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
