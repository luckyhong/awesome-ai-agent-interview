from lab import A, B, biased_judge, fair_judge, stable_wrong, swap_consistent, gold_correct


def test_position_bias_flips_after_swap():
    assert not swap_consistent(biased_judge, A, B)


def test_score_judge_is_stable_and_correct():
    assert swap_consistent(fair_judge, A, B) and gold_correct(fair_judge, A, B)


def test_stable_but_wrong():
    assert swap_consistent(stable_wrong, A, B) and not gold_correct(stable_wrong, A, B)


def test_tie_not_first():
    x, y = {"id": "x", "score": 1}, {"id": "y", "score": 1}
    assert fair_judge(x, y) == fair_judge(y, x) == "tie"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
