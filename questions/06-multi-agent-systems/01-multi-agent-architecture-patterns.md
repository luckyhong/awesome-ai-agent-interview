# Q1. 多智能体协作有哪些常见架构模式？

`难度` ⭐⭐⭐ · `标签` #多智能体 #架构模式 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 最常见的是 **Supervisor（主从/编排者）模式**：一个中心 Agent 负责拆解任务、分配给专职子 Agent、汇总结果，子 Agent 之间不直接通信，所有协调经过 Supervisor，结构清晰、易调试，是目前工程落地最多的模式。此外还有 **Pipeline（流水线）模式**（Agent 按固定顺序接力处理，上一个的输出是下一个的输入）、**Blackboard（黑板）模式**（多个 Agent 共享一块公共状态区，谁看到有能处理的信息谁就介入）、**Peer-to-peer/辩论模式**（多个 Agent 平等对话、互相质疑校验，常用于需要多视角审阅的场景，如代码评审）。

## 详细解析

**Supervisor 模式**：中心 Supervisor Agent 拿到任务后做拆解和路由，把子任务分发给对应领域的子 Agent（比如"研究员 Agent"负责搜索资料、"写作 Agent"负责整理成文），子 Agent 完成后把结果返回给 Supervisor，由 Supervisor 决定下一步（继续分发给别的子 Agent，还是汇总输出）。这是目前**工程落地最广泛**的模式，因为控制流集中在一个节点，调试和权限控制都更简单——子 Agent 犯错的影响范围可控，不会像去中心化架构那样扩散不可预测。

**Pipeline 模式**：多个 Agent 按固定顺序串联，类似 Workflow 但每一环节本身是一个有一定自主性的 Agent（比如"提取信息 Agent → 校验 Agent → 生成报告 Agent"依次接力）。适合任务本身有天然的**线性依赖顺序**，且每一步的输入输出边界清楚的场景。

**Blackboard 模式**：多个 Agent 共享一块公共的"黑板"（共享状态/工作记忆），每个 Agent 持续观察黑板上的信息，一旦发现自己能处理的部分就主动介入更新黑板，不需要中心调度者显式指派任务。灵活性最高，但也最难调试——很难提前预测某个具体输入会触发哪些 Agent 以什么顺序介入，多用于探索性强、任务边界模糊的研究型场景。

**Peer-to-peer / 辩论模式**：多个平等地位的 Agent 就同一个问题分别给出观点，再互相质疑/校验彼此的输出（比如让两个 Agent 分别写代码和挑刺、或多个 Agent 独立推理再投票取多数结果）。价值在于**用多视角互相校验降低单一模型的系统性偏差**，常见于需要高可靠性判断的场景（代码审查、内容审核），代价是成本成倍上升。

**怎么选**：任务能清楚拆解成几个专职角色、需要中心协调 → Supervisor；任务本身是线性流水作业 → Pipeline；任务探索性强、边界模糊、需要多方灵活协作 → Blackboard；需要多视角互相校验提高可靠性 → 辩论模式。工程实践中 Supervisor 模式因为可控性和可调试性最好，是大多数生产系统的默认选择。

## 图解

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
        direction LR
        P1[Agent A] --> P2[Agent B] --> P3[Agent C]
    end

    subgraph BB["Blackboard 模式"]
        BB1[Agent 1] <--> Board[(共享黑板)]
        BB2[Agent 2] <--> Board
        BB3[Agent 3] <--> Board
    end
```

## 面试官可能追问

- 追问 1：Supervisor 本身会不会成为性能瓶颈？（答题方向：会——所有协调都经过一个节点，子 Agent 之间无法直接协作，任务并行度受限；对高吞吐场景可以考虑分层 Supervisor（Supervisor 之下再分多个小组各有自己的子 Supervisor），或者对明确无依赖关系的子任务允许 Supervisor 一次性并行分发而不是逐个串行等待）
- 追问 2：子 Agent 该用同一个模型还是不同模型？（答题方向：取决于子任务的难度和成本敏感度——简单确定性强的子任务可以用更小更便宜的模型，复杂推理型子任务用更强的模型，Supervisor 本身因为要做全局判断和路由，通常建议用能力较强的模型）

## 参考资料

- [LangGraph - Multi-agent Systems](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) — 官方文档对 Supervisor / Swarm 等多智能体模式的分类
