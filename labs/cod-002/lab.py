"""Lab: 工具参数校验。bool 不能冒充 integer。

python3 lab.py
"""

import math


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
        return isinstance(value, int) or (isinstance(value, float) and math.isfinite(value))
    if expected == "null":
        return value is None
    raise ValueError(f"unsupported schema type: {expected}")


def validate_tool_call(schema, args):
    if not isinstance(args, dict):
        return ["参数必须是对象"]
    errors = []
    # Deliberately supports only a flat subset; reject unsupported keywords.
    if schema.get("type") != "object" or set(schema) - {"type", "properties", "required", "additionalProperties"}:
        raise ValueError("unsupported schema")
    if type(schema.get("additionalProperties", True)) is not bool:
        raise ValueError("unsupported additionalProperties schema")
    props = schema.get("properties", {})
    for rule in props.values():
        if set(rule) - {"type", "enum"} or rule.get("type") not in {"string", "boolean", "integer", "number", "null"}:
            raise ValueError("unsupported property rule")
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
        if "enum" in props[field] and not any(type(value) is type(option) and value == option or
                type(value) in (int, float) and type(option) in (int, float) and value == option
                for option in props[field]["enum"]):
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
