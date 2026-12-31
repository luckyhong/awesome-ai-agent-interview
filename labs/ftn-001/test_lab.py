"""Lab 自检。python3 test_lab.py"""
from lab import KNOWLEDGE, answer_with_retrieval, answer_with_style


def test_missing_fact_needs_retrieval_not_a_style_change():
    assert answer_with_retrieval("年假有几天", {}) == "资料里没有"
    assert answer_with_retrieval("年假有几天", KNOWLEDGE) == "入职满一年有 5 天年假"
    # 只改说法，补不出知识库里没有的事实
    assert answer_with_style("资料里没有", "short") == "答：资料里没有"


def test_fixed_wording_is_a_behavior_change():
    assert answer_with_style("5 天", "plain") == "5 天"
    assert answer_with_style("5 天", "short") == "答：5 天"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
