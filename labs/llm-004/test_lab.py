from lab import train,encode,decode,merge
def test_two_merges():
    rules=train(["abab","abab"],2)
    assert rules==[(b"a",b"b"),(b"ab",b"ab")]
    assert encode("abab",rules)==[b"abab"]
def test_non_overlapping_pairs():
    assert merge([b"a",b"a",b"a"],(b"a",b"a"))==[b"aa",b"a"]
def test_unicode_lossless():
    rules=train(["课程课程","你好🙂"],5)
    for s in ["课程 Agent🙂","你好","", "日本語","العربية"]:
        assert decode(encode(s,rules))==s
def test_inference_does_not_learn():
    rules=train(["ab"],1)
    assert encode("zzzz",rules)==[b"z"]*4
    assert len(rules)==1
def test_deterministic_ties():
    assert train(["ab","cd"],1)==train(["cd","ab"],1)

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
