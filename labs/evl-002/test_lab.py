from lab import A, B, biased_judge, fair_judge, swap_consistent


def test_position_bias_flips_after_swap():
    assert swap_consistent(biased_judge, A, B) is False


def test_score_judge_is_stable():
    assert swap_consistent(fair_judge, A, B) is True
    assert fair_judge(A, B)["id"] == "短答案"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
