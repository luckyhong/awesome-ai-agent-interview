from lab import pipeline, rough_score, CANDIDATES, QUERY, rerank_score


def test_full_candidate_promoted():
    rough = sorted(CANDIDATES, key=lambda item: rough_score(QUERY, item[1]), reverse=True)
    assert rough[0][0] != "d"
    assert pipeline(QUERY, 4)[0][0] == "d"


def test_missing_candidate_stays_missing():
    rough = sorted(CANDIDATES, key=lambda item: rough_score(QUERY, item[1]), reverse=True)[:2]
    assert "d" not in {x[0] for x in rough}
    assert {x[0] for x in pipeline(QUERY, 2)} == {x[0] for x in rough}


def test_complete_facets():
    assert rerank_score(QUERY, CANDIDATES[-1][1]) == 4
    assert rerank_score(QUERY, CANDIDATES[0][1]) < 4


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
