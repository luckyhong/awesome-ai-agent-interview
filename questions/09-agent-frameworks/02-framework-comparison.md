---
id: FRM-002
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
---

# Q2. LangGraph / AutoGen / CrewAI 这些主流 Agent 框架该怎么选？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

## 30 秒速答

> 先说一个 2026 年的现状：**AutoGen 已经出局**。微软 2025 年 10 月把它放进维护模式，2026 年 11 月直接归档了仓库，不再修 bug、也不修安全漏洞；官方继任者是 Microsoft Agent Framework（2026 年 4 月 1.0 GA，合并了 AutoGen 和 Semantic Kernel）。所以新项目别再选 AutoGen，面试里提它，要带上这句。剩下两个：**LangGraph** 是底层图编排运行时，控制最细，适合复杂分支、状态管理、人工审批；**CrewAI** 是"角色-任务"高层抽象，上手快，但它官方现在也建议生产应用先用 Flow 把结构定死、Crew 只做其中一步。选型核心问题没变：你的控制流有多复杂、多不确定。

## 原理图解

**一句话**：2026 年选 Agent 框架，先排除已归档的 AutoGen；剩下主要看控制流有多复杂：要精细控制分支和状态选 LangGraph，角色分工清楚、想快速搭起来选 CrewAI，但它的生产用法是先用 Flow 定好流程。

**LangGraph**：核心是显式的图（节点+边+状态），控制粒度最细——可以精确定义每一步的执行逻辑、条件分支的判断规则、状态怎么在节点间流转。适合需要高度定制化控制流的生产系统，代价是需要开发者自己搭建更多结构（更接近"给你一套底层积木"而不是"给你一个开箱即用的模板"）。生态上和 LangChain 的工具/模型集成组件配合紧密。

**CrewAI**：高层抽象——定义几个 Agent（role 角色、goal 目标、backstory 背景设定）和一组 Task，按顺序或层级模式编排。"组建一个团队"的说法很好懂，上手快。但注意它这两年的转向：官方文档现在明确建议**生产应用先写 Flow**——Flow 是事件驱动的确定性流程，管状态、分支、持久化；Crew 只作为 Flow 里的一步去干需要自主性的活。作者的理解是：把整条链路都交给角色扮演式的自主协作，流程不容易控制，所以官方补上了确定性的那一层。各家是否都在往「确定性骨架 + 局部自主」收敛，也是作者的观察。

**AutoGen（已归档，别选）**：微软研究院的项目，早期以 **GroupChat**（多 Agent 群聊）著称——几个 Agent 轮流发言协商，Manager 决定下一个谁说。0.4 版重写成了事件驱动架构。

但这条线已经停了：最后版本停在 2025 年 9 月的 0.7.5，2025 年 10 月进维护模式，2026 年 11 月仓库归档，README 明说不再提供 bug 修复、安全修复和支持，官方甚至劝退生产使用。

新项目微软让用 **Microsoft Agent Framework**——AutoGen 和 Semantic Kernel 合并的继任者，2026 年 4 月 1.0 GA，.NET 和 Python 双语言。原作者另起的社区 fork 叫 AG2，还在更新，但那已经不是微软的产品了。

面试里被问 AutoGen，正确答法是先讲清这段身世，再谈 GroupChat 的思想值不值得借鉴。

**选型的实用判断维度**：

1. **控制流复杂度**：需要精细的条件分支、状态管理 → LangGraph；结构相对固定的角色协作 → CrewAI（记得用 Flow 兜底）；微软生态、.NET 技术栈 → Microsoft Agent Framework；AutoGen 直接排除，已归档
2. **团队熟悉度和生态**：已经在用 LangChain 生态的工具链，LangGraph 的整合成本更低；团队更看重快速搭建原型，CrewAI 的开发效率优势明显
3. **长期可维护性**：生产级、需要长期迭代的复杂系统，底层框架的可控性和可调试性（LangGraph 更接近"看得见摸得着"的图结构）往往比短期开发效率更重要

