"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import LOGITS, softmax, entropy, top_p_pool


def test_softmax_sums_to_one():
    for t in (0.2, 0.7, 1.0, 1.5):
        assert abs(sum(softmax(LOGITS, t)) - 1.0) < 1e-9


def test_temperature_sharpens():
    assert max(softmax(LOGITS, 0.2)) > 0.97
    assert abs(max(softmax(LOGITS, 1.0)) - 0.479) < 0.001
    # 温度越高熵越大
    ents = [entropy(softmax(LOGITS, t)) for t in (0.2, 0.7, 1.0, 1.5)]
    assert ents == sorted(ents)


def test_top_p_pool():
    probs = softmax(LOGITS, 1.0)
    assert top_p_pool(probs, 0.5) == 2
    assert top_p_pool(probs, 0.9) == 4
    assert top_p_pool(probs, 0.99) == 7
    # 低温下分布极尖，top-p 候选池只剩 1 个
    assert top_p_pool(softmax(LOGITS, 0.2), 0.9) == 1


def test_illegal_input():
    for t in (0,-1,float("nan")):
        try: softmax([1,2],t)
        except ValueError: pass
        else: raise AssertionError("bad temperature")
    try: top_p_pool([.1,.2],.9)
    except ValueError: pass
    else: raise AssertionError("unnormalized")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
