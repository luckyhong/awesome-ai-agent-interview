<!-- question-metadata
---
id: MCP-001
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-29
half_life_days: 180
lab: labs/mcp-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. MCP（Model Context Protocol）是什么？解决了什么问题？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

国内高频 中 · 国内常见问法：MCP 底层走什么？本地进程和远程服务有什么差别？

## 30 秒速答

> MCP 是 Anthropic 2024 年 11 月提出、2025 年 12 月捐给 Linux 基金会 Agentic AI Foundation 的开放协议，标准化了 **AI 应用怎么连接外部数据源和工具**。在 MCP 出现之前，每接入一个新的数据源（数据库、文件系统、第三方 API）都要为每个 AI 应用单独写一套定制集成代码——M 个应用 × N 个数据源，就要写 M×N 套集成。MCP 把这个问题变成"数据源只需要实现一次 MCP Server，任何支持 MCP 的应用都能直接接入"，把 M×N 的集成成本降低到 M+N（每个数据源写一次 Server，每个应用写一次 Client 支持）。常被类比为"AI 应用的 USB-C 接口"——统一的物理接口，背后接的是什么设备不需要每次单独适配。

## 原理图解

**MCP 之前的问题**：假设有 5 个 AI 应用（比如不同的 IDE 插件、聊天客户端）想要接入 10 种数据源（GitHub、Slack、本地文件系统、数据库等），如果每个应用要接入每个数据源都要写一套定制代码，理论上需要 50 套集成逻辑，而且任何一方（应用或数据源）的接口变化都可能牵连所有对接过的另一方。这是典型的 M×N 集成问题。

**MCP 的解决思路**：定义一套标准协议（基于 JSON-RPC），规定"数据源/工具提供方该怎么描述自己有什么能力、怎么响应调用请求"，以及"AI 应用该怎么发现和调用这些能力"。数据源方只需要实现一次符合 MCP 规范的 Server，任何支持 MCP 协议的 AI 应用（Client）就能直接连接使用，不需要为每个应用单独适配。集成成本从 M×N 降到 M+N。

**MCP 提供的核心能力抽象**（细节见 [02-mcp-architecture.md](02-mcp-architecture.md)）：

- **Tools**：可供模型调用执行动作的函数（类似 Function Calling，但是跨应用标准化的）
- **Resources**：可供读取的结构化数据/上下文（比如文件内容、数据库记录）
- **Prompts**：预定义的、可复用的 Prompt 模板

**为什么这在 Agent 生态里很重要**：Agent 的能力上限很大程度取决于它能接入多少高质量的数据源和工具。没有标准协议时，每个 Agent 框架/应用都要重新造轮子对接常见数据源；有了 MCP，社区可以共建一个数据源/工具的生态（各种 MCP Server 开源实现），任何遵循协议的 Agent 应用直接复用，这也是本项目提到的 [A2A 协议](../06-multi-agent-systems/05-a2a-protocol.md)出现的类似动机——行业正从"各家私有集成"走向"标准化互操作"。

## 可运行 Lab

`labs/mcp-001/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。

这是玩具，不是 MCP 协议。3 个应用、2 个工具时，各写各的要 6 次对接，按共同约定是 5 次。模型只提出调用哪个工具，真正执行的是工具那边。

## 追问链

**L1（概念层）**：MCP 和 REST API 有什么区别，为什么不直接用 REST？
→ REST 解决的是「机器怎么调机器」，每个 API 的文档格式、认证、参数约定各写各的，模型要接入还得逐个适配。MCP 多了一层面向模型消费的约定：能力怎么被发现、怎么被结构化描述、调用结果怎么回。说白了，REST 是接口，MCP 是「给模型看的接口说明书格式」。

**L2（工程层）**：MCP 只能跑在本地吗？远程服务怎么接？
→ 两种标准传输：stdio 跑本地子进程，Streamable HTTP 接远程服务。远程这条路 2026 年变了样：现行规范是 2026-07-28 版，协议层改成无状态——没有 initialize 握手、没有会话 ID，每个请求自带协议版本和客户端能力。服务端要实现 `server/discover`。客户端可以先调它问能力，也可以直接发别的请求；调用这一步是可选的。好处是远程 Server 能像普通 HTTP 服务一样水平扩、跑在无状态基础设施上，不用做会话亲和。老版本（2025-11-25、2025-06-18）还有大量客户端在用，服务端通常要同时兼容。

**L3（验真层）**：你说你接入过 MCP，接入的是哪个 Server？协议版本是多少？踩过什么坑？
→ 答得出具体 Server 名、传输方式、版本兼容问题（比如客户端还停在旧版握手流程），才算真接过。只会背「M×N 变 M+N」的，面试官下一句就会问到版本和传输，答不上来就露馅。

## 常见踩坑

- 把 MCP 说成 Function Calling 的替代。模型仍然靠 Function Calling 提出调用。
- 把 2025 年的 initialize 握手，说成现行规范还在用。
- 只背 M×N 变 M+N，说不出自己接过的 Server、传输方式和版本。

## 证据与来源

- [Model Context Protocol 官方文档](https://modelcontextprotocol.io/) — 协议规范与设计动机，官方一手
- [Anthropic — Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — 2024 年 11 月发布公告，M×N 问题的原始出处
- [Anthropic — Donating the Model Context Protocol and establishing the Agentic AI Foundation](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) — 2025 年 12 月 MCP 捐给 Linux 基金会旗下的 Agentic AI Foundation，不再是某一家公司的私有协议；公告里给了当时的生态数字：1 万多个公开 Server、Python 与 TypeScript SDK 月下载量合计 9700 万次以上
- [MCP 官方博客 — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 现行规范版本，无状态核心的官方说明
- 证据等级说明：协议定义、版本、治理归属为官方一手；「USB-C 接口」的类比是官方发布时就用的说法；生态规模数字引自捐赠公告，是 2025 年 12 月的时点数，别当成今天的数报

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，能讲清 M×N 到 M+N
- [ ] 说得出当前规范版本和它最大的变化（无状态）
- [ ] L3 追问能用自己真实接入过的 Server 回答
