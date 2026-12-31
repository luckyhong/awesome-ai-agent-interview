<!-- question-metadata
---
id: VER-005
volume: 验真卷
chapter: 验真卷
tracks: [agent, 应用, fde, 平台]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：保证 AI 生成代码质量 16 位作者 / 18 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q5. 现场允许用 AI 编程时，怎样使用与验收？

`验真卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 低 · 国内常见问法：怎么保证 AI 写出来的代码能用？现场用 AI 写代码时你怎么查？

[English](../../questions-en/19-verification/05-live-coding-with-ai.md)

## 30 秒速答

> 先确认面试规则和允许的工具；若允许，自己澄清需求、写验收例和边界，借 AI 提案或生成局部实现，再逐段检查、执行测试并解释改动。禁止 AI 的场次就独立完成。

## 原理图解

例题：实现重试器，收到 Retry-After=20 时而预算只剩 10 秒应失败。先写断言：最多一次调用、无 sleep、返回明确错误。再请 AI 提供局部 diff，运行该测试，并加入认证失败和超时后的幂等状态查询。

Canva 的官方博客是某家公司在特定时期采用 AI 面试的实例，不能推广到所有公司。不要向不允许的工具上传面试题、账户、公司代码或私密信息；面试官问一行代码时应能解释和修改。

## 追问链

**L1（概念）**：什么先做？
→ 澄清输入输出与约束，再写反例。

**L2（工程）**：AI 生成测试也可信吗？
→ 先独立核对预期，避免实现与测试同错。

**L3（验真）**：现场不能用 AI？
→ 遵守规定，用自己的实现和思考。

## 常见踩坑

- 未经允许使用工具
- 运行一次成功就交卷
- 只朗读 AI 解释。

## 证据与来源

- [Canva AI interview example (2025)](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/)

## 过关标准（掌握门禁）

先闭卷写 [COD-005](../16-coding-challenges/05-llm-api-retry-wrapper.md)，再模拟允许 AI 的场次，记录两次测试、耗时和自己发现的缺陷。
