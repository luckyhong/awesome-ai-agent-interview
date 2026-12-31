<!-- question-metadata
---
id: MCP-002
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：MCP 原理和传输 25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. MCP 的架构组成是怎样的？Host、Client、Server 各自的角色是什么？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

国内高频 中 · 国内常见问法：MCP 的客户端和服务端怎么分工？一次调用怎么走完？

## 30 秒速答

> 三个角色：**Host** 是用户直接使用的 AI 应用本身（比如一个 IDE、一个聊天客户端），负责管理整个交互和权限；**Client** 是 Host 内部维护的组件，每个 Client 和一个 Server 建立一对一的连接，负责协议层面的通信；**Server** 是实际提供能力的一方（对接具体的数据源/工具），通过标准化的方式对外暴露 Tools（可执行的动作）、Resources（可读取的数据）、Prompts（预置模板）。一个 Host 可以同时连接多个 Server（通过多个 Client 实例），从而聚合多个数据源/工具的能力。

## 原理图解

**Host**：终端用户实际使用的应用程序，比如 Claude Code、某个支持 MCP 的 IDE 插件、聊天客户端。Host 负责整体的用户交互、权限管理（决定允许连接哪些 Server、某个操作是否需要用户确认）、以及把多个 Server 提供的能力汇总后交给底层的 LLM 使用。

**Client**：存在于 Host 内部，每个 Client 实例负责和**一个** Server 维持一对一的连接，负责消息收发。现行规范已经没有协议会话，连接不等于旧版那种 initialize 会话。一个 Host 如果要同时使用多个 Server 的能力（比如同时连接一个 GitHub MCP Server 和一个本地文件系统 MCP Server），会维护多个 Client 实例，分别对应每个连接。

**Server**：实际提供具体能力的一方，独立于 Host 运行（可以是本地进程，也可以是远程服务）。Server 对外暴露三类核心能力：

- **Tools**：模型可以主动调用执行动作的函数（类似 Function Calling），比如"创建一个 GitHub Issue"
- **Resources**：可供读取的结构化上下文数据，比如"某个文件的内容""某张数据库表的记录"，性质上更接近"喂给模型的背景信息"而非"要执行的动作"
- **Prompts**：预定义的、参数化的 Prompt 模板，方便用户/应用复用某个 Server 提供的标准化交互模式

**连接与能力发现的流程**：Host 指定要连接哪些 Server，为每个 Server 创建一个 Client。现行规范（2026-07-28）已经取消了 initialize 握手和协议会话：每个请求自带协议版本与客户端能力。Server 必须实现 `server/discover`，用来返回自己支持的版本、能力和身份。客户端可以先调它，也可以直接发别的请求。老教程里那套握手流程是 2025 版的，面试时提版本能显出你跟得上。需要某个能力时，Host 通过对应 Client 发调用，Server 执行后返回结果。

## 图解

先看角色：Host 是用户打开的应用，里面每个 Client 只连一个 Server。一个 Server 挂了，不该把整个 Host 拖死。

![MCP Host、Client、Server 关系](../../assets/diagrams/mcp-002-architecture.png)

源文件：[mcp-002-architecture.excalidraw](../../assets/diagrams/mcp-002-architecture.excalidraw)。

```mermaid
flowchart TB
    subgraph Host["Host（如 Claude Code / IDE 插件）"]
        LLM[LLM 决策]
        C1[Client 1]
        C2[Client 2]
    end

    S1[("MCP Server A<br/>如 GitHub")]
    S2[("MCP Server B<br/>如 本地文件系统")]

    LLM --> C1
    LLM --> C2
    C1 <-->|Tools/Resources/Prompts| S1
    C2 <-->|Tools/Resources/Prompts| S2
```

## 追问链

**L1（概念层）**：Resources 和 Tools 的界限有时候很模糊，「查数据库」到底算哪个？
→ 看谁做决定。模型根据任务判断「要不要查、查什么」的，是 Tool；应用预先把材料加载进上下文、模型只是读的，是 Resource。同一份数据两种建模都成立，区别在控制权：Tools 是模型驱动，Resources 是应用驱动，Prompts 是用户驱动——这三个「谁驱动」是规范里写明的，面试时报得出来是加分项。

**L2（工程层）**：一个 Server 响应慢或者挂了，会不会拖垮整个 Host？
→ 连接层面不会：每个 Client 只连一个 Server，故障天然隔离。但 Host 实现偷懒就会拖垮：比如等所有 Server 的工具列表都返回才开始对话，一个慢 Server 卡住全场。我的做法是每个 Server 独立超时、工具列表异步加载、单个 Server 失败只降级它自己的能力，并在界面上标出来，别让用户以为工具还在。

**L3（验真层）**：你做过的 Host 或 Client 里，连接了几个 Server？工具总数多少？模型选错工具的比例测过吗？
→ 报得出 Server 数、工具总数、选错率或至少一次真实的选错案例，才算真跑过。工具一多选择准确率就掉，这是接 MCP 之后最先撞上的墙，只谈架构图不谈这个数字的，多半没上线过。

## 常见踩坑

- 把 Client 说成用户打开的应用。用户打开的是 Host，Client 在 Host 里面。
- 还按旧规范讲协议会话。现行请求是无状态的。
- 一个慢 Server 拖住整个 Host，却说成协议本身的问题。

## 证据与来源

- [MCP 官方文档 — Architecture](https://modelcontextprotocol.io/docs/learn/architecture) — Host/Client/Server 三层架构的官方说明
- [MCP 官方博客 — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 现行版取消 initialize 握手与协议会话，能力发现改走 `server/discover`；文中「连接与能力发现」一段按现行版写的，老教程里的握手流程已经过期
- 证据等级说明：三角色划分、三种原语的控制方为官方一手；超时与降级的做法是我自己的工程经验，属作者推断

## 过关标准（掌握门禁）

- [ ] 闭卷画出 Host—Client—Server 关系图，标清一对一连接
- [ ] 说得出 Tools/Resources/Prompts 各由谁驱动
- [ ] L3 追问能报出自己系统里的 Server 数和工具总数
