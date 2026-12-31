<!-- question-metadata
---
id: FRM-007
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-10-19 至 12-20 统计：16 位作者 / 18 场。这段样本不和 8 月到 10 月的排名混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
---
-->

# Q7. Java 和 Go 做 Agent，框架怎么选？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 / 平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/07-java-go-agent-frameworks.md)

国内高频 低 · 国内常见问法：团队是 Java 或 Go，做 Agent 用 Spring AI、LangChain4j 还是 Eino？

## 30 秒速答

> 先尊重已有服务、部署与团队能力。Java/Spring 可评估 Spring AI，非 Spring Java 可评估 LangChain4j；Go 可评估 Eino 或直接 SDK。Python 不必成为所有业务的运行时。选型要测工具契约、取消、流式、鉴权和恢复。

## 原理图解

| 环境 | 可以先看 | 试验重点 |
|---|---|---|
| Java + Spring | Spring AI | 现有 DI、认证、模型与检索集成 |
| Java 非 Spring | LangChain4j | 类型接口、tool calling、运行环境 |
| Go 服务 | Eino | 组件/图编排、context deadline、并发与取消 |
| 多语言 | HTTP 或 MCP/A2A 接口 | 明确版本、序列化、身份和追踪 |

框架能力随版本变化，实际以仓库锁定依赖和运行测试为准。可以 Python 做实验、Java/Go 承担生产业务；不要为统一语言而把后端事务放在模型服务中。移动和前端负责交互、流展示与取消反馈，服务端负责身份、审批和数据访问。

例：课程助手调用已有 Java 课程服务和 Go 进度服务。先做只读契约测试；如果某模型工具适配不支持结构化字段，在适配层显式校验。跨语言任务需传请求 ID、任务 ID 和 deadline，而不是无法反序列化的框架内部对象。

![Q7. Java 和 Go 做 Agent，框架怎么选？](../../assets/diagrams/frm-007-java-go-frameworks.png)

[可编辑源文件](../../assets/diagrams/frm-007-java-go-frameworks.excalidraw)

## 追问链

**L1 (概念层)**：一定要重写已有 Java 后端？
→ 不。保留服务和业务约束，新增 Agent 编排层或同语言组件。

**L2 (工程层)**：语言性能是否决定 Agent 延迟？
→ 不能直接推断。测量模型、网络、检索和工具各自耗时，再优化实际瓶颈。

**L3 (验真层)**：如何做多语言验收？
→ 同一请求/结果 JSON fixture，测试向后兼容、超时、取消、跨租户隔离和失败恢复；记录版本与部署。

## 常见踩坑

- 因教程是 Python 就重写生产系统。
- 把框架支持模型等同于工具能力完全兼容。
- 丢失跨服务 deadline 和请求身份。

## 证据与来源

- [Spring AI reference](https://docs.spring.io/spring-ai/reference/) — Spring 生态的模型、工具和检索集成。
- [LangChain4j — Introduction](https://docs.langchain4j.dev/intro/) — Java 原生库与应用集成。
- [Eino repository](https://github.com/cloudwego/eino) — Go 组件与图编排。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 按已有语言挑两个候选，写最小 PoC 计划。
- [ ] 画客户端、编排和业务服务的边界。
- [ ] 列出跨语言契约测试及迁移回滚步骤。
