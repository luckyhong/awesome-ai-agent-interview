<!-- question-metadata
---
id: MAS-001
volume: 分轨卷
chapter: 多智能体协作系统
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：多 Agent 50 位作者 / 63 场，常接着问怎么拆"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. 多智能体协作有哪些常见架构模式？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：多个 Agent 怎么拆？结果谁汇总？

## 30 秒速答

> 工程里常用的是 **Supervisor（主管/编排者）模式**：一个中心 Agent 负责拆解任务、分配给专职子 Agent、汇总结果，子 Agent 之间不直接通信，所有协调经过 Supervisor，结构清晰、易调试，至于它是不是用得最多的一种，没有公开统计可以证明。此外还有 **Pipeline（流水线）模式**（Agent 按固定顺序接力处理，上一个的输出是下一个的输入）、**Blackboard（黑板）模式**（多个 Agent 共享一块公共状态区，谁看到有能处理的信息谁就介入）、**Peer-to-peer/辩论模式**（多个 Agent 平等对话、互相质疑校验，常用于需要多视角审阅的场景，如代码评审）。

## 原理图解

**Supervisor 模式**：中心 Supervisor Agent 拿到任务后做拆解和路由，把子任务分发给对应领域的子 Agent（比如"研究员 Agent"负责搜索资料、"写作 Agent"负责整理成文），子 Agent 完成后把结果返回给 Supervisor，由 Supervisor 决定下一步（继续分发给别的子 Agent，还是汇总输出）。它在工程里用得很多，因为控制流集中在一个节点，调试和权限控制都更简单——子 Agent 犯错的影响范围可控，不会像去中心化架构那样扩散不可预测。

**Pipeline 模式**：多个 Agent 按固定顺序串联，类似 Workflow 但每一环节本身是一个有一定自主性的 Agent（比如"提取信息 Agent → 校验 Agent → 生成报告 Agent"依次接力）。适合任务本身有天然的**线性依赖顺序**，且每一步的输入输出边界清楚的场景。

**Blackboard 模式**：多个 Agent 共享一块公共的"黑板"（共享状态/工作记忆），每个 Agent 持续观察黑板上的信息，一旦发现自己能处理的部分就主动介入更新黑板，不需要中心调度者显式指派任务。灵活性最高，但也最难调试——很难提前预测某个具体输入会触发哪些 Agent 以什么顺序介入，多用于探索性强、任务边界模糊的研究型场景。

**Peer-to-peer / 辩论模式**：多个平等地位的 Agent 就同一个问题分别给出观点，再互相质疑/校验彼此的输出（比如让两个 Agent 分别写代码和挑刺、或多个 Agent 独立推理再投票取多数结果）。价值在于**用多视角互相校验降低单一模型的系统性偏差**，常见于需要高可靠性判断的场景（代码审查、内容审核），代价是成本成倍上升。

**怎么选**：任务能清楚拆解成几个专职角色、需要中心协调 → Supervisor；任务本身是线性流水作业 → Pipeline；任务探索性强、边界模糊、需要多方灵活协作 → Blackboard；需要多视角互相校验提高可靠性 → 辩论模式。我的判断是：Supervisor 模式可控、好调试，多数生产系统会先从它开始（作者推断，没有统计支撑）。

**2026 年的共识收窄了**：模式还是这几种，但哪种真在生产里跑，答案比两年前清楚得多。Anthropic 的研究系统是 Supervisor（他们叫 orchestrator-worker）的标杆案例；Cognition 在 2026 年 4 月复盘说，真正跑通的是「多个 Agent 贡献判断、写操作保持单线程」的窄形态，无结构的 swarm 协商基本是干扰项。Blackboard 和纯辩论在生产里很少见，面试时提可以，别当主推方案。

## 图解

先看 Supervisor：主管派活，子 Agent 把结果交回来，彼此不直接改同一份东西。写操作尽量留在一条线上。

![Supervisor 多 Agent 协作](../../assets/diagrams/mas-001-supervisor.png)

源文件：[mas-001-supervisor.excalidraw](../../assets/diagrams/mas-001-supervisor.excalidraw)。

```mermaid
flowchart TB
    subgraph SUP["Supervisor 模式"]
        S[Supervisor] --> W1[子Agent 研究员]
        S --> W2[子Agent 写作]
        S --> W3[子Agent 校验]
        W1 --> S
        W2 --> S
        W3 --> S
    end

    subgraph PIPE["Pipeline 模式"]
        P1[Agent A] --> P2[Agent B] --> P3[Agent C]
    end

    subgraph BB["Blackboard 模式"]
        BB1[Agent 1] <--> Board[(共享黑板)]
        BB2[Agent 2] <--> Board
        BB3[Agent 3] <--> Board
    end
    SUP ~~~ PIPE
    PIPE ~~~ BB
```

## 追问链

**L1（概念层）**：Supervisor 和 Pipeline 的本质区别是什么？
→ 谁决定下一步。Pipeline 的顺序是写死的，Supervisor 是运行时由中心 Agent 决定分给谁、要不要再来一轮。顺序能提前定死的任务，用 Pipeline 更便宜也更可测；别为了显得智能硬上 Supervisor。

**L2（工程层）**：Supervisor 会不会成为瓶颈？子 Agent 用同一个模型吗？
→ 会，所有协调都过它。解法是无依赖子任务并行分发、必要时分层 Supervisor。模型选型按子任务难度分：Supervisor 做全局判断用强模型，简单确定的子任务用便宜模型。Anthropic 的实测就是强模型带队、次一档模型做子 Agent。

**L3（验真层）**：你说用了 Supervisor 架构，子 Agent 之间出过什么问题？怎么发现的？
→ 要讲得出真实事故：子任务拆重了、结果互相矛盾、某个子 Agent 绕圈子。还要有观测手段——每个子 Agent 的输入输出和耗时能不能追溯。讲不出事故的，要么没上线，要么没看过日志。

## 常见踩坑

下面是准备建议，不是面试统计。

- 顺序能提前定死的任务，硬上 Supervisor，又贵又难测。拿一个你做过的流程，先写下步骤能不能提前排好；能排好，Pipeline 就够用。
- 所有子任务都用同一个最强模型，成本账没算。把每个子任务标成「要判断」或「照着做」，看看哪几个能换成便宜模型。
- 讲得出架构图，讲不出一次子 Agent 结果互相矛盾的事故。合上文档，讲一次两个子 Agent 的结论在哪里冲突、你是怎么发现的；没有经历就直说。

## 证据与来源

- [Anthropic Engineering — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 官方一手：orchestrator-workers 等模式的官方分类；其研究系统的生产实测另见 Anthropic 工程博客《How we built our multi-agent research system》（2025-06）
- [Cognition — Don't Build Multi-Agents（2025-06）](https://cognition.ai/blog/dont-build-multi-agents) — 一线反方：并行写作者会做出互相冲突的隐含决定
- [Cognition — Multi-Agents: What's Actually Working（2026-04）](https://cognition.com/blog/multi-agents-working) — 复盘：写操作保持单线程、其他 Agent 只贡献判断，这类窄形态才跑通
- 证据等级说明：模式分类是框架文档与学界共识；哪种真在生产跑，依据上述两家 2025–2026 年的公开复盘

## 过关标准（掌握门禁）

- [ ] 闭卷说清四种模式的适用条件和翻车点
- [ ] 能为一个真实任务选模式并说清为什么不用其他三种
- [ ] L3 追问能讲出一次子 Agent 协作事故和排查过程
