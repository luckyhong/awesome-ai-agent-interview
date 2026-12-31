<!-- question-metadata
---
id: PRM-003
volume: 地基卷
chapter: Prompt 工程
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/prm-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：18 位作者 / 18 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. 怎么保证 LLM 输出严格符合指定的 JSON 格式？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/02-prompt-engineering/03-structured-output.md)

国内高频 低 · 国内常见问法：模型输出的 JSON 不稳，有哪些办法？

## 30 秒速答

> 提示词请求 JSON，但不保证合规；JSON mode 若可用可约束语法；原生 Structured Outputs 使用受支持 schema 约束完整、非拒绝输出。应用仍要处理拒绝、截断、错误、业务语义与权限，不能把合法 JSON 自动当成授权执行。

## 原理图解

课程报告预览需要 course_id 与 days。schema 可限制字段类型、必填、枚举和数值范围（以目标接口支持的子集为准）。即便都通过，course_id 可能属于别的用户，days 可能超过实际课程期限。授权和业务状态从可信服务检查，不能用模型声明确认代替。

| 层 | 失败例子 |
|---|---|
| 接口终态 | refusal、incomplete、API error → 不执行 |
| JSON 解析 | 非对象、非法 JSON、重复键 → 拒绝或明确约定 |
| Schema | 缺字段、错误类型、额外字段 |
| 业务规则 | 课程不存在、身份不匹配、日期越界 |
| 执行 | 有效批准、幂等、真实回执 |

流式到达要等待完整调用或内容完成信号；不把半截当参数。可纠错的格式失败有限重试，授权拒绝/明确拒绝不通过重复要求来绕开。生产使用正规 schema 校验库，Lab 只是小型显式规则。

![Q3. 怎么保证 LLM 输出严格符合指定的 JSON 格式？](../../assets/diagrams/prm-003-validation.png)

[可编辑源文件](../../assets/diagrams/prm-003-validation.excalidraw)

## 可运行 Lab

[本地实验](../../labs/prm-003/lab.py)

```bash
python3 labs/prm-003/lab.py
(cd labs/prm-003 && python3 test_lab.py)
```

固定响应夹具与显式校验，无实际约束解码；只产出可检查预览，不产生业务写入。

## 追问链

**L1 (概念层)**：JSON mode 和 Structured Outputs 一样吗？
→ 不一样。前者主要格式，后者约束受支持的 schema；实际接口语义以版本文档为准。

**L2 (工程层)**：schema 已规定 days≥1 还要业务检查？
→ 需要。动态权限、实际课程期限和外部状态不能仅靠静态 schema。

**L3 (验真层)**：怎么验收？
→ 用 refusal、截断、数组、缺字段、布尔代整数、未知课程、别人课程和合法预览，观察不应执行路径。

## 常见踩坑

- JSON 能解析就调用工具。
- 忽略拒绝或 incomplete。
- 将格式错误与权限拒绝一起无限重试。

## 证据与来源

- [OpenAI — Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — 完整非拒绝输出及异常分支。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 画接口状态、解析、schema、业务门禁。
- [ ] 运行失败用例及合法预览。
- [ ] 说明如何处理流式片段。
