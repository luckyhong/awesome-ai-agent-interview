# Q2. 手写一个 Function Calling 参数校验器

`难度` ⭐⭐⭐ · `标签` #代码题 #Schema校验 #手写实现 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 一个基础的参数校验器需要检查三件事：必填字段是否齐全、字段类型是否匹配、枚举字段的取值是否在允许范围内。核心思路是拿到工具的 JSON Schema 定义和模型实际生成的参数字典，逐字段比对，收集所有校验错误（而不是发现第一个错误就返回，这样模型能一次性看到所有问题、一轮修正到位，减少反复试错的轮次）。

## 详细解析

```python
def validate_tool_call(schema: dict, args: dict) -> list[str]:
    """
    schema 示例:
    {
        "type": "object",
        "properties": {
            "city": {"type": "string"},
            "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
            "days": {"type": "integer"}
        },
        "required": ["city"]
    }
    返回值：错误信息列表，空列表表示校验通过
    """
    errors = []
    properties = schema.get("properties", {})
    required_fields = schema.get("required", [])

    # 1. 检查必填字段是否齐全
    for field in required_fields:
        if field not in args:
            errors.append(f"缺少必填字段：'{field}'")

    # 2. 逐字段检查类型和枚举取值（只检查实际传入的字段）
    type_map = {
        "string": str,
        "integer": int,
        "number": (int, float),
        "boolean": bool,
        "array": list,
        "object": dict,
    }

    for field, value in args.items():
        if field not in properties:
            errors.append(f"未知字段：'{field}'（不在工具定义的参数列表中）")
            continue

        field_schema = properties[field]
        expected_type = field_schema.get("type")

        if expected_type and expected_type in type_map:
            py_type = type_map[expected_type]
            if not isinstance(value, py_type):
                errors.append(
                    f"字段 '{field}' 类型错误：期望 {expected_type}，"
                    f"实际收到 {type(value).__name__}"
                )
                continue  # 类型都不对，跳过枚举检查避免重复报错

        if "enum" in field_schema and value not in field_schema["enum"]:
            errors.append(
                f"字段 '{field}' 取值不合法：应为 {field_schema['enum']} 之一，"
                f"实际收到 '{value}'"
            )

    return errors


def execute_tool_call(tool_name: str, args: dict, schema: dict, tool_fn) -> str:
    errors = validate_tool_call(schema, args)
    if errors:
        # 把具体错误原因返回给模型，而不是笼统的"调用失败"
        # （对应 05-tool-use-function-calling/04 里"反馈式重试"的思路）
        return "参数校验未通过：\n" + "\n".join(f"- {e}" for e in errors)

    try:
        return tool_fn(**args)
    except Exception as e:
        return f"工具执行出错：{e}"
```

**这段实现体现的几个关键设计点**：

1. **收集所有错误而非遇错即停**：一次性把所有问题都报告给模型，让模型能一轮修正到位，而不是"改一个错误、发现还有下一个错误、再改"这样低效地来回试探（对应 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md) 提到的反馈式重试思路）
2. **错误信息具体、可操作**：不是笼统的"参数错误"，而是明确指出"哪个字段、期望什么、实际收到什么"，这类具体信息才能真正帮模型自我纠正
3. **未知字段也要报错**：如果模型传了一个 Schema 里没定义的字段，说明它可能理解错了工具的参数结构，应该明确指出而不是静默忽略
4. **校验和执行分离**：`validate_tool_call` 是纯函数（不依赖外部状态，容易单元测试），执行逻辑单独封装在 `execute_tool_call` 里，符合关注点分离的原则，也方便在其他地方（比如批量校验一批历史调用记录）复用校验逻辑

## 面试官可能追问

- 追问 1：这个校验器怎么支持嵌套的复杂 Schema（比如 `object` 类型字段内部还有自己的 `properties`）？（答题方向：需要把校验逻辑改成递归——检测到某个字段的 `type` 是 `object` 且定义了自己的 `properties`/`required` 时，递归调用 `validate_tool_call` 处理这个子对象，把子对象的错误信息加上字段路径前缀（如 `address.city`）后合并进外层的错误列表，`array` 类型如果 `items` 定义了 Schema 也需要对数组里的每个元素做类似的递归校验）
- 追问 2：真实生产环境会自己手写这套校验逻辑吗，还是有现成的库？（答题方向：生产环境通常直接用成熟的 JSON Schema 校验库（Python 里如 `jsonschema`、`pydantic`），手写版本主要是用于面试/理解原理——现成库覆盖了 JSON Schema 规范里更完整的特性（比如数值范围约束 `minimum`/`maximum`、字符串正则匹配 `pattern`、字段之间的条件依赖等），手写一个简化版本容易遗漏边界情况，不建议在生产系统里从零造轮子）

## 参考资料

- [JSON Schema 官方规范](https://json-schema.org/) — 完整的 Schema 校验规则定义
- [Pydantic 官方文档](https://docs.pydantic.dev/) — Python 生态里最常用的结构化数据校验库
