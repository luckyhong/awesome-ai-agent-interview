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

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 低 · 国内常见问法：团队是 Java 或 Go，做 Agent 用 Spring AI、LangChain4j 还是 Eino？

## 30 秒速答

> 先看现有服务是什么语言，再看要不要框架。Java 服务已经在 Spring 里，优先看 Spring AI：它把模型、工具调用、向量库收成一套可替换的抽象，并接了 MCP。不是 Spring 的 Java 项目，可以看 LangChain4j，它明确说自己不是 Python LangChain 的移植。Go 服务看 Eino：组件、把组件连成图、以及带工具和中断恢复的 Agent。框架省的是对接和编排，不替你做评测、权限和失败回流。循环本身不复杂时，直接调模型 API 也可以，见 [FRM-004](04-build-vs-use-framework.md)。

## 原理图解

先看语言，再看框架。

![Java 和 Go 做 Agent 时先看什么](../../assets/diagrams/frm-007-java-go-frameworks.png)

源文件：[frm-007-java-go-frameworks.excalidraw](../../assets/diagrams/frm-007-java-go-frameworks.excalidraw)。

这题容易答成「哪个框架更火」。面试官更想听你按团队现状做选择。

- **Java，而且已经是 Spring Boot。** 先看 Spring AI。它给 Spring 应用接模型、向量库和工具，有 ChatClient、工具调用、MCP、RAG、结构化输出。文档写明需要 Java 17 或更新，以及 Spring Boot 4。
- **Java，但不想绑在 Spring 上。** 可以看 LangChain4j。它是 Java 库，一套 API 接多家模型和向量库，可以用在普通 Java，也可以接到 Spring Boot、Quarkus。文档写明它不是 LangChain Python 的移植。
- **Go。** 看 Eino。这是 Go 的大模型应用框架，有 ChatModel、Tool、Retriever 这类组件，能把组件连成图。ADK 里有工具调用、多 Agent，以及人工介入时的中断和恢复。

选型时再问四句：

1. 现有代码和发布方式能不能直接用这个框架。换语言的成本通常高于换框架。
2. 要不要工具调用、检索、人工确认。用不到的能力，不必为了「完整」引进来。
3. 出了问题能不能看到每一步。框架把调用藏得太深，排查会变慢。
4. 团队能不能接受它的版本节奏。框架题保质期短，回答时带上你核对的日期。

Python 生态里的 LangGraph、LangChain 怎么选，见 [FRM-001](01-langgraph-core-concepts.md) 和 [FRM-002](02-framework-comparison.md)。这题不重复那两道。

## 追问链

**L1（概念层）**：Spring AI 和 LangChain4j 是不是一回事？
→ 不是。一个面向 Spring 应用，一个是独立的 Java 库，也能接到 Spring。先讲你的项目是不是 Spring，再讲选哪个。

**L2（工程层）**：已经有一套 Java 后端，为什么不直接调模型 HTTP 接口？
→ 只做一次问答，直接调接口更清楚。开始出现工具调用、检索、多步状态、要换模型供应商时，框架的抽象才省事。引进框架之前，先确认这些事你真的有。

**L3（验真层）**：你为什么选现在这个？放弃另一个的具体原因是什么？上线后哪一块还是自己写的？
→ 讲清语言和现有栈，再说放弃另一个的具体原因，比如它和现有发布方式不合、某个能力缺失、或者调试时看不到中间步骤。最后说框架没覆盖、自己补上的那一块，比如评测、权限或失败重试，以及补了多少代码。没在这两种语言里做过，就直说，讲你会按哪几条比较。

## 常见踩坑

下面是准备建议，不是面试统计。

- 团队是 Java，回答却只谈 Python 框架。根据团队现有的语言，说说你会先看哪个框架。
- 把 LangChain4j 说成 LangChain 的 Java 移植。官方文档写明不是。试着说出它和 Python LangChain 的关系。
- 为了用上框架，把简单的一次调用也包进去，排查时看不到原始请求。框架出问题时，你知道去哪里看发给模型的原始请求和返回吗？

## 证据与来源

- [Spring AI 参考文档](https://docs.spring.io/spring-ai/reference/) — 官方一手：Spring 应用里的模型、工具、MCP、RAG 抽象；Java 17 与 Spring Boot 4 的要求。2026-12-31 打开核对
- [LangChain4j 介绍](https://docs.langchain4j.dev/intro/) — 官方一手：Java 库、不是 Python 移植、可接 Spring Boot 等。2026-12-31 打开核对
- [Eino 仓库 README](https://github.com/cloudwego/eino) — 官方一手：Go 框架、组件、图编排、ADK 的中断与恢复。用户手册页当天几乎只有一句介绍，所以能力以 README 为准
- 版本记录（2026-12-31 查 GitHub Releases）：Spring AI 最新 v2.1.1，LangChain4j 最新 1.26.0，Eino 最新 v0.9.24。回答时以你项目锁定的版本为准
- 频率依据见 [interviews/china-hot/SOURCES.md](../../interviews/china-hot/SOURCES.md)。后一段样本里 16 位作者、18 场提到，所以放在低这一档
- 证据等级说明：各框架定位为官方一手；「先看现有语言和栈」是选型顺序上的作者判断

## 过关标准（掌握门禁）

- [ ] 能按 Java+Spring、Java 非 Spring、Go 三种现状说出先看哪个
- [ ] 能讲清 LangChain4j 不是 Python LangChain 的移植
- [ ] L3 能说出一次真实的选择理由，或明确说自己还没在这两种语言里做过
