"""Lab 自检。python3 test_lab.py"""
from lab import SAMPLES, judge


def test_prompt_text_is_not_json():
    assert judge(SAMPLES["prompt_only"]) == "不是合法 JSON"


def test_json_can_miss_fields():
    assert judge(SAMPLES["json_but_incomplete"]).startswith("缺字段")


def test_schema_does_not_catch_business_rule():
    assert "天数" in judge(SAMPLES["schema_ok_but_false"])


def test_complete_answer_passes():
    assert judge(SAMPLES["all_ok"]) == "通过"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
