<!-- question-metadata
---
id: AGT-001
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 32 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. ReAct 和 Plan-and-Execute 两种 Agent 范式有什么区别？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

国内高频 中 · 国内常见问法：ReAct 有什么缺点？和先规划再执行分别适合什么场景？

## 30 秒速答

> ReAct 是"边想边做"：每一步都交替做"推理（Reasoning）"和"行动（Acting）"，看到工具返回结果再决定下一步。Plan-and-Execute 是"先规划再执行"：先把任务拆成一个完整的步骤列表，再按顺序（或并行）执行，中途一般不重新规划，除非引入 re-planning 机制。前者灵活、适合探索性强的任务；后者可控、适合步骤明确、需要提前评估成本的任务。

## 原理图解

**ReAct（Reasoning + Acting）**，出自论文 *ReAct: Synergizing Reasoning and Acting in Language Models*（2022），核心循环是：

```
Thought → Action → Observation → Thought → Action → Observation → ... → Final Answer
```

每一次 Action 执行完，模型都会看到真实的 Observation（工具返回结果），再重新推理下一步该做什么。好处是**能根据实际执行结果动态调整**，比如搜索工具第一次没搜到有用信息，模型可以换个关键词重试。代价是**每一步都要一次 LLM 调用**，步数多的任务延迟和成本都会明显上升，而且容易在信息不足时"想当然"地瞎猜下一步。

**Plan-and-Execute**，核心流程是：

```
先生成完整计划 [step1, step2, step3, ...] → 依次执行 → 汇总结果
```

规划阶段一次性想清楚要做哪几步，执行阶段可以用更轻量的模型/逻辑去跑每一步（甚至并行跑无依赖的步骤），只有当某一步失败或结果和预期严重不符时才触发 **re-plan**。好处是**规划和执行解耦**，可以提前把计划展示给用户确认（对高风险操作场景很重要），执行阶段也更容易做并行和成本控制。代价是**规划阶段掌握的信息有限**，如果最初的计划因为中间结果而不再合理，需要额外的 re-planning 逻辑去补救，不然会"硬着头皮执行一个已经不对的计划"。

**怎么选**：任务路径依赖前序结果、探索性强（比如"帮我调研一个不确定答案的问题"）→ ReAct 更合适；任务步骤在开始前基本可预测、需要成本/风险可控（比如"帮我把这 10 个文件都转换格式"）→ Plan-and-Execute 更合适。实际工程里两者常常混用：用 Plan-and-Execute 做顶层任务分解，每个子任务内部用 ReAct 处理不确定性。

## 图解

先顺着这张白板图走一遍。左边是 ReAct：想、做、看、再想。右边是 Plan-and-Execute：先把计划写完，再逐步做，对不上就重来。

![ReAct 与 Plan-and-Execute 的手绘对照](../../assets/diagrams/agt-001-react-vs-plan.png)

源文件：[agt-001-react-vs-plan.excalidraw](../../assets/diagrams/agt-001-react-vs-plan.excalidraw)。下面这张是同一件事的结构图，方便对照。

```mermaid
flowchart TB
    subgraph ReAct["ReAct：边想边做"]
        direction LR
        T1[Thought] --> A1[Action] --> O1[Observation] --> T2[Thought] --> A2[Action] --> O2[Observation] --> R1[Final Answer]
    end

    subgraph PlanExec["Plan-and-Execute：先规划再执行"]
        direction TB
        P[Planner 生成计划] --> S1[Step 1]
        P --> S2[Step 2]
        P --> S3[Step 3]
        S1 --> Check{结果符合预期?}
        S2 --> Check
        S3 --> Check
        Check -->|否| RP[Re-plan]
        RP --> P
        Check -->|是| R2[汇总结果]
    end
```

## 追问链

**L1（概念层）**：推理模型自带长思考了，ReAct 的 Thought 还需要显式写出来吗？
→ 形式变了，循环没变。现在的模型把推理放在内部完成，你看到的 Thought 可能只剩摘要；但「行动—观察—再决策」的骨架还在。面试里说清这一点，比背 Thought/Action/Observation 三个词管用。

**L2（工程层）**：Plan-and-Execute 的 re-planning 什么时候触发？怎么判断计划已经不对了？
→ 两类信号：硬信号是工具报错、返回为空、参数校验不过；软信号要加一次校验调用，判断这一步的结果满不满足子目标。我自己的做法是硬信号自动 re-plan，软信号只记日志、攒够样本再决定要不要上校验——校验调用本身也要花钱和时间。

**L3（验真层）**：你说项目里用了 Plan-and-Execute，计划平均几步？re-plan 触发率多少？比纯 ReAct 省了多少调用？
→ 答不出步数和触发率，说明没真跑过。准备好三个数：平均步数、re-plan 率、单任务平均模型调用次数，再补一句为什么这个任务适合先规划。

## 常见踩坑

- 把 Plan-and-Solve 提示论文，说成 Plan-and-Execute 架构本身。
- 说 Plan-and-Execute 从不重规划。计划走偏时要有 re-plan，否则会硬执行错计划。
- 讲不出平均步数和 re-plan 比例，说明没真跑过。

## 证据与来源

- [ReAct 论文（Yao et al., 2022）](https://arxiv.org/abs/2210.03629) — 官方一手：ReAct 循环的原始出处
- [LangChain — Plan-and-Execute Agents（2023-05）](https://www.langchain.com/blog/plan-and-execute-agents) — 工程范式的出处：先规划再逐步执行，并写明受 Plan-and-Solve 与 BabyAGI 启发
- [Plan-and-Solve 论文（Wang et al., ACL 2023）](https://arxiv.org/abs/2305.04091) — 零样本 CoT 提示技巧，不是带工具的 Agent 架构；别把它和 Plan-and-Execute 当成同一个东西
- 证据等级说明：ReAct 定义有论文支撑；Plan-and-Execute 按工程实践与 LangChain 公开设计来讲；「顶层规划、子任务内 ReAct」的混用建议是我的工程判断

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 能画出两种范式的循环图，并说清各自的失败长什么样
- [ ] L3 追问能用自己的项目数字回答
