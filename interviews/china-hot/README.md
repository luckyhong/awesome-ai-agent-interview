# 国内高频面试题

先看统计从哪来。再决定刷哪几道。

这页整理国内公开面经里反复出现的问法，并指到本库已有的题。它能帮你看见最近在问什么、按什么顺序准备。它不保证看完就能过面试。一面的后端题、手撕、项目经历和临场表达，题库替代不了。

`asked_in_interviews` 只统计读者交回来的真实面经。这页的作者数来自外部统计，两套数字分开。

这页会碰到几个词，先用一句话说明：

- **Harness**：套在模型外面的工程，包括工具、权限、上下文和刹车。循环本身见 [AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)。
- **Skill**：一类任务的做法说明，用到才加载。
- **Function Calling**：模型提出「调哪个工具、传什么参数」的格式。
- **AI Coding**：用对话或编辑器里的助手来读代码、改代码。
- **bad case**：一次失败的真实样本。回流是把它收成以后还会再测的用例。
- **SSE**：服务端把生成结果一段段推给浏览器的一种 HTTP 用法。

## 来源、样本、截止日期

主依据是第三方统计 [agent-interview-guide 题单](https://github.com/smartcai87/agent-interview-guide/blob/main/00-question-bank.md)（作者 @cxjwin）。本库 2026-12-31 重新打开该页核对。登记见 [SOURCES.md](SOURCES.md)。

| 样本 | 区间 | 规模 | 用来干什么 |
|---|---|---|---|
| 第一段 | 牛客发帖 2026-08-18 至 10-18 | 171 位作者，332 场，近 80 家公司 | 下面总表的高 / 中 / 低 |
| 第二段 | 2026-10-19 至 12-20 | 444 场，225 位作者 | 只用于后来新增的几道题。不和第一段混排 |
| 信号榜 | 截至 2026-09-07 | 12 个信号，按独立来源数排 | 交叉印证，不定档 |

档位只反映第一段统计里的作者数：

- **高**：不少于 40 位作者
- **中**：20 到 39 位作者
- **低**：少于 20 位作者，或只出现在第二段、低频清单里
- **观察**：刚冒头，还不够升档

频率不等于必考。样本以牛客校招、实习面经为主，字节、阿里、百度发帖多。社招、小红书、脉脉覆盖少。来源自己写明：第一段样本里后来发现混有非面经帖，计数没有重算，单题最多可能多算 4 位作者。

该统计的正文是 CC BY-NC-SA 4.0。这里只引用数字，并注明出处。问法是改写，答案用本库自己的题。

## 先看这里

国内不少 Agent 面试是三段：

1. 一面常常先问后端。索引、缓存、锁、手撕都常见。手撕多数是算法题。
2. 中间轮次顺着项目问。从输入到结果走一遍，问失败怎么查、为什么这样持久化。
3. AI Coding、工具边界、评测和工程约束，问得比只背概念更多。

三成作者在第一段样本里记下了项目深挖（54 位作者）。50 位作者提到手撕或算法题。

## 按考频刷

总表按第一段作者数排列。点进题目看答案。国内问法写在各题标题下面。

| 频率 | 主题 | 国内常见问法（改写） | 本库题目 | 覆盖 |
|---|---|---|---|---|
| 高 | RAG 链路 | 检索这条链路怎么走？文档怎么切？为什么还要重排？ | [RAG-001](../../questions/07-rag/01-rag-pipeline-overview.md)、[RAG-002](../../questions/07-rag/02-chunking-strategies.md)、[RAG-004](../../questions/07-rag/04-reranking.md) | 已覆盖 |
| 高 | AI Coding 工具 | 平时用哪些 AI 编程工具？怎么用？ | [VER-008](../../questions/19-verification/08-ai-coding-tools-daily.md) | 本轮新开 |
| 高 | 多 Agent | 为什么要拆成多个 Agent？怎么分工、怎么通信？ | [MAS-002](../../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md)、[MAS-001](../../questions/06-multi-agent-systems/01-multi-agent-architecture-patterns.md)、[MAS-004](../../questions/06-multi-agent-systems/04-agent-communication.md) | 已覆盖 |
| 高 | Agent 评测 | 效果怎么评？评测集怎么建？ | [EVL-001](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md) | 已覆盖，并补了非 AI 校验 |
| 高 | 上下文太长 | 上下文装不下怎么办？压缩后留什么？ | [CTX-002](../../questions/10-context-engineering/02-context-window-management.md)、[LLM-003](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md) | 已覆盖 |
| 高 | 记忆 | 短期记忆和长期记忆怎么分开？ | [MEM-001](../../questions/04-agent-memory/01-memory-hierarchy.md)、[MEM-003](../../questions/04-agent-memory/03-memory-forgetting-compression.md) | 已覆盖 |
| 高 | Skill / MCP / Function Calling | 有了 MCP，为什么还要 Skill？ | [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md)、[MCP-003](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md) | 已覆盖，并补了和 Workflow、SubAgent 一起问的答法 |
| 高 | Skill 怎么加载 | Skill 怎么被发现、怎么按需加载？ | [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md) | 已覆盖 |
| 高 | Harness | 你怎么理解 Harness？它和循环、Runtime 怎么分工？ | [AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md) | 已覆盖，并补了这个词 |
| 高 | LangGraph / LangChain | 用不用这些框架？为什么自研？ | [FRM-001](../../questions/09-agent-frameworks/01-langgraph-core-concepts.md)、[FRM-004](../../questions/09-agent-frameworks/04-build-vs-use-framework.md) | 已覆盖 |
| 中 | 工具失败 | 工具超时、参数不合法，怎么处理？ | [TOL-004](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md) | 已覆盖 |
| 中 | Token 与缓存 | 成本怎么控？缓存为什么有时不中？ | [CTX-006](../../questions/10-context-engineering/06-prompt-caching.md)、[SYS-004](../../questions/14-system-design/04-cost-and-latency-optimization.md) | 已覆盖 |
| 中 | bad case | 用户说这次很蠢，你怎么定位、怎么回流？ | [EVL-003](../../questions/11-evaluation-observability/03-tracing-observability.md) | 已覆盖，并补了回流步骤 |
| 中 | ReAct | ReAct 和先规划再执行差在哪？ | [AGT-001](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md) | 已覆盖 |
| 中 | RAG 排查 | 召回不准，从哪一层查？ | [RAG-006](../../questions/07-rag/06-rag-troubleshooting.md) | 已覆盖 |
| 中 | 流式输出 | 流式输出断了怎么办？半截 JSON 执行不执行？ | [BKE-009](../../questions/17-backend-foundations/09-websocket-and-streaming.md) | 已覆盖，并补了半截 JSON |
| 中 | 意图识别 | 意图怎么分？分到预设之外怎么办？ | [AGT-008](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md) | 本轮新开 |
| 中 | MCP 传输 | MCP 底层走什么？本地和远程有什么差别？ | [MCP-001](../../questions/08-mcp-protocol/01-what-is-mcp.md)、[MCP-002](../../questions/08-mcp-protocol/02-mcp-architecture.md) | 已覆盖 |
| 中 | 幻觉 | 幻觉怎么减少？结论必须有依据时怎么拦？ | [LLM-006](../../questions/01-llm-fundamentals/06-hallucination.md) | 已覆盖 |
| 中 | 安全 | 注入、越权、沙箱，防线放在哪？ | [SEC-001](../../questions/15-safety-security/01-prompt-injection-taxonomy.md)、[SEC-002](../../questions/15-safety-security/02-excessive-agency-least-privilege.md) | 已覆盖 |
| 中 | 什么是 Agent | 你怎么理解 Agent？ | [AGT-007](../../questions/03-agent-fundamentals/07-what-is-an-agent.md) | 已覆盖 |
| 低 | 结构化输出 | JSON 不稳怎么办？ | [PRM-003](../../questions/02-prompt-engineering/03-structured-output.md) | 已覆盖 |
| 低 | Workflow | 这个场景为什么用 Workflow？ | [AGT-004](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md) | 已覆盖 |
| 低 | 工具太多 | 工具很多，怎么选对？ | [TOL-003](../../questions/05-tool-use-function-calling/03-too-many-tools.md) | 已覆盖 |
| 低 | AI 代码质量 | 怎么保证 AI 写出来的代码能用？ | [VER-005](../../questions/19-verification/05-live-coding-with-ai.md) | 已覆盖。现场轮次和日常用法分开 |
| 低 | 系统提示 | 系统提示怎么写？ | [PRM-004](../../questions/02-prompt-engineering/04-system-prompt-design.md) | 已覆盖 |
| 低 | Function Calling | 模型怎么决定调哪个工具？ | [TOL-001](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md) | 已覆盖 |
| 低 | 死循环 | 没到步数上限，却一直在重复，怎么办？ | [AGT-006](../../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md) | 已覆盖 |
| 低 | 从零设计 | 从零设计一个 Agent，先讲什么？ | [SYS-001](../../questions/14-system-design/01-design-customer-service-agent.md)、[SYS-002](../../questions/14-system-design/02-design-coding-agent.md)、[SYS-003](../../questions/14-system-design/03-design-enterprise-knowledge-qa.md) | 已覆盖 |
| 低 | 长程任务 | 任务跑到一半挂了，怎么续上？ | [TOL-005](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md) | 已覆盖，并补了断点续跑。依据是第二段样本 |
| 低 | Java / Go 框架 | Java、Go 做 Agent，框架怎么选？ | [FRM-007](../../questions/09-agent-frameworks/07-java-go-agent-frameworks.md) | 本轮新开。依据是第二段样本 |
| 低 | 人工确认 | 哪些步骤必须人点头？ | [SEC-002](../../questions/15-safety-security/02-excessive-agency-least-privilege.md) | 已覆盖。第一段低频清单是 10 位作者 |

第二段里还有一道「各家 Harness 底层差在哪」，28 位作者 / 41 场。它和第一段的 Harness 题不是同一批样本。先放在 [SYS-002](../../questions/14-system-design/02-design-coding-agent.md) 和 [AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)，不把它加成新的「高」。

各题作者数、场次写在题目的 `china_hot.basis` 里。

## 按面试流程准备

按一场面试往下走，不必按分类目录走。

1. **自我介绍和项目**。准备一条从输入到结果的链路。[VER-001](../../questions/19-verification/01-project-deep-dive.md)
2. **后端和手撕**。先看 [BKE-003](../../questions/17-backend-foundations/03-database-and-indexes.md)、[BKE-004](../../questions/17-backend-foundations/04-cache-and-redis.md)。算法手撕本库不收，见下一节。
3. **Agent 和 RAG 核心**。循环、工具、检索、记忆、MCP、Skill。对应上表里的高档题。
4. **工程追问**。评测、失败回流、成本、安全、流式输出、长任务。
5. **场景设计**。客服、代码 Agent、企业知识库。
6. **反问**。问团队现在怎么评测、工具权限怎么收、失败样本怎么回流。

## 按学习路线读

还有几周时，沿用首页学习路线，只把每段里的高频题提前。

1. 零基础：[AGT-007](../../questions/03-agent-fundamentals/07-what-is-an-agent.md)、[LLM-003](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md)、[LLM-006](../../questions/01-llm-fundamentals/06-hallucination.md)
2. 核心原理：[AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)、[AGT-001](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)、[TOL-001](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md)、[RAG-001](../../questions/07-rag/01-rag-pipeline-overview.md)、[MEM-001](../../questions/04-agent-memory/01-memory-hierarchy.md)、[MCP-001](../../questions/08-mcp-protocol/01-what-is-mcp.md)
3. 工程：[RAG-006](../../questions/07-rag/06-rag-troubleshooting.md)、[CTX-002](../../questions/10-context-engineering/02-context-window-management.md)、[CTX-006](../../questions/10-context-engineering/06-prompt-caching.md)、[BKE-009](../../questions/17-backend-foundations/09-websocket-and-streaming.md)、[AGT-008](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md)
4. 系统设计与高阶：[EVL-001](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)、[EVL-003](../../questions/11-evaluation-observability/03-tracing-observability.md)、[MAS-002](../../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md)、[FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md)、[TOL-005](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md)
5. 模拟面试：[VER-001](../../questions/19-verification/01-project-deep-dive.md)、[VER-008](../../questions/19-verification/08-ai-coding-tools-daily.md)、[VER-005](../../questions/19-verification/05-live-coding-with-ai.md)

Java 或 Go 背景，再加 [FRM-007](../../questions/09-agent-frameworks/07-java-go-agent-frameworks.md)。

## 本库还没覆盖的

| 主题 | 依据 | 怎么处理 |
|---|---|---|
| LeetCode 手撕 | 第一段 50 位作者提到手撕或算法题，题目以算法为主 | 不新开算法题库。本库手写题只覆盖 Agent 相关实现，见 [questions/16-coding-challenges/](../../questions/16-coding-challenges/) |
| Java 语言八股 | 有面经问到语言细节、集合、线程 | 不新开。后端地基只覆盖和 Agent 系统直接相关的部分 |
| GraphRAG | 第一段低频，6 位作者 | 不新开。先把普通 RAG 链路讲清 |
| A2A | 第一段低频，2 位作者 | 不新开。已有 [MAS-005](../../questions/06-multi-agent-systems/05-a2a-protocol.md) |
| SDD 规格驱动 | 第二段 13 位作者 / 15 场 | 观察。先看 [VER-008](../../questions/19-verification/08-ai-coding-tools-daily.md) 里「先写清验收再让 AI 写」 |
| Dify / Coze | JD 里常见。打开过的考频统计没有把它们列成高频题 | 不标高频。岗位写了再去看对应产品文档 |
| 知识库不停服切换 | 有面经提到，没有单独的作者数 | 已有增量更新题 [VDB-005](../../questions/12-vector-db-embedding/05-index-incremental-update.md)，题里补了切换时的问法 |

## 一道高频题在本库里长什么样

以 Skill 和 MCP 为例。频率来自第三方统计。答法以 [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md) 和 [MCP-003](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md) 为准。

**频率**：高。第一段样本里，47 位作者、59 场提到 Skill、MCP、Function Calling 的边界。同一来源写到，这项占当月场次的比例从 8 月下半月的 11%，到 9 月的 18%，再到 10 月上半月的 25%。来源自己说样本不大，只看方向。信号榜截至 2026-09-07 把它排在第 1，有 5 个独立来源。

**国内常见问法（改写）**

- 有了 MCP，为什么还要 Skill？
- Skill、MCP、Function Calling、Workflow、SubAgent 各管什么？
- 什么时候拆一个子 Agent，什么时候一份 Skill 就够？

**30 秒答法**

三者不在同一层。Function Calling 是模型提出「调哪个工具、传什么参数」。MCP 是把外部工具和数据接进来的约定。Skill 是一类任务的做法，用到才加载。接上工具，不等于知道这类活按什么步骤做。

**常见失分点**

- 把 Skill 说成一种工具协议。
- 只讲定义，讲不出自己项目里这几样怎么叠在一起。

**去哪里深入**

- [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md)、[MCP-003](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md)
- 图：[frm-006-skills.png](../../assets/diagrams/frm-006-skills.png)、[mcp-003-vs-function-calling.png](../../assets/diagrams/mcp-003-vs-function-calling.png)

## 怎么更新

平时每 4 周看一次。春招大约 2 月到 4 月、秋招大约 8 月到 10 月，可以改成每 2 周。

每次查：

1. 上次更新日期之后的牛客一手面经。
2. 已引用的第三方统计有没有换样本。
3. 读者交回来的面经。
4. 已登记链接还能不能打开。

新问法先放「观察」。至少两个独立来源，或者连续两次更新都看到，再升到「低」以上。每次更新从 main 开分支、开 PR，由维护者确认后合并。变化记在 [CHANGELOG.md](CHANGELOG.md)。

仓库里不另建定时任务。已有的工作日提醒可以顺带看一眼是否到了更新时间。

## 投稿

你面试里真被问到的题，比再引用一份外部统计更有用。交法见 [面经回流](../README.md)。对上已有题，只给 `asked_in_interviews` 加 1。对不上的问法，记进下一次更新的候选，不直接改外部统计的作者数。
