<!-- question-metadata
---
id: MCP-003
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：Skill、MCP、Function Calling 边界 47 位作者 / 59 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. MCP 和传统的 Function Calling 有什么区别？是替代关系吗？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：MCP 和 Function Calling 有什么区别？有了 MCP 为什么还要 Skill？

## 30 秒速答

> 不是替代关系，是不同层面的概念。Function Calling 是**模型和应用代码之间**的一种能力——模型能生成结构化的"调用请求"，这是几乎所有主流大模型都具备的基础能力。MCP 是**应用和外部数据源/工具服务之间**的一套标准化协议，规定了工具/数据怎么被发现、描述、调用。可以理解为：Function Calling 是"模型有没有能力生成工具调用请求"这个问题的答案，MCP 是"这些工具从哪来、怎么标准化地接入到应用里"这个问题的答案——一个 MCP Server 暴露的 Tools，最终还是要通过模型的 Function Calling 能力被调用。

## 原理图解

先分清两层：Function Calling 是模型和代码之间的事，MCP 是应用和外部工具之间的约定。接上 MCP 之后，模型仍然只是提出调用。

![MCP 和 Function Calling 不是替代关系](../../assets/diagrams/mcp-003-vs-function-calling.png)

源文件：[mcp-003-vs-function-calling.excalidraw](../../assets/diagrams/mcp-003-vs-function-calling.excalidraw)。


**两者所处的层次不同**：

- **Function Calling**：模型能力层面的特性。给模型传入一份工具的 Schema 描述，模型能理解并在需要时生成符合该 Schema 的结构化调用请求。这个能力和工具具体是怎么接入应用的（是硬编码在代码里的一个函数，还是通过 MCP Server 动态获取的）完全无关——模型不关心工具描述是从哪来的，只要格式符合它认识的 Schema
- **MCP**：应用架构层面的协议。规定了"应用怎么以标准化的方式，从外部 Server 动态获取一批工具/数据的描述，以及怎么标准化地把调用请求发给对应的 Server 执行"。MCP Server 暴露出来的 Tools，最终依然是通过 Function Calling 机制被模型"看到"并调用——MCP 解决的是**这些 Tool 描述从哪里来、怎么被统一管理**的问题，而不是重新发明了一套模型调用工具的机制

**没有 MCP 之前的工具接入方式**：开发者需要在应用代码里硬编码每一个工具的实现和 Schema 定义——想接入 GitHub 的能力，就要自己写一套调用 GitHub API 的代码并手写 Schema；想再接入 Slack，又要重新写一遍。工具的实现和应用代码强耦合，换一个应用框架，这些工具集成代码基本要重写。

**有了 MCP 之后**：工具的实现被剥离到独立的 MCP Server 里（GitHub 团队可以官方维护一个 GitHub MCP Server，任何支持 MCP 的应用直接连接使用），应用代码不需要自己实现工具逻辑，只需要实现"如何作为 MCP Client 连接 Server、把 Server 提供的 Tools 描述转交给模型做 Function Calling"这一层通用逻辑。**说白了，MCP 是给 Function Calling 配了一套"即插即用"的工具供应链**，而不是取代了 Function Calling 本身。

## 追问链

**L1（概念层）**：有了 MCP，为什么还要 Skill？Workflow、SubAgent 又放在哪？
→ MCP 解决接入。Skill 解决这类活怎么做。Workflow 解决步骤能不能事先写死。SubAgent 解决要不要另开一个执行者。四件事可以叠在一个项目里，不要答成互相替代。Skill 的加载方式见 [FRM-006](../09-agent-frameworks/06-agent-skills.md)。

**L1（概念层）**：不用 MCP，直接手写工具 Schema 和 Function Calling，有什么问题？
→ 小规模没问题，我自己做单应用时也手写。问题出在复用：手写的集成绑死在这一个应用里，换个框架重写一遍，也吃不到现成的 Server 生态。接入的数据源越通用、越多，MCP 的账越划算；只有一个内部工具时，手写反而简单。

**L2（工程层）**：MCP Server 的工具描述写得烂，会影响调用准确率吗？
→ 会，而且 MCP 一点忙都帮不上。协议只保证描述被原样送到模型面前，描述本身含糊、参数说明缺失，模型照样选错、填错。工具设计那套功夫（见 [05-tool-use-function-calling/02](../05-tool-use-function-calling/02-tool-schema-design.md)）对 Server 实现者一条不少。还有个新坑：工具太多时描述本身吃上下文，现在的做法是按需渐进发现，而不是一股脑全塞给模型。

**L3（验真层）**：你系统里的工具是手写的还是走 MCP 的？为什么这么选？工具调用成功率多少？
→ 能讲清取舍理由（几个工具、要不要跨应用复用、谁维护）和一个成功率数字，说明真做过选型。张口就说「MCP 是未来所以全用 MCP」的，面试官会追问工具数量和延迟，答不上来就被动了。

## 常见踩坑

- 把 MCP 说成替代了 Function Calling。模型看到的仍然是工具 schema，MCP 管的是这些描述从哪来。
- 只有一个内部工具，也硬上 MCP，接入成本比手写还高。
- Server 的工具描述写得很含糊，却指望协议本身提高调用准确率。

## 证据与来源

- [Model Context Protocol 官方文档](https://modelcontextprotocol.io/) — MCP 与模型底层能力（Function Calling）的分层关系
- [MCP 官方博客 — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 现行规范版本；渐进式工具发现是官方路线图里在推进的方向
- 证据等级说明：分层关系为官方一手；「手写还是 MCP」的取舍判断是我自己的经验，属作者推断

## 过关标准（掌握门禁）

- [ ] 一句话说清两者不在同一层
- [ ] 能举一个手写更合适的场景和一个 MCP 更合适的场景
- [ ] L3 追问能报出自己系统的工具数与调用成功率
