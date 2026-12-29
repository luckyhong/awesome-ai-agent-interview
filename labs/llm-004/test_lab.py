from lab import EN, ZH, toy_tokens


def test_chinese_toy_tokens_are_more_fragmented():
    assert len(toy_tokens(ZH)) > len(toy_tokens(EN))


def test_english_keeps_words():
    assert "refund" in toy_tokens(EN)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
