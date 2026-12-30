"""Lab: 结构化输出的三层差别。不调用模型。

提示词只能请求格式。JSON 能解析，不等于字段齐全。业务规则 schema 也管不了。
python3 lab.py
"""
import json

SCHEMA_REQUIRED = ("city", "days")


def parse_json(text):
    try:
        return json.loads(text), None
    except json.JSONDecodeError as exc:
        return None, str(exc)


def check_schema(data):
    missing = [key for key in SCHEMA_REQUIRED if key not in data]
    if missing:
        return False, "缺字段: " + ",".join(missing)
    if not isinstance(data["city"], str) or not isinstance(data["days"], int) or isinstance(data["days"], bool):
        return False, "字段类型不对"
    return True, "字段齐全"


def check_business(data):
    if data["days"] < 1:
        return False, "天数必须大于 0"
    return True, "业务规则通过"


SAMPLES = {
    "prompt_only": "当然可以，结果是上海出差三天。",
    "json_but_incomplete": '{"city": "上海"}',
    "schema_ok_but_false": '{"city": "上海", "days": 0}',
    "all_ok": '{"city": "上海", "days": 3}',
}


def judge(text):
    data, err = parse_json(text)
    if err:
        return "不是合法 JSON"
    ok, reason = check_schema(data)
    if not ok:
        return reason
    ok, reason = check_business(data)
    if not ok:
        return reason
    return "通过"


if __name__ == "__main__":
    for name, text in SAMPLES.items():
        print(f"{name}: {judge(text)}")
