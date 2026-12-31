<!-- question-metadata
---
id: MAS-005
volume: 分轨卷
chapter: 多智能体协作系统
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q5. A2A（Agent2Agent）协议是什么，解决了什么问题？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/06-multi-agent-systems/05-a2a-protocol.md)

## 30 秒速答

> A2A 用统一协议连接独立 Agent 服务，让客户端发现远端能力、发送请求、追踪任务和获取产物，而不必知道远端内部框架。MCP 偏工具和数据能力，A2A 偏代理间交互与任务生命周期；两者不会自动建立信任。

## 原理图解

以下以 A2A v1.0.1 文档为例，不把候选版本或不同 SDK 当成同一接口。课程助手委托远端报告 Agent：

1. 从已配置的可信服务取得 Agent Card，了解能力、端点和认证要求。
2. 应用认证并明确委托范围，发送 Message（由 Part 组成）。
3. 简单请求可能直接返回 Message；长期工作可返回 Task，通过任务 ID 跟踪状态。
4. Task 需要补充输入时，按协议继续；产物 Artifact 是结果文件或结构化内容，不等于聊天消息。完成后验证产物身份、版本和内容。
5. 取消请求或超时不保证外部副作用被撤销；遵循远端状态和业务核验。

Agent Card 是能力声明，不是身份凭证。不同协议绑定、版本、扩展、认证能力不能靠名称推断。跨公司共享数据前仍需单独审批。

![Q5. A2A（Agent2Agent）协议是什么，解决了什么问题？](../../assets/diagrams/mas-005-a2a-vs-mcp.png)

[可编辑源文件](../../assets/diagrams/mas-005-a2a-vs-mcp.excalidraw)

## 追问链

**L1 (概念层)**：A2A 和 MCP 能同时使用？
→ 可以。远端 Agent 可内部通过 MCP 使用课程数据工具。

**L2 (工程层)**：远端任务超时怎么处理？
→ 保留任务 ID 查询或按协议取消；区分结果未知与失败，不重复创建任务。

**L3 (验真层)**：怎么验收？
→ 测试协商版本、鉴权拒绝、直接 Message、长 Task、需要输入、任务完成无产物、取消后的状态；记录真实互操作版本。

## 常见踩坑

- 把每个请求都假定为 Task。
- 把 Card 当授权。
- 将任务结束等同于结果有效。

## 证据与来源

- [A2A v1.0.1 — Core concepts](https://a2a-protocol.org/v1.0.1/topics/key-concepts/) — 固定版本的 Agent Card、消息、任务和产物。
- [A2A — Life of a Task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — 任务状态与产物生命周期。
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host、Client、Server 分工。

## 过关标准（掌握门禁）

- [ ] 画从发现、发送到结果核验的任务流程。
- [ ] 区分 Message、Task、Artifact。
- [ ] 说明远端超时后为什么不能盲目重发。
