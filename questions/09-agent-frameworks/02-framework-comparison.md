<!-- question-metadata
---
id: FRM-002
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
---
-->

# Q2. LangGraph / AutoGen / CrewAI 这些主流 Agent 框架该怎么选？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/02-framework-comparison.md)

## 30 秒速答

> 看控制流、持久化、团队语言和真实部署约束，不背框架排名。需要显式有状态图可评估 LangGraph，角色任务抽象可评估 CrewAI，已有 AutoGen 项目看 Microsoft Agent Framework 的迁移路径。先用相同任务做小型验证。

## 原理图解

| 候选 | 首先验证什么 |
|---|---|
| LangGraph | 显式状态、条件边、中断恢复和 reducer |
| CrewAI | Flow 管可预测流程，Crew 负责委派；测试共享状态与退出 |
| Microsoft Agent Framework | typed workflow、.NET/Python 团队适配、迁移差异 |
| AutoGen 存量系统 | 锁版本、依赖维护、迁移风险和实际安全支持 |
| 自己的 Loop | 最少抽象，自己负责终止、工具、授权与恢复 |

已有项目不能仅凭“过时”重写。Microsoft 的迁移文档明确介绍 AutoGen 到 Agent Framework 的差别；选新项目时应核对仓库维护与安全更新状态，不以文章发布日期代替锁定依赖的验收。CrewAI Flow 与 Crew 也不是非此即彼。

设一个付费 API 调用失败、审批等待、重启后恢复的固定任务；让每个候选实现一份最小样例。评估代码可读性、调试时间、模型适配、失败状态、实际部署与许可证。无满足项则继续使用自有 Loop。

## 追问链

**L1 (概念层)**：框架选型从哪个指标开始？
→ 不可妥协的业务约束，如恢复、授权、数据驻留和维护支持；之后比较开发成本。

**L2 (工程层)**：怎样迁移而非重写？
→ 保留业务工具契约和评估集，适配编排层；先双跑只读路径，迁移状态有版本和回滚。

**L3 (验真层)**：如何排除供应商宣传的偏差？
→ 用相同案例、模型、工具和成功判据，记录部署依赖、许可证、锁定版本及缺项。

## 常见踩坑

- 把 GitHub star 当生产能力。
- 按框架名直接猜性能。
- 忽略已有业务迁移成本。

## 证据与来源

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — 图运行时与显式控制流。
- [CrewAI — Introduction](https://docs.crewai.com/en/introduction) — Flow 与 Crew 的不同职责。
- [Microsoft — AutoGen migration](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/) — 迁移的控制流和接口差异。
- [AutoGen repository](https://github.com/microsoft/autogen) — 维护状态以官方仓库为准。

## 过关标准（掌握门禁）

- [ ] 为三个候选写明确的一票否决条件。
- [ ] 给出恢复、审批和取消三个 PoC 用例。
- [ ] 用验证结果而非品牌解释取舍。
