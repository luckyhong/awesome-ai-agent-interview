"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import top1, chunk_words


def test_too_small_loses_context():
    r = top1(10)
    assert r["doc"] == "售后政策"
    assert r["completeness"] < 1.0        # 命中了，但条件句被切走


def test_right_size_full_answer():
    r = top1(30)
    assert r["doc"] == "售后政策"
    assert r["completeness"] == 1.0


def test_too_big_diluted():
    for size in (60, 120):
        r = top1(size)
        assert r["doc"] != "售后政策"     # 被满篇「退款」的促销页抢走
        assert r["completeness"] < 0.5


def test_chunking_mechanics():
    words = list(range(25))
    assert chunk_words(words, 10) == [list(range(0, 10)), list(range(10, 20)),
                                      list(range(20, 25))]
    assert chunk_words(words, 10, overlap=5)[1] == list(range(5, 15))


def test_offset_and_overlap_counterexamples():
    assert top1(30, 0, 0)["completeness"] == 1
    assert top1(30, 10, 0)["completeness"] < 1
    assert top1(30, 0, 25)["completeness"] == .5
    assert top1(30, 10, 25)["completeness"] == 1


def test_invalid_chunk_settings():
    for size, overlap in ((0, 0), (3, 3), (3, -1)):
        try:
            chunk_words([1, 2], size, overlap)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid window accepted")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
