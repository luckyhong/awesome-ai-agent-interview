"""Lab 自检。python3 test_lab.py"""
from lab import classify, guarded_classify, route


def test_single_intent():
    assert classify("我要退款") == "refund"
    assert route("快递到哪了") == ("shipping", "物流查询")


def test_two_intents_ask_again():
    assert classify("退款之后快递到哪了") == "clarify"


def test_unknown_goes_to_human():
    assert classify("你们老板是谁") == "human"


def test_empty_asks_again():
    assert classify("   ") == "clarify"


def test_negation_counterexample():
    text = "不要退款，我想看看课程目录"
    assert classify(text) == "refund"  # baseline false positive, not desired behavior
    assert guarded_classify(text) == "clarify"
    assert route(text)[0] == "clarify"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
