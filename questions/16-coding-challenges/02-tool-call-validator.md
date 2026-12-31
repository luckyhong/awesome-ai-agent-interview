<!-- question-metadata
---
id: COD-002
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/cod-002/lab.py
asked_in_interviews: 0
---
-->

# Q2. 手写一个 Function Calling 参数校验器

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 我的思路一句话：拿工具的 JSON Schema 和模型给的参数逐字段比对——必填齐不齐、类型对不对、枚举在不在范围内——把所有错误攒成一个列表一次返回。攒齐了再报是关键：模型一轮就能把问题全改完，遇错即停只会让它来回试三四轮，每轮都烧一次调用。

## 原理图解

我把校验拆成三步：先查必填，再逐字段查类型和枚举，最后按 schema 的 `additionalProperties` 决定多出来的字段算不算错。第三步最容易写错，我下面单独说。

<details>
<summary>参考实现，先自己写再展开</summary>

```python
def _type_ok(expected, value):
    # Python 里 bool 是 int 的子类，isinstance(True, int) 为 True。
    # 不先把 bool 摘出来，days=True 就能冒充 integer 蒙混过关。
    if expected == "boolean":
        return isinstance(value, bool)
    if isinstance(value, bool):
        return False
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        # JSON Schema 里 1.0 这种小数部分为零的数也算 integer
        return isinstance(value, int) or (
            isinstance(value, float) and value.is_integer())
    if expected == "number":
        return isinstance(value, (int, float))
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    if expected == "null":
        return value is None
    return True  # 不认识的类型名不拦，交给上层 schema 检查


def validate_tool_call(schema, args):
    """schema 示例：
    {"type": "object",
     "properties": {"city": {"type": "string"},
                    "unit": {"type": "string",
                             "enum": ["celsius", "fahrenheit"]},
                    "days": {"type": "integer"}},
     "required": ["city"],
     "additionalProperties": False}
    返回错误列表，空列表表示通过。"""
    if not isinstance(args, dict):
        return [f"参数必须是对象，实际收到 {type(args).__name__}"]

    errors = []
    properties = schema.get("properties", {})

    # 1. 必填字段齐不齐
    for field in schema.get("required", []):
        if field not in args:
            errors.append(f"缺少必填字段：'{field}'")

    # 2. 逐字段查类型和枚举，只查实际传了的
    for field, value in args.items():
        if field not in properties:
            # 3. 多出来的字段算不算错，看 schema 怎么写：
            #    additionalProperties=False 才报错；不写按规范是允许的，
            #    自己发明一条更严的规则，只会误杀合法调用。
            if schema.get("additionalProperties") is False:
                errors.append(f"未知字段：'{field}'（工具定义里没有这个参数）")
            continue

        field_schema = properties[field]
        expected = field_schema.get("type")
        if expected and not _type_ok(expected, value):
            errors.append(
                f"字段 '{field}' 类型错误：期望 {expected}，"
                f"实际收到 {type(value).__name__}")
            continue  # 类型都不对，跳过枚举检查，免得一条错报两遍

        if "enum" in field_schema and value not in field_schema["enum"]:
            errors.append(
                f"字段 '{field}' 取值不合法：应为 {field_schema['enum']} 之一，"
                f"实际收到 '{value}'")

    return errors


def execute_tool_call(args, schema, tool_fn):
    errors = validate_tool_call(schema, args)
    if errors:
        # 把具体错误喂回模型，它才知道改哪儿（反馈式重试，
        # 见 05-tool-use-function-calling/04）
        return "参数校验未通过：\n" + "\n".join(f"- {e}" for e in errors)
    try:
        return str(tool_fn(**args))
    except Exception as e:
        return f"工具执行出错：{e}"
```

</details>

我写的时候盯住四件事：

