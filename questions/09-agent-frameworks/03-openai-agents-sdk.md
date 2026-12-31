<!-- question-metadata
---
id: FRM-003
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
---
-->

# Q3. OpenAI Agents SDK 有什么特点，和其他框架比核心差异在哪？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/03-openai-agents-sdk.md)

## 30 秒速答

> Agents SDK 把模型调用、工具执行、Agent 交接、会话和追踪组织成较高层的运行接口。Agent 是配置，Runner 驱动运行；Handoff 转移当前控制，Agent-as-tool 则把专员作为子任务。应用仍要控制权限、状态和真实成功。

## 原理图解

用课程咨询路由：一般问答由接待 Agent 处理，课程专家可以作为工具返回证据，或通过 Handoff 接管交互。区别在于谁负责下一轮及最终回复。

| 抽象 | 设计时要决定的事 |
|---|---|
| Agent / Runner | 指令、模型、可用工具、运行预算 |
| Tools / Handoffs | 是否仅委派工作或转移会话控制 |
| Sessions | 对话历史保留策略，不替代业务事务 |
| Guardrails | 哪些输入/输出/工具可校验，何时阻断 |
| Tracing | 关联步骤和错误，敏感数据最小化 |

SDK 的输入、工具、输出护栏覆盖范围取决于执行接口与配置。输出护栏不能撤销已执行的动作。工具审批和业务授权仍应在执行前，明确模型接入能力和升级兼容性。模型适配层不代表所有供应商行为一致；与 LangGraph 的差别主要是抽象与控制方式，不是必然的性能差异。

## 追问链

**L1 (概念层)**：什么时候 Agent-as-tool？
→ 原 Agent 要保留整体控制，只从专员取得可检查结果。

**L2 (工程层)**：会话和业务状态为什么分开？
→ 对话历史可能被压缩或清除；审批、任务状态、订单等需独立可信存储。

**L3 (验真层)**：怎样验收 SDK 封装？
→ 用固定轨迹测试错误工具调用、handoff 循环、未批准写入、失败恢复、追踪脱敏；记录 SDK 版。

## 常见踩坑

- 认为 Handoff 自带权限继承。
- 把 Session 当事务数据库。
- 把输出过滤当执行前审批。

## 证据与来源

- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — 不同编排方式与应用代码控制流程。
- [OpenAI Agents SDK — Agents](https://openai.github.io/openai-agents-python/agents/) — Agent 和 Runner 抽象。
- [Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — 护栏覆盖范围与执行配置。

## 过关标准（掌握门禁）

- [ ] 画 Agent-as-tool 和 Handoff 两种流程。
- [ ] 明确 Runner、应用、工具服务各自职责。
- [ ] 给出两个不同接口的护栏测试。
