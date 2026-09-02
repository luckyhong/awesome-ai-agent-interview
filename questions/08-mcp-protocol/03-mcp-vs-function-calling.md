# Q3. MCP 和传统的 Function Calling 有什么区别？是替代关系吗？

`难度` ⭐⭐⭐ · `标签` #MCP #FunctionCalling #架构对比 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 不是替代关系，是不同层面的概念。Function Calling 是**模型和应用代码之间**的一种能力——模型能生成结构化的"调用请求"，这是几乎所有主流大模型都具备的基础能力。MCP 是**应用和外部数据源/工具服务之间**的一套标准化协议，规定了工具/数据怎么被发现、描述、调用。可以理解为：Function Calling 是"模型有没有能力生成工具调用请求"这个问题的答案，MCP 是"这些工具从哪来、怎么标准化地接入到应用里"这个问题的答案——一个 MCP Server 暴露的 Tools，最终还是要通过模型的 Function Calling 能力被调用。

## 详细解析

**两者所处的层次不同**：

- **Function Calling**：模型能力层面的特性。给模型传入一份工具的 Schema 描述，模型能理解并在需要时生成符合该 Schema 的结构化调用请求。这个能力和工具具体是怎么接入应用的（是硬编码在代码里的一个函数，还是通过 MCP Server 动态获取的）完全无关——模型不关心工具描述是从哪来的，只要格式符合它认识的 Schema
- **MCP**：应用架构层面的协议。规定了"应用怎么以标准化的方式，从外部 Server 动态获取一批工具/数据的描述，以及怎么标准化地把调用请求发给对应的 Server 执行"。MCP Server 暴露出来的 Tools，最终依然是通过 Function Calling 机制被模型"看到"并调用——MCP 解决的是**这些 Tool 描述从哪里来、怎么被统一管理**的问题，而不是重新发明了一套模型调用工具的机制

**没有 MCP 之前的工具接入方式**：开发者需要在应用代码里硬编码每一个工具的实现和 Schema 定义——想接入 GitHub 的能力，就要自己写一套调用 GitHub API 的代码并手写 Schema；想再接入 Slack，又要重新写一遍。工具的实现和应用代码强耦合，换一个应用框架，这些工具集成代码基本要重写。

**有了 MCP 之后**：工具的实现被剥离到独立的 MCP Server 里（GitHub 团队可以官方维护一个 GitHub MCP Server，任何支持 MCP 的应用直接连接使用），应用代码不需要自己实现工具逻辑，只需要实现"如何作为 MCP Client 连接 Server、把 Server 提供的 Tools 描述转交给模型做 Function Calling"这一层通用逻辑。**本质上 MCP 是给 Function Calling 机制配了一套"即插即用"的工具供应链**，而不是取代了 Function Calling 本身。

## 面试官可能追问

- 追问 1：如果一个应用不用 MCP，直接手写工具 Schema 和 Function Calling 逻辑，有什么问题？（答题方向：不是不可行，很多小规模/简单场景直接手写完全足够；问题在于**可复用性和生态协作成本**——手写的工具集成只能在当前这一个应用里用，无法被其他团队/应用直接复用，也享受不到社区已经维护好的现成 MCP Server 生态（比如各类数据库、SaaS 服务的官方/社区 MCP Server），需要接入的数据源越多、越通用，MCP 带来的复用价值越明显）
- 追问 2：MCP Server 提供的工具描述质量不好，会不会影响模型的调用准确率？（答题方向：会——MCP 只是标准化了"工具描述怎么被发现和传递"的协议层，并不保证工具描述本身写得好不好，Schema 设计的质量原则（详见 [05-tool-use-function-calling/02](../05-tool-use-function-calling/02-tool-schema-design.md)）依然完全适用于 MCP Server 的实现者，MCP 不能替代好的工具设计功夫）

## 参考资料

- [Model Context Protocol 官方文档](https://modelcontextprotocol.io/) — MCP 与底层模型能力（Function Calling）分层关系的说明
