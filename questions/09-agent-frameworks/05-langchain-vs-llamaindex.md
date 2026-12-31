<!-- question-metadata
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
-->

# Q5. LangChain 和 LlamaIndex 有什么区别？做 RAG 应该选哪个？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/05-langchain-vs-llamaindex.md)

## 30 秒速答

> 两者功能有重叠。LangChain 提供模型、工具、检索等应用抽象并结合 LangGraph 编排；LlamaIndex 提供数据处理、索引、检索及工作流等组件。选型先根据文档类型、检索质量和编排需求，而不按框架标签。

## 原理图解

同一份课程 PDF 可能包含表格、资格条件和版本。RAG 的真正瓶颈可能是解析、切块、检索召回或证据不足，而不是编排框架。

| 需求 | 可验证的选型切入点 |
|---|---|
| 文档解析和索引 | 用真实格式样本验证表格、标题和元数据，比较两个候选 |
| 检索 | 固定相关性标注，比较 Recall@k、排序、租户过滤 |
| 生成 | 同一模型、提示、证据，验证引用和拒答 |
| 复杂多步 | 比较可控路由、恢复、权限和成本 |

LangChain 与 LlamaIndex 均可用于 RAG 和 Agent，不应说某一方只能检索或只能编排。LlamaIndex 的 Workflows 支持事件驱动编排；LangChain 的高层 Agent 与 LangGraph 的低层图可配合。保留统一的 `retrieve(query, filters)` 契约，可以混合使用或迁移。复杂度有代价，先用最小可行链路。

## 追问链

**L1 (概念层)**：RAG 一定要 LangChain 吗？
→ 不。数据处理、检索、生成都可以用普通代码和模型 API。

**L2 (工程层)**：一个框架解析更好但编排弱怎么办？
→ 单独适配解析/检索组件，而不是全盘换栈；共享数据 Schema、版本和评估。

**L3 (验真层)**：如何做公平比较？
→ 固定语料、查询、模型、权限和计算预算，分别报告解析、检索及回答指标，不只挑最好的一题。

## 常见踩坑

- 把 RAG 好坏归于品牌。
- 混合框架却传递不兼容文档字段。
- 不固定数据版本和评测集。

## 证据与来源

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — 图运行时与显式控制流。
- [LlamaIndex — Concepts](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — 数据与工作流抽象。
- [LlamaIndex — Product overview](https://developers.llamaindex.ai/python/llamaagents/overview/) — 解析、抽取与工作流的组合。

## 过关标准（掌握门禁）

- [ ] 画解析、索引、检索、生成分层。
- [ ] 给定表格 PDF 与普通文本各设计两条检索验证。
- [ ] 解释为何换框架前要先定位瓶颈。
