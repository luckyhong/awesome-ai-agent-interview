<!-- question-metadata
---
id: BKE-008
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q8. 可观测性三件套是什么？Agent 的 trace 应该记什么？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/08-observability-logs-metrics-traces.md)

## 30 秒速答

> 指标看趋势和告警，日志看单事件，Trace 将一次任务中的 spans 关联起来。Agent 要额外追踪决策步骤、模型/工具耗时、token、结果状态与证据引用。默认只收集脱敏必要元数据，不能无条件记录完整提示或工具结果。

## 原理图解

| 信号 | 例子 |
|---|---|
| Metric | 完整成功率、P95、队列等待、token/成功任务、关键拒绝 |
| Log | task_id、事件类型、错误类别、时间、状态 |
| Trace | 根任务、模型调用、检索、工具和审批跨度；关联上下文 |

根任务开始 0 结束 100ms，两个并行 spans 各 70 和 65ms，不能相加成 135ms；等待和重叠要从真实时间轴分析。数据敏感时记录受权证据引用、版本、验证结果，确需调试原文时单独评估权限、保留期和访问审计。用户 ID 不作为高基数指标标签；按适当租户层级聚合，避免成本及隐私问题。

成功率必须用真实业务终态，不算排队或生成流。观测出错不应改变授权和任务事实。对长任务明确 trace/task 的生命周期与重试关联。

## 追问链

**L1 (概念层)**：日志能替代 Trace 吗？
→ 单事件不自动表达因果和关键路径；三种信号互补。

**L2 (工程层)**：如何让问题可复现又不泄密？
→ 用脱敏元数据、版本和权限受控 fixture；少量受控原始样本而非全量。

**L3 (验真层)**：如何设告警？
→ 按 SLA、分母、窗口和影响定义队列等待、成功、成本、关键失败，构造故障验证告警。

## 常见踩坑

- 把子 spans 求和当总耗时。
- 记录完整秘密和用户文件。
- 只看 HTTP 200 数量。

## 证据与来源

- [OpenTelemetry — Signals](https://opentelemetry.io/docs/concepts/signals/) — 日志、指标、Trace 概念。
- [OpenTelemetry — GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md) — 版本化 GenAI 命名；部署以锁定版本为准。

## 过关标准（掌握门禁）

- [ ] 给同一任务画 logs/metrics/trace 三种记录。
- [ ] 用并行 span 例子说明根时长。
- [ ] 写出一个有分母、窗口和门限的验收指标。
