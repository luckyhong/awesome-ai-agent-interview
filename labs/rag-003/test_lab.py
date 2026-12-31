from lab import KEYWORD_RANK, VECTOR_RANK, hybrid, rrf, COUNTEREXAMPLE


def test_vector_misses_error_code():
    assert VECTOR_RANK["ERR_504"][0] != "keyword"


def test_hybrid_recovers_error_code():
    assert hybrid("ERR_504")[0] == "keyword"
    assert KEYWORD_RANK["ERR_504"][0] == "keyword"


def test_semantic_query_still_finds_policy():
    assert hybrid("退货退款")[0] == "semantic"


def test_fusion_can_drop_lexical_first():
    assert COUNTEREXAMPLE[0][0] == "A"
    assert rrf(COUNTEREXAMPLE) == ["B", "D", "A", "C", "E"]
    assert "A" not in rrf(COUNTEREXAMPLE)[:2]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
