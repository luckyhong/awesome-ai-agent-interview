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

# Q5. A2A（Agent2Agent）协议是什么，解决了什么问题？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

## 30 秒速答

> A2A 是 Google 主导发起（后捐赠给 Linux Foundation）的开放协议，标准化了**不同厂商、不同框架做的 Agent 之间**怎么互相发现能力、传递任务、返回结果，解决的是"Agent 之间的互操作性"问题。可以类比 MCP 解决的是"Agent 怎么标准化地调用工具/数据源"，A2A 解决的是"Agent 怎么标准化地调用另一个 Agent"——两者是互补关系，不是竞争关系。

## 原理图解

先分清两条边：MCP 是应用去接工具，A2A 是一个 Agent 把任务交给另一个 Agent。

![A2A 和 MCP 的分工](../../assets/diagrams/mas-005-a2a-vs-mcp.png)

源文件：[mas-005-a2a-vs-mcp.excalidraw](../../assets/diagrams/mas-005-a2a-vs-mcp.excalidraw)。

**要解决的问题**：企业里的 Agent 往往来自不同团队、不同厂商、用不同框架做的（可能一个用 LangGraph、一个用 AutoGen、还有厂商提供的黑盒 Agent 服务）。没有标准协议时，让这些 Agent 互相协作只能各自定制对接方式，成本高且难以扩展——新增一个外部 Agent 就要重新写一套对接逻辑。A2A 提供了一套通用协议，任何遵循 A2A 规范的 Agent 都能被其他遵循同一规范的 Agent 发现和调用，不需要关心对方内部用什么框架实现。

**核心组成**：

- **Agent Card**：每个 A2A Agent 对外发布一份"名片"（JSON 格式的元数据），描述自己的能力、支持的技能、接口地址，其他 Agent 通过读取 Agent Card 了解"这个 Agent 能干什么、怎么调用它"，类似服务发现机制
- **Task**：A2A 里协作的基本单位是"任务"，一个 Agent 向另一个 Agent 发起一个 Task 请求（通过 HTTP + JSON-RPC），任务可以是同步完成也可以是长时间运行、通过流式更新汇报进度（Server-Sent Events）
- **消息与产物（Artifacts）**：Agent 之间交换的内容标准化为消息（文本、文件、结构化数据等多种模态）和产物（任务完成后的具体输出），有统一的格式约定

**和 MCP 的关系**：两者定位不同但互补——**MCP 标准化"Agent ↔ 工具/数据源"这条边**（Agent 怎么发现和调用一个数据库、一个 API），**A2A 标准化"Agent ↔ Agent"这条边**（一个 Agent 怎么把任务委派给另一个独立的 Agent 并拿到结果）。一个复杂系统里，Agent 内部用 MCP 接入工具，Agent 之间用 A2A 互相协作，两套协议共存并不冲突。

**现实意义**：对面试和实际工程来说，理解 A2A 的价值不在于背诵协议细节，而在于理解它反映的行业趋势——**Agent 生态正在从"各家自己封闭一套"走向"标准化互操作"**，这和早期 Web 服务从各种私有 RPC 走向 REST/HTTP 标准化是类似的演进逻辑。

**截至 2026 年 12 月的现状**：A2A 已发布 1.0 稳定版（2026 年 3 月），规范以 a2a.proto 为单一权威定义，支持 JSON-RPC、gRPC、HTTP+JSON 三种绑定；治理上先捐给 Linux Foundation，2026 年 8 月又进了其旗下的 Agentic AI Foundation，和 MCP 成了同门。说句实话：协议和生态声势都起来了，但公开的跨公司生产部署案例还不多，多数落地在同一云平台内部。面试时我会把这句实话说出来——知道协议、也知道它的实际水位，比只会背概念可信。

## 追问链

**L1（概念层）**：A2A 和 MCP 到底什么关系？会不会合并？
→ 分工不同：MCP 管 Agent 到工具/数据源这条边，A2A 管 Agent 到 Agent 这条边。现在两者同属 Agentic AI Foundation，定位互补、保持独立是官方口径。会不会合并没人能打包票，答「目前互补、看生态演进」是诚实的答法。

**L2（工程层）**：A2A 出现之前跨框架怎么协作？上了 A2A 要改什么？
→ 之前靠定制适配层：把外部 Agent 包成自己框架的「伪工具」，接一个写一套。上了 A2A，主要是三件事：发布 Agent Card 说明能力、按 Task 语义收发任务、处理长任务的流式进度和鉴权。对方内部用什么框架，你不用再管。

**L3（验真层）**：你们真接过外部 Agent 吗？对接时踩了什么坑？
→ 要答得出细节：Agent Card 怎么发现和校验、鉴权怎么做、长任务超时和重试怎么处理、对方版本和你们不一致时怎么办。没真接过就直说没接过，再讲清如果接会先验证哪三件事——装作接过，一追问就穿。

## 常见踩坑

- 把 A2A 和 MCP 说成互相替代。一个连 Agent 和工具，一个连 Agent 和 Agent。
- 把协议声势当成已经有大量跨公司生产案例。公开案例还不多。
- 没接过外部 Agent，却把对接细节说得很满。没接过就直说。

## 证据与来源

- [A2A 协议官方规范](https://a2a-protocol.org/dev/specification/) — 官方一手：1.0 稳定版，Agent Card、Task、三种协议绑定
- [A2A GitHub 仓库](https://github.com/a2aproject/A2A) — 官方一手：Linux Foundation 托管，版本与发布记录
- 证据等级说明：版本与治理信息核对到 2026 年 12 月；「跨公司生产案例还不多」是我查公开资料后的判断

## 过关标准（掌握门禁）

- [ ] 闭卷说清 A2A 解决什么、和 MCP 怎么分工
- [ ] 能画出一次 A2A 任务从发现到完成的完整流程
- [ ] L3 追问能诚实交代接没接过、坑在哪