1. **错误攒齐再报**：模型改参数靠的是错误信息。一次只报一条，它就得试一轮、发现下一条、再试一轮。攒齐了，一轮到位。
2. **错误信息要能直接照着改**：哪个字段、期望什么、实际收到什么，三样齐全。「参数错误」这种话对模型毫无用处。
3. **`bool` 的坑必须堵**：`isinstance(True, int)` 在 Python 里是 `True`，不摘出来，`days=True` 就通过了 integer 检查。这是手写校验器最经典的翻车点，面试官多半会拿它试你。
4. **未知字段听 schema 的，不听我的**：JSON Schema 默认允许额外字段，写了 `additionalProperties: false` 才禁止。工具定义里我建议都写上 `false`（strict 模式也要求这么写），但校验器本身不能自作主张加规则——schema 没禁的，我不拦。

校验和执行我分开写：`validate_tool_call` 是纯函数，不碰外部状态，单测好写，批量回放历史调用记录也能复用。

## 可运行 Lab

`labs/cod-002/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。不连付费 API。

## 追问链

**L1（概念层）**：厂商都有 strict 模式保证参数合 schema，为什么还要自己校验？
→ strict 保证的是「形状对」，保证不了「值对」。`city` 是字符串没错，填的是个不存在的城市照样过。何况不是所有模型和厂商都支持 strict，参数从日志回放、从别的系统转手时也没有那层保证。校验器是最后一道闸，闸门不能因为上游说「我保证」就拆掉。

**L2（工程层）**：复杂度？嵌套 schema 怎么支持？
→ 这版是 O(字段数)，字段就那么几个，成本可以忽略。嵌套就改递归：字段类型是 `object` 且带自己的 `properties`/`required` 时，递归校验子对象，错误信息带上路径前缀，比如 `address.city`；`array` 带 `items` schema 时逐元素递归。数值范围 `minimum`/`maximum`、字符串 `pattern` 也是同样的加法，一条规则一个分支。真到生产，我不会手写到底——`jsonschema` 或 `pydantic` 覆盖的规则比我全得多，手写版的价值是面试时证明我懂原理、以及出错时我知道去哪查。

**L3（限时与边界验真）**：面试官当场加边界——`args` 传进来是个字符串怎么办？必填字段传了 `None` 呢？枚举字段传 `True`、枚举里正好有 `1` 呢？超长字符串要不要拦？
→ `args` 不是 dict 我入口就返回一条错误，不让它在 `.items()` 上崩。必填传 `None`：字段在，所以必填检查过，但类型检查会报——除非 schema 允许 `null`，那就该过。枚举里有 `1` 而传 `True`：`True == 1` 在 Python 里成立，`in` 判断会误判通过，真要较真得先比类型再比值，我会当场把这点说出来并补上。超长字符串属于业务约束，schema 里写 `maxLength` 我就查，没写我不发明上限，但执行层对结果截断是另一回事。限时手写我先写必填+类型+枚举三件套，`bool` 坑和 `additionalProperties` 是我预备好主动展示的两个细节。

## 常见踩坑

- 用 `isinstance(value, int)` 检查整数，不先排除 `bool`。Python 里 `True` 是 `int` 的实例。
- 一次只返回第一条错误。模型改完这一处，下一轮才看到下一处。
- schema 没写 `additionalProperties: false`，校验器却自己拒绝多余字段。
- 枚举判断只写 `value in enum`。`True == 1`，枚举里有 `1` 时会被误判通过。

## 证据与来源

- [JSON Schema — Draft 2020-12](https://json-schema.org/draft/2020-12) — 规范一手源：`required`、`enum`、`additionalProperties` 的语义以它为准
- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling) — 官方一手：工具参数用 JSON Schema 定义、strict 模式的约束条件
- [Pydantic — Models](https://pydantic.dev/docs/validation/2.10/concepts/models/) — 官方文档：生产环境用模型做校验的参考实现
- 证据等级说明：schema 语义为规范一手；「错误攒齐再报」是我基于反馈式重试的工程取舍

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 限时 20 分钟手写校验器：必填、类型、枚举、`additionalProperties` 四件齐全
- [ ] 亲手验三个坑：`days=True` 被拦、`1.0` 过 integer、没写 `additionalProperties` 时额外字段不报错
- [ ] L3 四个边界（非 dict、`None`、枚举撞 `True`、超长字符串）能逐个说清处理
