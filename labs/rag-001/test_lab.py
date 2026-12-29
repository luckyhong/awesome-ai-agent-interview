from lab import answer, retrieve


def test_retrieve_policy():
    assert retrieve("退款期限")[0][0] == "policy"


def test_answer_uses_hit():
    assert "三十天" in answer("退款期限")


def test_miss():
    assert answer("量子计算") == "资料里没找到"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
