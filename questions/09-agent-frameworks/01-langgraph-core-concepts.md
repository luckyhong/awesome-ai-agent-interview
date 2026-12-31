<!-- question-metadata
---
id: FRM-001
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
lab: labs/frm-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：40 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. LangGraph 的核心概念是什么？和 LangChain 是什么关系？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：LangGraph 和 LangChain 有什么区别？项目为什么用或不用？

## 30 秒速答

> LangGraph 把 Agent 的执行逻辑建模成一张**图**：Node（节点，通常是一个函数或一次 LLM 调用）、Edge（边，定义节点之间的执行顺序，可以是固定的也可以是条件分支）、State（贯穿整张图、被各节点读写的共享状态）。相比早期 LangChain 里更偏"链式"的抽象，LangGraph 天然支持循环（Agent Loop 本质就是图里的一个环）、条件分支、并行执行，更适合表达真实 Agent 那种"不确定下一步走向哪"的控制流。2025 年 10 月两者一起发了 1.0，关系也定型了：LangGraph 是底层的编排运行时，LangChain 1.0 的 `create_agent` 就跑在它上面——是同一套栈的两层，不是二选一。

## 原理图解

**为什么用图，而不是顺序链**：早期 LLM 应用常用的"链式"抽象一步接一步，适合线性流程。但 Agent 的核心特征之一是**循环和条件分支**："下一步做什么"在运行时才决定，可能要跑好几轮 ReAct 循环（模型先推理、再调工具、看结果、再决定下一步），也可能根据中间结果走不同分支。

一个 Agent Loop 就是带环的图：模型决策节点 → 条件边判断是否需要调用工具 → 工具执行节点 → 边回到模型决策节点。

**核心概念**：

- **State**：显式定义的数据结构（通常是 TypedDict 或 Pydantic 模型），贯穿整个图。每个节点执行完返回要更新的字段，框架按执行顺序合并。这也是 [06-multi-agent-systems/04](../06-multi-agent-systems/04-agent-communication.md) 里"共享状态"通信模式的具体实现。
- **Node**：执行单元，通常是一个 Python 函数，输入当前 State，返回要更新的字段。可以是一次 LLM 调用、一次工具执行，或任意自定义逻辑。
- **Edge**：定义执行顺序。**普通边**是固定的，执行完 A 一定接着 B；**条件边**根据当前 State 决定下一步去哪个节点，比如"输出包含工具调用请求，就去工具执行节点，否则结束"。ReAct 循环和路由分支都靠条件边。
- **Checkpointer**：状态持久化，可在任意节点保存当前 State。长任务中断后能恢复；"人在回路"（Human-in-the-loop）时可以暂停，等人工输入后继续。

**和 LangChain 的关系（1.0 之后变了）**：2025 年 10 月，两者一起发布 1.0，重新分工。

LangGraph 是底层的**编排运行时**，负责图、状态、检查点、人在回路。LangChain 1.0 收缩成 agent 框架，核心 API `create_agent` 底下跑的就是 LangGraph，靠 middleware（中间件，在模型调用前后统一插入的逻辑）做护栏、摘要、人工审批这类横切逻辑。旧的链和 retriever 挪到 `langchain-classic`，`langgraph.prebuilt.create_react_agent` 已弃用，换成 `langchain.agents.create_agent`。

所以再说"LangChain 是组件层、LangGraph 是编排层"，只对了一半。准确说法：**标准 agent 循环用 LangChain 的 `create_agent` 起步，要精细控制状态和控制流时，下沉到 LangGraph 自己画图**。LangGraph 不依赖 LangChain，可单独使用。

**当前版本**：2026-12-31 查 PyPI，`langgraph` 最新 1.3.6（2026-12-22 发布），`langchain` 最新 1.7.1（2026-12-21 发布）。1.x 的小版本也会调整接口，应锁定具体版本，升级前看变更记录。

## 图解

```mermaid
flowchart TD
    Start([开始]) --> Agent[Agent 决策节点]
    Agent -->|需要工具调用| Tool[工具执行节点]
    Tool --> Agent
    Agent -->|直接可回答| End([结束])
```

## 可运行 Lab

`labs/frm-001/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。

这不是 LangGraph。它只演示三件事：状态里记下走过的节点，条件决定下一步去工具还是结束，工具做完回到决策节点。

## 追问链

**L1（概念层）**：条件边的判断逻辑放在节点里，还是放在边上？
→ 条件边对应一个单独的路由函数。它读当前 State，返回下一个节点名。决策发生在哪，图上看得见，排查时不用钻进节点内部猜。

**L2（工程层）**：Checkpointer 在什么时候特别要紧？
→ 两种情况。任务要跑很久，中断后要从断点继续，而不是从头再跑。还有高风险操作要人批准：图停在那个节点，人确认后再走。没有检查点，暂停和恢复就得自己另做一套状态。

**L3（验真层）**：你用的是 `create_agent`，还是自己画的图？为什么？中断恢复测过吗？
→ 先说选哪一层：标准的「模型决定、调工具、再回到模型」循环，用 `create_agent` 就够；需要自定义分支、多个子图，或者在某一步暂停等人审批，才自己画图。再说一次真实的暂停或恢复：检查点存在哪里（内存、SQLite 还是 Postgres），`thread_id` 怎么对应一次会话，恢复时从哪个节点接着跑，有没有测过进程重启后的恢复。能带上数字更好，比如一次任务平均经过几个节点、出过什么问题。只背 Node、Edge、State 三个词，追问就停住了。

## 常见踩坑

下面是准备建议，不是面试统计。

- 还按旧说法答「LangChain 是组件层、LangGraph 是编排层」，不提 1.0 之后 `create_agent` 跑在 LangGraph 上。试着说出 `create_agent` 底下跑的是什么，以及什么时候该自己画图。
- 把 `create_react_agent` 当成现行入口。它已经弃用，替代是 `langchain.agents.create_agent`。打开自己的项目，核对依赖版本和 import，看实际用的是哪一个。
- 图画了环，却没说状态怎么合并、检查点存在哪。合上文档，看看自己能不能说出检查点存在哪里，以及恢复时靠什么找到之前的状态。

## 证据与来源

- [LangChain 官方博客：LangChain 与 LangGraph 双双 1.0](https://www.langchain.com/blog/langchain-langgraph-1dot0) — `create_agent`、`langchain-classic`、旧 prebuilt 弃用，本文 1.0 相关说法出自这里
- [LangChain 官方文档：运行时、框架与 harness 的区别](https://docs.langchain.com/oss/python/concepts/products) — LangGraph 定位为低层编排运行时、LangChain 1.0 建在其上的官方表述
- [LangChain 官方文档：Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) — 检查点、thread、人在回路与容错恢复的机制说明
- [LangGraph v1 迁移指南](https://docs.langchain.com/oss/python/migrate/langgraph-v1) — `create_react_agent` 弃用，改为 `langchain.agents.create_agent`。2026-12-31 打开核对
- [PyPI：langgraph](https://pypi.org/project/langgraph/) — 2026-12-31 查到最新版 1.3.6
- [PyPI：langchain](https://pypi.org/project/langchain/) — 2026-12-31 查到最新版 1.7.1
- 证据等级：框架定位与版本事实为官方一手；"面试里怎么答才准确"是我自己的判断。

## 过关标准（掌握门禁）

- [ ] 闭卷讲清 Node、Edge、State，以及和 LangChain 1.0 的分工
- [ ] 能说清条件边和 Checkpointer 各解决什么
- [ ] L3 能讲一次自己选框架或做恢复的经历
