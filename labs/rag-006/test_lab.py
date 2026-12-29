from lab import CORPUS, diagnose, generate, retrieve


def test_bad_retriever_is_retrieval_bug():
    assert "三十天" not in retrieve("退款期限")
    assert diagnose("退款期限", CORPUS["good"]) == "检索问题"


def test_oracle_context_can_answer():
    assert generate(CORPUS["good"]) == "三十天"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