**不要忽视"完全自己写"这个选项**：对于足够简单的 Agent（比如就是一个 ReAct 循环（模型决定、调工具、看结果、再决定，如此反复）+ 几个工具），有时候直接手写一个最基础的 while 循环 + 模型调用，比引入一整套框架的学习成本和抽象开销更划算——框架的价值在于处理复杂场景下的通用问题（状态管理、并发、可观测性），简单场景不一定需要为此买单。

## 追问链

**L1（概念层）**：这些框架能不能混用，比如 CrewAI 的某个 Agent 内部用 LangGraph 实现？
→ 技术上能，大家最终都是调模型 API 加组织执行逻辑。但混用的代价是团队要同时装两套心智模型，排查问题时先要搞清这一步归谁管。我的做法是定一个主框架，缺口用直接调 API 补，不深度混用两个高层框架。

**L2（工程层）**：选型选错了，中途换框架成本高不高？
→ 看业务逻辑和编排逻辑耦合多深。工具实现、Prompt 内容跟框架代码分得干净，换框架就是重写编排层；业务规则全埋在框架特有的高层封装里，那就等于重写。AutoGen 归档就是现成的例子：仓库已归档，微软建议迁到 Microsoft Agent Framework，并提供了迁移指南。回答时最好带上自己的情况：编排代码大约多少行，工具和业务逻辑有没有单独成模块，估一下迁移要几天。

**L3（验真层）**：你上个项目选了哪个框架？为什么不用另外两个？上线后最后悔的选型决定是什么？
→ 按四件事答：项目要解决什么控制流问题；选它的具体理由；放弃另外两个的具体理由，最好是试过或评估过的；上线后遇到的一次框架带来的问题，比如调试困难、升级改接口、状态不好恢复，以及怎么处理的。没做过选型就直说，讲你评估时比较了哪些点。只会背对比表的，面试官一听就知道。

## 常见踩坑

下面是准备建议，不是面试统计。

- 新项目还把 AutoGen 当成可选项。仓库已经归档，不再修 bug 和安全问题。面试前先想一想：它的继任者叫什么，什么时候发布的 1.0？
- 只背对比表，说不出自己为什么放弃另外两个。对每个没选的框架，各写一条和你项目有关的理由。
- 生产环境直接上 Crew，不先用 Flow 把结构和状态定住。如果用的是 CrewAI，分别列出放在 Flow 里的步骤和交给 Crew 的步骤。

## 证据与来源

- [microsoft/autogen 仓库](https://github.com/microsoft/autogen) — 归档状态与官方劝退声明，README 原文
- [Microsoft 官方博客：Agent Framework 1.0 GA](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-apr-2026/) — 继任者合并 AutoGen 与 Semantic Kernel、.NET/Python 双语言
- [CrewAI 官方文档：生产架构](https://docs.crewai.com/en/concepts/production-architecture) — "生产应用先写 Flow"的官方建议。2026-12-31 打开时跳转到 v1.15.56 文档
- [PyPI：crewai](https://pypi.org/project/crewai/) — 2026-12-31 查到最新版 1.15.56（2026-12-27 发布）
- [PyPI：autogen-agentchat](https://pypi.org/project/autogen-agentchat/) — 2026-12-31 查到最新版仍是 0.7.5（2025-09-30 发布）
- [PyPI：agent-framework](https://pypi.org/project/agent-framework/) — Microsoft Agent Framework 的 Python 包，2026-12-31 查到最新版 1.29.0
- [LangChain 官方文档：运行时、框架与 harness](https://docs.langchain.com/oss/python/concepts/products) — LangGraph 的运行时定位
- 证据等级：各框架状态与定位为官方一手；选型判断是我自己的。

## 过关标准（掌握门禁）

- [ ] 闭卷说出 AutoGen 已归档，以及现在该看的继任者
- [ ] 能按控制流复杂度，在 LangGraph 和 CrewAI 之间做选择
- [ ] L3 追问能讲出一次真实的选型理由和后悔点
