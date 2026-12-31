from lab import answer, baseline_answer, retrieve


def test_retrieve_policy():
    assert retrieve("退款期限")[0][0] == "policy"


def test_answer_uses_hit():
    assert "三十天" in answer("退款期限")
    assert "三十天" in answer("签收后多久能退？")
    assert "吊牌" in answer("退款条件")


def test_false_positive_in_baseline():
    # One shared character is enough to produce a misleading hit.
    assert "policy" in baseline_answer("明天天气")
    assert answer("明天天气") == "资料里没找到"


def test_unsupported_and_compound_questions():
    for q in ("量子计算", "退款手续费是多少", "退款期限和保修期分别是多少", "退款", ""):
        assert answer(q) == "资料里没找到"


def test_english_fixture():
    assert "30 days" in answer("Refund window?")
    assert answer("refund fee") == "No supporting evidence found"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
