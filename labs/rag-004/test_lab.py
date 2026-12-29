from lab import pipeline, rough_score, CANDIDATES


def test_rerank_promotes_full_condition():
    top = pipeline("退款期限三十天")[0][0]
    assert top in {"a", "d"}


def test_rough_recall_can_include_partial():
    rough = sorted(CANDIDATES, key=lambda item: rough_score("退款", item[1]), reverse=True)
    assert rough[0][0] in {"a", "b", "d"}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
