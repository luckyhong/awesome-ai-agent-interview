# 国内高频面试题

下周要面国内的 Agent 岗，可以先从这页开始。这里把公开面经里反复出现的问法，指到本库已经写好的题。

时间紧，先刷这几道：[RAG 链路](../../questions/07-rag/01-rag-pipeline-overview.md)、[平时怎么用 AI 编程工具](../../questions/19-verification/08-ai-coding-tools-daily.md)、[Skill 和 MCP 的边界](../../questions/09-agent-frameworks/06-agent-skills.md)、[Harness 和循环怎么分工](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)、[Agent 效果怎么评](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)。

怎么读这页：

- 只想按出现次数刷：看 [按考频刷](#按考频刷)
- 按一场面试准备：看 [按面试流程准备](#按面试流程准备)
- 还有几周：看 [按学习路线读](#按学习路线读)
- 想核对数字从哪来：看 [这些数字从哪来](#这些数字从哪来)，细账在 [SOURCES.md](SOURCES.md)

## 这些数字从哪来

作者数来自一份牛客面经统计，作者是 @cxjwin。本库 2026-12-31 重新打开核对过。

用来排高、中、低的，是 2026-08-18 至 10-18 这一段：171 位作者，332 场。后面两个月另有一段样本，只用来看后来新冒出来的题，不和前一段混在一起排。

- **高**：不少于 40 位作者提到
- **中**：20 到 39 位
- **低**：少于 20 位，或只出现在后一段样本里

频率不等于必考。样本以牛客上的校招、实习面经为主。来源、局限和版权说明见 [SOURCES.md](SOURCES.md)。

## 先看面试怎么走

国内不少 Agent 面试大致是三段：

1. 一面常常先问后端。索引、缓存、锁都常见，后面往往还有手撕。手撕多数是算法题。
2. 中间轮次顺着项目问。从输入到结果走一遍，再问失败怎么查。
3. 再往后，AI Coding、工具边界、评测这些工程问题会更多。AI Coding 指用对话或编辑器里的助手来读代码、改代码。

第一段样本里，54 位作者记下了项目深挖，50 位作者提到手撕或算法题。

## 按考频刷

每条先写主题和作者数，下一行是国内常见问法，再下面是本库的题。点进去看答案。

### 高

**RAG 链路** · 67 位作者  
检索这条链路怎么走？文档怎么切？为什么还要重排？  
[RAG 完整链路](../../questions/07-rag/01-rag-pipeline-overview.md) · [文档怎么切](../../questions/07-rag/02-chunking-strategies.md) · [为什么还要重排](../../questions/07-rag/04-reranking.md)

**平时怎么用 AI 编程工具** · 65 位作者  
平时用哪些 AI 编程工具？怎么用？  
[VER-008 平时用哪些 AI Coding 工具](../../questions/19-verification/08-ai-coding-tools-daily.md)

**项目深挖** · 54 位作者记下了这类追问  
把项目从输入到结果走一遍。上线了吗？  
[VER-001 项目深挖](../../questions/19-verification/01-project-deep-dive.md)

**多 Agent** · 50 位作者  
为什么要拆成多个 Agent？怎么分工、怎么通信？  
[什么时候该拆](../../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md) · [常见架构](../../questions/06-multi-agent-systems/01-multi-agent-architecture-patterns.md) · [怎么通信](../../questions/06-multi-agent-systems/04-agent-communication.md)

**Agent 评测** · 49 位作者  
效果怎么评？评测集怎么建？  
[EVL-001 怎么评估一个 Agent](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)

**上下文太长** · 49 位作者  
上下文装不下怎么办？压缩后留什么？  
[上下文窗口怎么管](../../questions/10-context-engineering/02-context-window-management.md) · [窗口为什么不能无限大](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md)

**记忆** · 48 位作者  
短期记忆和长期记忆怎么分开？  
[记忆怎么分层](../../questions/04-agent-memory/01-memory-hierarchy.md) · [遗忘和压缩](../../questions/04-agent-memory/03-memory-forgetting-compression.md)

**Skill、MCP、Function Calling** · 47 位作者  
有了 MCP，为什么还要 Skill？  
MCP 是把外部工具和数据接进来的约定。Skill 是一类任务的做法，用到才加载。Function Calling 是模型提出「调哪个工具、传什么参数」的格式。  
[Agent Skills](../../questions/09-agent-frameworks/06-agent-skills.md) · [MCP 和 Function Calling](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md)

**Skill 怎么加载** · 45 位作者  
Skill 怎么被发现、怎么按需加载？  
[FRM-006 Agent Skills](../../questions/09-agent-frameworks/06-agent-skills.md)

**Harness** · 43 位作者  
你怎么理解 Harness？它和循环、Runtime 怎么分工？  
Harness 是套在模型外面的工程：工具、权限、上下文和刹车。Runtime 管任务活多久、挂了怎么续上。  
[AGT-002 Agent Loop](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)

**LangGraph 和 LangChain** · 40 位作者  
用不用这些框架？为什么自研？  
[LangGraph 是什么](../../questions/09-agent-frameworks/01-langgraph-core-concepts.md) · [什么时候自己写循环](../../questions/09-agent-frameworks/04-build-vs-use-framework.md)

### 中

**工具失败** · 32 位作者  
工具超时、参数不合法，怎么处理？  
[TOL-004 失败、重试和降级](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md)

**Token 和缓存** · 30 位作者  
成本怎么控？缓存为什么有时不中？  
[Prompt Caching](../../questions/10-context-engineering/06-prompt-caching.md) · [成本和延迟](../../questions/14-system-design/04-cost-and-latency-optimization.md)

**bad case** · 29 位作者  
用户说这次很蠢，你怎么定位、怎么回流？  
bad case 是一次失败的真实样本。回流是把它收成以后还会再测的用例。  
[EVL-003 可观测性和 Trace](../../questions/11-evaluation-observability/03-tracing-observability.md)

**ReAct** · 29 位作者  
ReAct 和先规划再执行差在哪？  
[AGT-001 ReAct 和 Plan-and-Execute](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)

**RAG 排查** · 29 位作者  
召回不准，从哪一层查？  
[RAG-006 效果差怎么排查](../../questions/07-rag/06-rag-troubleshooting.md)

**流式输出** · 26 位作者  
流式输出断了怎么办？半截 JSON 执行不执行？  
常见做法是用 SSE：服务端把生成结果一段段推给浏览器。  
[BKE-009 SSE 还是 WebSocket](../../questions/17-backend-foundations/09-websocket-and-streaming.md)

**意图识别** · 26 位作者  
意图怎么分？分到预设之外怎么办？  
[AGT-008 意图识别和路由](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md)

**MCP 传输** · 25 位作者  
MCP 底层走什么？本地和远程有什么差别？  
[MCP 是什么](../../questions/08-mcp-protocol/01-what-is-mcp.md) · [Host、Client、Server](../../questions/08-mcp-protocol/02-mcp-architecture.md)

**幻觉** · 24 位作者  
幻觉怎么减少？结论必须有依据时怎么拦？  
[LLM-006 幻觉](../../questions/01-llm-fundamentals/06-hallucination.md)

**安全** · 23 位作者  
注入、越权、沙箱，防线放在哪？  
[提示词注入](../../questions/15-safety-security/01-prompt-injection-taxonomy.md) · [越权和最小权限](../../questions/15-safety-security/02-excessive-agency-least-privilege.md)

**什么是 Agent** · 20 位作者  
你怎么理解 Agent？  
[AGT-007 到底什么是 AI Agent](../../questions/03-agent-fundamentals/07-what-is-an-agent.md)

### 低

**结构化输出** · 18 位作者  
JSON 不稳怎么办？  
[PRM-003 结构化输出](../../questions/02-prompt-engineering/03-structured-output.md)

**Workflow** · 17 位作者  
这个场景为什么用 Workflow？  
[AGT-004 Agent 和 Workflow 的边界](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md)

**工具太多** · 16 位作者  
工具很多，怎么选对？  
[TOL-003 工具太多怎么办](../../questions/05-tool-use-function-calling/03-too-many-tools.md)

**AI 写出来的代码怎么验收** · 16 位作者  
怎么保证 AI 写出来的代码能用？  
[VER-005 现场用 AI 写代码时怎么查错](../../questions/19-verification/05-live-coding-with-ai.md)

**系统提示** · 14 位作者  
系统提示怎么写？  
[PRM-004 System Prompt](../../questions/02-prompt-engineering/04-system-prompt-design.md)

**Function Calling** · 14 位作者  
模型怎么决定调哪个工具？  
[TOL-001 Function Calling 的原理](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md)

**死循环** · 11 位作者  
没到步数上限，却一直在重复，怎么办？  
[AGT-006 死循环和幻觉工具](../../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)

**从零设计** · 11 位作者  
从零设计一个 Agent，先讲什么？  
[客服 Agent](../../questions/14-system-design/01-design-customer-service-agent.md) · [代码 Agent](../../questions/14-system-design/02-design-coding-agent.md) · [企业知识库](../../questions/14-system-design/03-design-enterprise-knowledge-qa.md)

**长程任务** · 后一段样本 19 位作者  
任务跑到一半挂了，怎么续上？  
[TOL-005 长任务怎么处理](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md)

**Java 和 Go 的框架** · 后一段样本 16 位作者  
Java、Go 做 Agent，框架怎么选？  
[FRM-007 Java 和 Go 做 Agent](../../questions/09-agent-frameworks/07-java-go-agent-frameworks.md)

**人工确认** · 10 位作者  
哪些步骤必须人点头？  
[SEC-002 越权怎么控制](../../questions/15-safety-security/02-excessive-agency-least-privilege.md)

后一段样本里还有一道「各家 Harness 底层差在哪」，28 位作者。它和前面那道 Harness 不是同一批样本，所以不另标成高。可以先看 [AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md) 和 [SYS-002](../../questions/14-system-design/02-design-coding-agent.md)。

## 按面试流程准备

按一场面试往下走。

1. **自我介绍和项目。** 准备一条从输入到结果的链路。
   - [VER-001 项目深挖](../../questions/19-verification/01-project-deep-dive.md)
2. **后端和手撕。** 算法手撕本库不收，见下一节。
   - [BKE-003 数据库与索引](../../questions/17-backend-foundations/03-database-and-indexes.md)
   - [BKE-004 缓存与 Redis](../../questions/17-backend-foundations/04-cache-and-redis.md)
3. **Agent 和 RAG。**
   - [AGT-002 Agent Loop](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)
   - [RAG-001 RAG 链路](../../questions/07-rag/01-rag-pipeline-overview.md)
   - [MEM-001 记忆分层](../../questions/04-agent-memory/01-memory-hierarchy.md)
   - [FRM-006 Agent Skills](../../questions/09-agent-frameworks/06-agent-skills.md)
   - [MCP-001 MCP 是什么](../../questions/08-mcp-protocol/01-what-is-mcp.md)
4. **工程追问。**
   - [EVL-001 怎么评估](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)
   - [EVL-003 失败怎么查](../../questions/11-evaluation-observability/03-tracing-observability.md)
   - [CTX-006 缓存什么时候省钱](../../questions/10-context-engineering/06-prompt-caching.md)
   - [BKE-009 流式输出](../../questions/17-backend-foundations/09-websocket-and-streaming.md)
   - [TOL-005 长任务](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md)
5. **场景设计。**
   - [SYS-001 客服 Agent](../../questions/14-system-design/01-design-customer-service-agent.md)
   - [SYS-002 代码 Agent](../../questions/14-system-design/02-design-coding-agent.md)
   - [SYS-003 企业知识库](../../questions/14-system-design/03-design-enterprise-knowledge-qa.md)
6. **反问。** 可以问团队现在怎么评测、工具权限怎么收、失败样本怎么回流。

## 按学习路线读

还有几周时，沿用首页学习路线，只把每段里问得多的题提前。

1. 零基础
   - [AGT-007 什么是 AI Agent](../../questions/03-agent-fundamentals/07-what-is-an-agent.md)
   - [LLM-003 上下文窗口](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md)
   - [LLM-006 幻觉](../../questions/01-llm-fundamentals/06-hallucination.md)
2. 核心原理
   - [AGT-002 Agent Loop](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)
   - [AGT-001 ReAct](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)
   - [TOL-001 Function Calling](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md)
   - [RAG-001 RAG 链路](../../questions/07-rag/01-rag-pipeline-overview.md)
   - [MEM-001 记忆分层](../../questions/04-agent-memory/01-memory-hierarchy.md)
   - [MCP-001 MCP 是什么](../../questions/08-mcp-protocol/01-what-is-mcp.md)
3. 工程
   - [RAG-006 RAG 排查](../../questions/07-rag/06-rag-troubleshooting.md)
   - [CTX-002 上下文怎么管](../../questions/10-context-engineering/02-context-window-management.md)
   - [CTX-006 Prompt Caching](../../questions/10-context-engineering/06-prompt-caching.md)
   - [BKE-009 流式输出](../../questions/17-backend-foundations/09-websocket-and-streaming.md)
   - [AGT-008 意图识别](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md)
4. 系统设计
   - [EVL-001 怎么评估](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)
   - [EVL-003 可观测性](../../questions/11-evaluation-observability/03-tracing-observability.md)
   - [MAS-002 什么时候用多 Agent](../../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md)
   - [FRM-006 Agent Skills](../../questions/09-agent-frameworks/06-agent-skills.md)
   - [TOL-005 长任务](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md)
5. 模拟面试
   - [VER-001 项目深挖](../../questions/19-verification/01-project-deep-dive.md)
   - [VER-008 平时怎么用 AI 编程工具](../../questions/19-verification/08-ai-coding-tools-daily.md)
   - [VER-005 现场用 AI 写代码](../../questions/19-verification/05-live-coding-with-ai.md)

Java 或 Go 背景，再加 [FRM-007 Java 和 Go 做 Agent](../../questions/09-agent-frameworks/07-java-go-agent-frameworks.md)。

## 本库还没覆盖的

- **LeetCode 手撕。** 第一段样本里 50 位作者提到手撕或算法题。本库不新开算法题库。Agent 相关的手写题在 [手写代码题](../../questions/16-coding-challenges/)。
- **Java 语言本身的八股。** 有面经问到集合、线程。本库不新开。后端地基只覆盖和 Agent 系统直接相关的部分。
- **GraphRAG。** 第一段低频，6 位作者。先把普通 RAG 链路讲清。
- **A2A。** 第一段低频，2 位作者。已有题目见 [MAS-005](../../questions/06-multi-agent-systems/05-a2a-protocol.md)。
- **规格驱动开发。** 后一段样本 13 位作者。先观察。可以先看 [VER-008](../../questions/19-verification/08-ai-coding-tools-daily.md) 里「先写清验收再让 AI 写」。
- **Dify、Coze。** 招聘要求里常见。打开过的考频统计没有把它们列成高频题，所以不标高频。
- **知识库更新时不停服。** 有面经提到，没有单独的作者数。见 [VDB-005 索引增量更新](../../questions/12-vector-db-embedding/05-index-incremental-update.md)。

## 一道题在本库里怎么答

以 Skill 和 MCP 为例。第一段样本里，47 位作者、59 场提到这层边界。

常见问法是：有了 MCP，为什么还要 Skill？Skill、MCP、Function Calling、Workflow、SubAgent 各管什么？

可以这样起头：三者不在同一层。Function Calling 是模型提出调用。MCP 负责把外部工具接进来。Skill 是一类任务的做法，用到才加载。接上工具，不等于知道这类活按什么步骤做。

容易丢分的地方：把 Skill 说成一种工具协议；只讲定义，讲不出自己项目里这几样怎么叠在一起。

接着看 [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md) 和 [MCP-003](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md)。

## 怎么更新

平时每 4 周看一次。春招、秋招可以改成每 2 周。新问法先观察，至少两个独立来源之后再升档。变化记在 [CHANGELOG.md](CHANGELOG.md)。

## 投稿

你面试里真被问到的题，比再引用一份外部统计更有用。交法见 [面经回流](../README.md)。

## 这页不保证什么

这页能帮你看见最近在问什么、按什么顺序准备。它不保证看完就能过面试。一面的后端题、手撕、项目经历和临场表达，题库替代不了。

这页的作者数来自外部统计。题目里的读者回流计数是另一套数字，两边不混在一起。
