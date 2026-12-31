from lab import SCHEMA, validate_tool_call


def test_ok():
    assert validate_tool_call(SCHEMA, {"city": "杭州", "days": 1.0, "unit": "celsius"}) == []


def test_bool_is_not_integer():
    errors = validate_tool_call(SCHEMA, {"city": "杭州", "days": True})
    assert any("类型错误" in e for e in errors)


def test_missing_and_extra():
    errors = validate_tool_call(SCHEMA, {"days": 1, "foo": 1})
    assert any("缺少" in e for e in errors)
    assert any("未知" in e for e in errors)


def test_enum():
    errors = validate_tool_call(SCHEMA, {"city": "杭州", "unit": "kelvin"})
    assert any("取值不合法" in e for e in errors)


def test_unknown_schema_fails_closed():
    try:
        validate_tool_call({"type":"object","properties":{"a":{"type":"array"}}}, {"a":[]})
    except ValueError:
        return
    raise AssertionError("unsupported type accepted")


def test_enum_distinguishes_bool_and_number():
    schema = {"type":"object","properties":{"a":{"type":"boolean","enum":[1]}}}
    assert validate_tool_call(schema, {"a":True})


def test_non_finite_number_rejected():
    schema = {"type":"object","properties":{"a":{"type":"number"}}}
    assert validate_tool_call(schema, {"a":float("inf")})


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
