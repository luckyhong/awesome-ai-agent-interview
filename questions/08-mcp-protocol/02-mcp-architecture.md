# Q2. MCP 的架构组成是怎样的？Host、Client、Server 各自的角色是什么？

`难度` ⭐⭐⭐ · `标签` #MCP #架构 · `更新` 2026-09-02 · `来源` 国外（Anthropic）

## 30 秒速答

> 三个角色：**Host** 是用户直接使用的 AI 应用本身（比如一个 IDE、一个聊天客户端），负责管理整个交互和权限；**Client** 是 Host 内部维护的组件，每个 Client 和一个 Server 建立一对一的连接，负责协议层面的通信；**Server** 是实际提供能力的一方（对接具体的数据源/工具），通过标准化的方式对外暴露 Tools（可执行的动作）、Resources（可读取的数据）、Prompts（预置模板）。一个 Host 可以同时连接多个 Server（通过多个 Client 实例），从而聚合多个数据源/工具的能力。

## 详细解析

**Host**：终端用户实际使用的应用程序，比如 Claude Code、某个支持 MCP 的 IDE 插件、聊天客户端。Host 负责整体的用户交互、权限管理（决定允许连接哪些 Server、某个操作是否需要用户确认）、以及把多个 Server 提供的能力汇总后交给底层的 LLM 使用。

**Client**：存在于 Host 内部，每个 Client 实例负责和**一个** Server 维持一对一的连接（协议层面的会话管理、消息收发）。一个 Host 如果要同时使用多个 Server 的能力（比如同时连接一个 GitHub MCP Server 和一个本地文件系统 MCP Server），会维护多个 Client 实例，分别对应每个连接。

**Server**：实际提供具体能力的一方，独立于 Host 运行（可以是本地进程，也可以是远程服务）。Server 对外暴露三类核心能力：

- **Tools**：模型可以主动调用执行动作的函数（类似 Function Calling），比如"创建一个 GitHub Issue"
- **Resources**：可供读取的结构化上下文数据，比如"某个文件的内容""某张数据库表的记录"，性质上更接近"喂给模型的背景信息"而非"要执行的动作"
- **Prompts**：预定义的、参数化的 Prompt 模板，方便用户/应用复用某个 Server 提供的标准化交互模式

**连接建立和能力发现的流程**：Host 启动时（或用户主动配置）会指定要连接哪些 Server，为每个 Server 创建一个 Client 并建立连接；连接建立后，Client 会向 Server 查询它提供哪些 Tools/Resources/Prompts（能力发现），把这些信息汇总后提供给 Host 使用；当用户/模型需要使用某个具体能力时，Host 通过对应的 Client 向 Server 发起调用请求，Server 执行后把结果返回。

## 图解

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

## 面试官可能追问

- 追问 1：Resources 和 Tools 的界限有时候看起来模糊（比如"查询数据库"既可以是读取 Resource，也可以是调用 Tool），怎么区分？（答题方向：核心区分标准是"这个操作有没有副作用/是否是模型主动决策触发的动作"——Resources 更偏向"背景信息的被动提供"（类似给模型加载一份参考资料），Tools 更偏向"模型主动决定执行的一次调用"（哪怕只是查询，只要是模型基于任务判断主动发起的，通常建模为 Tool 更合适）；实践中确实存在一定的设计弹性，不同 Server 实现可能有不同取舍）
- 追问 2：一个 Server 出问题（比如响应慢、返回错误），会不会影响 Host 里其他 Server 的正常使用？（答题方向：架构上 Client-Server 是一对一独立连接，理论上一个 Server 的故障不应该直接导致其他 Server 连接中断，但 Host 层面需要做好隔离和超时控制（比如给每个 Server 调用设置独立的超时，不让一个慢 Server 拖慢整体交互），这属于 Host 实现质量的工程细节）

## 参考资料

- [MCP 官方文档 - Architecture](https://modelcontextprotocol.io/docs/learn/architecture) — Host/Client/Server 三层架构的权威说明
