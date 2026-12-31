---
id: FRM-005
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
---

# Q5. LangChain 和 LlamaIndex 有什么区别？做 RAG 应该选哪个？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

## 30 秒速答

> 先更新两个 2026 年的事实。**LangChain** 在 2025 年 10 月发了 1.0，定位收窄成 agent 框架：核心是 `create_agent`（跑在 LangGraph 上），旧的链和 retriever 挪去了 `langchain-classic`，它已经不是当年那个什么都装的大杂烩了。**LlamaIndex** 的公司重心也移了：商业上主推 LlamaParse 文档解析，开源框架还在，但编排层变成了事件驱动的 Workflows，RAG 只是其中一种用法。所以这道题的答法要改：做文档密集型应用（解析、抽取、检索一条龙），LlamaIndex 还是顺手；做综合型 Agent 应用，LangChain/LangGraph 这套更完整。混用依然常见——LlamaIndex 管检索，LangGraph 管编排。

## 原理图解

**一句话**：两者的重心不同。LlamaIndex 擅长把文档接进来、建索引、检索，适合文档密集、检索策略是难点的应用；LangChain 1.0 之后是跑在 LangGraph 上的 agent 框架，适合 RAG 只是其中一环的综合型 Agent 应用。

**LangChain 的定位（1.0 后）**：2025 年 10 月 1.0 发布后，它收窄成一个 agent 框架。核心 API `create_agent` 跑在 LangGraph 运行时上，middleware 管护栏、摘要、人工审批；旧的链、retrievers 等挪到 `langchain-classic` 包继续维护。生态和集成数量还是它的长处，需要接某个数据源或工具，大概率有现成组件。但要注意：老教程里那种"LangChain 做 RAG"的写法，很多已经是 classic 包里的东西了，面试时提 RAG，最好说清你用的是哪一层。

**LlamaIndex 的定位**：从名字就能看出侧重——**索引（Index）**，核心关注"怎么把各种形态的数据高效地接入 LLM 并检索出来"。在 RAG 链路的各个环节上提供了更多现成的高级能力：

- 丰富的数据连接器（各类文档格式、数据库、SaaS 服务）
- 多种索引结构（不只是最基础的向量索引，还有摘要索引、树形索引、知识图谱索引等，适配不同的检索需求）
- 更细致的检索策略封装（父子块检索、递归检索、多路检索融合等）
- 针对 RAG 的评估工具链

如果需求就是"把一堆企业文档做成一个高质量的问答系统"，且需要讲究的检索策略，LlamaIndex 开箱即用程度更高，代码写得更少。

**LlamaIndex 这两年的变化**：公司商业重心转到了文档解析（LlamaParse，主打复杂版式、表格、扫描件的解析和结构化抽取），开源框架的编排层是事件驱动的 **Workflows**——步骤之间靠事件触发，能做分支、并行、人工介入，RAG 只是其中一种流程。

2026-12-31 查 PyPI，核心包 `llama-index-core` 最新是 0.14.26（2026-11-13 发布），Workflows 独立包 `llama-index-workflows` 最新是 2.26.1（2026-10-21 发布）。官方文档把 LlamaIndex 公司介绍为 LlamaParse 文档解析平台背后的公司，框架则是它最早的开源 RAG 与 Agent 工具包。

作者的读法是：选型时把开源框架的发版节奏也算进去，检索层最好包在自己定义的接口后面。

**怎么选的实用判断**：

1. **纯 RAG 场景、检索策略是核心难点** → LlamaIndex 通常更省事
2. **综合型应用**（RAG 只是其中一环，还需要工具调用、多步 Agent 决策、复杂的控制流） → LangChain `create_agent` 起步、复杂了下沉 LangGraph，整体更完整
3. **团队已有的技术栈和熟悉度** → 这个因素在实际项目里往往比框架的理论优劣更影响落地效率
4. **两者混用也很常见**：用 LlamaIndex 管检索层（发挥它在索引/检索上的优势），把检索封装成一个工具，交给 LangGraph 做上层的 Agent 编排

**别忽略"不用框架"这个选项**：如果 RAG 需求很简单（一个向量库 + 基础的相似度检索 + 拼进 Prompt），直接用向量数据库的官方 SDK + 几十行代码就能实现，引入一整套框架反而增加了学习成本和依赖负担。框架的价值在于处理复杂场景下的通用问题，简单场景不一定需要为此买单（这和 [04-build-vs-use-framework.md](04-build-vs-use-framework.md) 里讨论的判断逻辑是一致的）。

## 追问链

**L1（概念层）**：LlamaIndex 那么多索引结构，实际项目里最常用哪种？
→ 最基础的向量索引，绝大多数场景够用。树形、图谱那些是给层次化摘要、多跳关系推理这类特定需求的。没撞上向量索引解决不了的问题，就别上复杂结构，建索引和维护的成本都是白付的。

**L2（工程层）**：两个框架迭代都快，怎么降低大版本升级导致代码大改的风险？
→ 分层。业务逻辑——Prompt、检索策略的业务规则、工具实现——和框架 API 隔离开，框架只当胶水。LangChain 1.0 把旧链挪进 classic 包就是现成的例子：分层做得好的人改的是适配层，没分层的人全仓搜索替换。

**L3（验真层）**：你的 RAG 用的什么索引、什么切块策略？召回率测过吗，多少？
→ 说出用的索引类型、切块大小和重叠长度，以及为什么这样定。再说召回率：评测集多少条、怎么判断一条算召回、结果是多少、换过切块或检索方式后变成多少。说不出召回数字的，选型理由讲得再顺也是背的。

## 常见踩坑

下面是准备建议，不是面试统计。

- 简单的向量检索也引入整套框架，学习和依赖成本白付。合上文档，看看自己能不能说出框架替你解决了哪个具体问题。
- 没撞上向量索引解决不了的问题，就上树形或图谱索引。先指出向量索引在你的数据上哪里不够用。
- 选型讲得很顺，却报不出自己的召回率。现在报一下你的评测集有多少条、召回率是多少。

## 证据与来源

- [LangChain 官方博客：双 1.0 发布](https://www.langchain.com/blog/langchain-langgraph-1dot0) — `create_agent`、旧功能迁入 `langchain-classic`
- [LlamaIndex 官方文档：高层概念](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — Workflows 作为核心编排抽象的官方表述
- [LlamaIndex 官方文档：LlamaAgents 总览](https://developers.llamaindex.ai/python/llamaagents/overview/) — Parse、Extract 与 Agent Workflows 的产品组合
- [PyPI：llama-index-core](https://pypi.org/project/llama-index-core/) — 2026-12-31 查到最新版 0.14.26
- [PyPI：llama-index-workflows](https://pypi.org/project/llama-index-workflows/) — 2026-12-31 查到最新版 2.26.1
- 证据等级：框架定位与版本事实为官方一手；选型建议是作者的读法。

## 过关标准（掌握门禁）

- [ ] 闭卷讲清两者现在的重心：编排和检索
- [ ] 能说出什么情况下两个一起用，什么情况下都不用
- [ ] L3 追问能报出索引、切块和召回数字
