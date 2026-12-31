<!-- question-metadata
---
id: COD-002
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-002/lab.py
asked_in_interviews: 0
---
-->

# Q2. 手写 Function Calling 参数校验器

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/16-coding-challenges/02-tool-call-validator.md)

## 30 秒速答

> 先按 Schema 检查对象、必填、类型、枚举和额外字段，再按业务规则验证权限和值域。手写只覆盖明确声明的子集；遇到未实现的规则应拒绝配置而非默认通过。

## 原理图解

题设为平坦对象，支持 string、boolean、integer、number、null 和 enum；不实现嵌套对象、数组、引用或联合类型。输入 {city: 杭州, days: true} 必须拒绝，虽然 Python 中 bool 是 int 的子类；1.0 在 JSON Schema 中可满足 integer。枚举判断也要区分 true 和 1，拒绝非有限浮点数。

schema 合法不代表业务合法。days=-1 即使满足 integer，也可能违反查询范围。生产使用规范兼容的校验库、明确业务约束并在执行前按当前用户鉴权。拒绝不认识的工具定义比静默放行更安全。

## 可运行 Lab

先独立实现，再和本地参考代码及测试对照。

[参考实现](../../labs/cod-002/lab.py)

```bash
python3 labs/cod-002/lab.py
(cd labs/cod-002 && python3 test_lab.py)
```

真实 Python 校验断言，严格限定平坦 Schema 子集；不是完整规范校验器。

## 追问链

**L1（概念）**：为何 1.0 可通过？
→ 规范以数学值而非小数点表示判断整数。

**L2（工程）**：严格生成还要校验吗？
→ 还需要业务校验、鉴权，并处理拒答与截断。

**L3（验真）**：增加 minimum 却未实现？
→ 配置应报错，补支持后为负值写测试。

## 常见踩坑

- isinstance(True,int) 放过布尔值
- 枚举直接用 Python in
- 把未知 Schema 关键字当成功。

## 证据与来源

- [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)
- [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Pydantic models](https://pydantic.dev/docs/validation/2.10/concepts/models/)
- [JSON Schema numeric types](https://json-schema.org/understanding-json-schema/reference/numeric)
- [JSON Schema Boolean](https://json-schema.org/understanding-json-schema/reference/boolean)

## 过关标准（掌握门禁）

从空文件实现校验，测试缺失、布尔冒充整数、额外字段、多处错误、不支持的 schema 与非有限数，并解释哪类业务约束不应靠 Prompt。
