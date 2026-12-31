from lab import CORPUS, diagnose, generate, retrieve, diagnose_case


def test_bad_retriever_is_retrieval_bug():
    assert "三十天" not in retrieve("退款期限")
    assert diagnose("退款期限", CORPUS["good"]) == "evidence_missing"


def test_oracle_context_can_answer():
    assert generate(CORPUS["good"]) == "三十天"
    assert diagnose_case(CORPUS["good"], CORPUS["good"]) == "ok"


def test_generation_and_joint_failure():
    assert diagnose_case(CORPUS["good"], CORPUS["good"], True) == "generation"
    assert diagnose_case(CORPUS["bad"], CORPUS["good"], True) == "both"


def test_invalid_oracle_not_used_to_blame_generation():
    assert diagnose_case(CORPUS["bad"], CORPUS["bad"]) == "oracle_invalid"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
