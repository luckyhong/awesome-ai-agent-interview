---
id: FRM-001
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 90
asked_in_interviews: 0
---

# Q1. LangGraph 的核心概念是什么？和 LangChain 是什么关系？

`难度` ⭐⭐⭐ · `标签` #框架 #LangGraph · `更新` 2026-12-18 · `来源` 国外（LangChain）

## 30 秒速答

> LangGraph 把 Agent 的执行逻辑建模成一张**图**：Node（节点，通常是一个函数或一次 LLM 调用）、Edge（边，定义节点之间的执行顺序，可以是固定的也可以是条件分支）、State（贯穿整张图、被各节点读写的共享状态）。相比早期 LangChain 里更偏"链式"的抽象，LangGraph 天然支持循环（Agent Loop 本质就是图里的一个环）、条件分支、并行执行，更适合表达真实 Agent 那种"不确定下一步走向哪"的控制流。2025 年 10 月两者一起发了 1.0，关系也定型了：LangGraph 是底层的编排运行时，LangChain 1.0 的 `create_agent` 就跑在它上面——是同一套栈的两层，不是二选一。

## 详细解析

**为什么需要专门的图结构，而不是简单的顺序链**：早期写 LLM 应用常用的"链式"抽象（一步接一步地调用）适合线性流程，但 Agent 的核心特征之一就是**循环和条件分支**——"决定下一步做什么"这件事本身是运行时动态发生的，可能要跑好几轮 ReAct 循环，可能要根据中间结果走完全不同的分支。图结构天然能表达这种非线性、带循环的控制流：一个 Agent Loop 可以用"模型决策节点 → 条件边判断是否需要工具调用 → 工具执行节点 → 边回到模型决策节点"这样一个带环的图来精确描述。

**核心概念拆解**：

- **State**：一个显式定义的数据结构（通常是 TypedDict 或 Pydantic 模型），贯穿整个图的执行，每个节点执行完可以返回要更新的字段，框架负责按图的执行顺序合并更新（这也是 [06-multi-agent-systems/04](../06-multi-agent-systems/04-agent-communication.md) 里提到的"共享状态"通信模式的具体实现）
- **Node**：图中的一个执行单元，通常是一个 Python 函数，输入当前 State，返回要更新的字段。可以是一次 LLM 调用，可以是一次工具执行，也可以是任意自定义逻辑
- **Edge**：定义节点之间的执行顺序。**普通边**是固定的"执行完 A 一定接着执行 B"；**条件边**是根据当前 State 的内容动态决定下一步走向哪个节点（比如"如果模型输出包含工具调用请求，走向工具执行节点；否则走向结束节点"）——这是实现 ReAct 循环、路由分支的关键机制
- **Checkpointer**：LangGraph 提供的状态持久化机制，可以在图执行的任意节点保存当前 State，支持长时间运行的任务中断后恢复、以及"人在回路"（Human-in-the-loop）场景下暂停等待人工输入后再继续

**和 LangChain 的关系（1.0 之后变了）**：2025 年 10 月 LangChain 和 LangGraph 一起发了 1.0，分工重新划过。LangGraph 定位成底层的**编排运行时**——图、状态、检查点、人在回路这些；LangChain 1.0 收缩成一个 agent 框架，核心 API 是 `create_agent`，底下跑的就是 LangGraph，靠 middleware 做护栏、摘要、人工审批这类横切逻辑。旧的链和 retriever 挪去了 `langchain-classic` 包。`langgraph.prebuilt.create_react_agent` 也已弃用，换成 `langchain.agents.create_agent`。

所以现在面试里再答"LangChain 是组件层、LangGraph 是编排层"，只对了一半。准确说法是：**标准 agent 循环用 LangChain 的 `create_agent` 起步，要精细控制状态和控制流时下沉到 LangGraph 自己画图**。LangGraph 本身不依赖 LangChain，单独用完全可以。

## 图解

```mermaid
flowchart LR
    Start([开始]) --> Agent[Agent 决策节点]
    Agent -->|需要工具调用| Tool[工具执行节点]
    Tool --> Agent
    Agent -->|直接可回答| End([结束])
```

## 面试官可能追问

- 追问 1：LangGraph 的 Checkpointer 在什么场景下特别重要？（答题方向：长时间运行的任务（可能耗时几分钟到几小时）需要支持中断恢复而不是从头重跑；需要人工审批的高风险操作场景，图执行到某个节点暂停，等人工确认后再从该节点继续，Checkpointer 让"暂停-恢复"成为可能而不需要重新设计一套状态管理机制）
- 追问 2：条件边的判断逻辑放在哪里，是节点内部还是边上？（答题方向：LangGraph 里条件边对应一个独立的路由函数，输入当前 State，返回下一个应该执行的节点名称，逻辑上和普通节点是分开的，这样图的"决策发生在哪"是显式可见的，便于理解和调试整体控制流）

## 证据与来源

- [LangChain 官方博客：LangChain 与 LangGraph 双双 1.0](https://www.langchain.com/blog/langchain-langgraph-1dot0) — `create_agent`、`langchain-classic`、旧 prebuilt 弃用，本文 1.0 相关说法出自这里
- [LangChain 官方文档：运行时、框架与 harness 的区别](https://docs.langchain.com/oss/python/concepts/products) — LangGraph 定位为低层编排运行时、LangChain 1.0 建在其上的官方表述
- [LangChain 官方文档：Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) — 检查点、thread、人在回路与容错恢复的机制说明
- 证据等级：框架定位与版本事实为官方一手；"面试里怎么答才准确"是我自己的判断。
