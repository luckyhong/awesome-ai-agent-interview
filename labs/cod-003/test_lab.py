from lab import build_index, chunk_text, search


def test_chunk_overlap():
    chunks = chunk_text("abcdefghij", size=4, overlap=1)
    assert chunks[0] == "abcd"
    assert chunks[1].startswith("d")


def test_refund_ranks_first():
    hits = search("退款期限", build_index(), k=1)
    assert "退款" in hits[0][0]


def test_bad_chunk_args():
    try:
        chunk_text("abc", size=4, overlap=4)
    except ValueError:
        return
    raise AssertionError("overlap 不能大于等于 size")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
