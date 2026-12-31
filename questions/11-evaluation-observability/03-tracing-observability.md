<!-- question-metadata
---
id: EVL-003
volume: 区分卷
chapter: 评估与可观测性
tracks: [agent, 应用, fde, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 38 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. Agent 系统的可观测性（Observability）该怎么搭建？Trace 里应该记录什么？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/11-evaluation-observability/03-tracing-observability.md)

国内高频 中 · 国内常见问法：用户说这次回答很蠢，你怎么定位？失败样本会不会回流？

## 30 秒速答

> 一次任务 Trace 用关联 ID 将模型调用、检索、工具、权限检查、交接和真实结果串起来；每个 Span 记录类型、父节点、开始/结束、状态、版本与必要计量。默认记结构和脱敏元数据，不默认存完整对话或私有推理。Trace 用来定位发生了什么，不保证能按原路径重新执行。

## 原理图解

![EVL-003 — 原理图解](../../assets/diagrams/evl-003-trace.png)

源文件: [evl-003-trace.excalidraw](../../assets/diagrams/evl-003-trace.excalidraw)

用户问「为什么学习报告没生成？」把一次请求按任务 ID 拆成可查的节点：

| Span | 最小必要记录 |
|---|---|
| task | trace_id、脱敏任务类别、发布版本、最终真实状态 |
| model | span_id、parent_id、模型/Prompt 版本、耗时、输入输出 token |
| retrieval | 索引版本、授权候选 ID、结果数量、耗时 |
| tool / approval | 操作 ID、工具名、权限结论、回执状态、耗时 |
| handoff | 源/目标节点、状态引用、失败原因 |

日志里的「success」只能说明该节点报告成功，仍需对账业务结果。并发子节点耗时不能直接相加为用户端总延迟；Trace 的根跨度与排队时间才是正确口径。

先记录元数据；只有业务允许、诊断必要且保护充分，才短期保留经脱敏的正文。失败优先保留的采样策略需要足够缓存与预算，也不能保证任何事故都不丢。把匿名可复现失败转成离线夹具，避免将真实用户内容复制到公开面试题库。

Trace 可以帮助重建场景，外部写入不能因为回放而再执行。

## 可运行 Lab

[原理实验 labs/evl-003](../../labs/evl-003/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/evl-003/lab.py
(cd labs/evl-003 && python3 test_lab.py)
```

固定 span 时序模拟并行查询、末尾实际失败；只导出允许的元数据，不输出正文。不是完整的 OpenTelemetry 实现，字段白名单也不保证字段值已经脱敏。

## 追问链

**L1（概念层）**：Trace、span、thread 有何区别？
→ trace 对应一次关联执行；span 是其中一步；thread 是可跨多次任务的会话范围。

**L2（工程层）**：怎么记录敏感信息？
→ 默认不记正文/凭据/推理；必要时按字段脱敏，限制访问和留存。

**L3（验真层）**：如何证明故障可定位？
→ 用故障注入检出断链、缺版本、真实结果不符和并行计时错误；报告覆盖与损失。

## 常见踩坑

- 将完整用户原文和秘密写入 Trace。
- 把 span 成功视为任务成功。
- 回放真实写入。

## 证据与来源

- [OpenTelemetry — GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — 生成式 AI 遥测字段规范入口；具体版本需固定。
- [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/) — 轨迹与敏感信息配置。
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — 任务、试验、评分器、真实结果与人工校准。
- 国内频次依据见 [面经来源](../../interviews/china-hot/SOURCES.md)，问法为改写。

## 过关标准（掌握门禁）

- [ ] 画出有并发检索的 Trace 树。
- [ ] 解释真实根耗时与子节点之和的区别。
- [ ] 跑 Lab 并验证日志不含人造隐私值。
