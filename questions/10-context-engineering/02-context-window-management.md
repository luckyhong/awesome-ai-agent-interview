<!-- question-metadata
---
id: CTX-002
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. Agent 运行很多步之后，上下文会超限，怎么管理？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/10-context-engineering/02-context-window-management.md)

国内高频 高 · 国内常见问法：上下文太长怎么办？压缩之后留什么？

## 30 秒速答

> 先计算有效输入预算：窗口容量扣掉输出和必要预留。稳定约束、待执行操作、工具 ID 与结果保真；大工具返回外部化、相关历史按需取回；低价值历史裁剪或摘要。摘要不是无损，也不能代替状态记录。超预算时明确停止或选择必要信息，而不是随意截断。

## 原理图解

![CTX-002 — 原理图解](../../assets/diagrams/ctx-002-compression.png)

源文件: [ctx-002-compression.excalidraw](../../assets/diagrams/ctx-002-compression.excalidraw)

任务申请 128,000 token 的窗口，先保留 25,000 给配置、工具、证据预留和输出空间；每轮新增 3,400 token。无控制时，第 31 轮占用 25,000 + 31×3,400 = 130,400，超限。这个数是教学假设，不是某模型规格。

| 操作 | 何时选 |
|---|---|
| 裁剪 | 可由当前状态覆盖、不再必要的历史 |
| 外部化工具结果 | 大结果有可信存储、权限、引用与取回逻辑 |
| 摘要 | 远期历史需要保留核心语义，但需验证约束没有遗漏 |
| 拆分或停止 | 当前请求与不可裁内容也容纳不下 |

避免只按消息数截断：工具请求和对应回执是一组；未确认写入的参数仍需精确保留。旧摘要也可能过期，要带来源版本并允许再读原文。外部化有读取延迟、存储及生命周期成本，不意味着无限窗口。

先验证本次调用实际 token（供应商计量/Tokenizer），再根据真实占用调整策略。

## 可运行 Lab

[原理实验 labs/ctx-002](../../labs/ctx-002/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/ctx-002/lab.py
(cd labs/ctx-002 && python3 test_lab.py)
```

固定 token 假设比较 40 步。预测无控制、滑窗、外部化峰值；注意外部化保留的是可取回的工具原文，不是全部工具原文仍在工作上下文。

## 追问链

**L1（概念层）**：窗口 128K 就能输入 128K 吗？
→ 要看接口限制与输出预留，不能用满窗口再要求任意长输出。

**L2（工程层）**：摘要删掉待确认操作怎么办？
→ 操作参数与审批存在结构化状态；不要让摘要成为授权依据。

**L3（验真层）**：如何量化效果？
→ 同任务测实际输入、峰值、溢出、取回延迟及约束回归。

## 常见踩坑

- 窗口不留输出预算。
- 把模型摘要当审批凭证。
- 外部化后认为上下文仍保留原文。

## 证据与来源

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 上下文组织、按需获取和压缩的工程建议。
- 国内频次依据见 [面经来源](../../interviews/china-hot/SOURCES.md)，问法为改写。

## 过关标准（掌握门禁）

- [ ] 推导第 31 步超限。
- [ ] 跑 Lab 并区分上下文内与外部保留。
- [ ] 设计一次摘要丢约束的回归。
