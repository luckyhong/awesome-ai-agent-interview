"""Lab: 工具参数校验。bool 不能冒充 integer。

python3 lab.py
"""


def type_ok(expected, value):
    if expected == "boolean":
        return isinstance(value, bool)
    if isinstance(value, bool):
        return False
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) or (isinstance(value, float) and value.is_integer())
    if expected == "number":
        return isinstance(value, (int, float))
    return True


def validate_tool_call(schema, args):
    if not isinstance(args, dict):
        return ["参数必须是对象"]
    errors = []
    props = schema.get("properties", {})
    for field in schema.get("required", []):
        if field not in args:
            errors.append(f"缺少必填字段：{field}")
    for field, value in args.items():
        if field not in props:
            if schema.get("additionalProperties") is False:
                errors.append(f"未知字段：{field}")
            continue
        expected = props[field].get("type")
        if expected and not type_ok(expected, value):
            errors.append(f"字段 {field} 类型错误")
            continue
        if "enum" in props[field] and value not in props[field]["enum"]:
            errors.append(f"字段 {field} 取值不合法")
    return errors


SCHEMA = {
    "type": "object",
    "properties": {
        "city": {"type": "string"},
        "days": {"type": "integer"},
        "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
    },
    "required": ["city"],
    "additionalProperties": False,
}


if __name__ == "__main__":
    print("合法：", validate_tool_call(SCHEMA, {"city": "杭州", "days": 2}))
    print("bool 冒充整数：", validate_tool_call(SCHEMA, {"city": "杭州", "days": True}))
