# Q1. ReAct 和 Plan-and-Execute 两种 Agent 范式有什么区别？

`难度` ⭐⭐⭐ · `标签` #Agent架构 #ReAct #规划 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> ReAct 是"边想边做"：每一步都交替做"推理（Reasoning）"和"行动（Acting）"，看到工具返回结果再决定下一步。Plan-and-Execute 是"先规划再执行"：先把任务拆成一个完整的步骤列表，再按顺序（或并行）执行，中途一般不重新规划，除非引入 re-planning 机制。前者灵活、适合探索性强的任务；后者可控、适合步骤明确、需要提前评估成本的任务。

## 详细解析

**ReAct（Reasoning + Acting）**，出自论文 *ReAct: Synergizing Reasoning and Acting in Language Models*（2022），核心循环是：

```
Thought → Action → Observation → Thought → Action → Observation → ... → Final Answer
```

每一次 Action 执行完，模型都会看到真实的 Observation（工具返回结果），再重新推理下一步该做什么。好处是**能根据实际执行结果动态调整**，比如搜索工具第一次没搜到有用信息，模型可以换个关键词重试。代价是**每一步都要一次 LLM 调用**，步数多的任务延迟和成本都会明显上升，而且容易在信息不足时"想当然"地瞎猜下一步。

**Plan-and-Execute**（也叫 Plan-and-Solve），核心流程是：

```
先生成完整计划 [step1, step2, step3, ...] → 依次执行 → 汇总结果
```

规划阶段一次性想清楚要做哪几步，执行阶段可以用更轻量的模型/逻辑去跑每一步（甚至并行跑无依赖的步骤），只有当某一步失败或结果和预期严重不符时才触发 **re-plan**。好处是**规划和执行解耦**，可以提前把计划展示给用户确认（对高风险操作场景很重要），执行阶段也更容易做并行和成本控制。代价是**规划阶段掌握的信息有限**，如果最初的计划因为中间结果而不再合理，需要额外的 re-planning 逻辑去补救，不然会"硬着头皮执行一个已经不对的计划"。

**怎么选**：任务路径依赖前序结果、探索性强（比如"帮我调研一个不确定答案的问题"）→ ReAct 更合适；任务步骤在开始前基本可预测、需要成本/风险可控（比如"帮我把这 10 个文件都转换格式"）→ Plan-and-Execute 更合适。实际工程里两者常常混用：用 Plan-and-Execute 做顶层任务分解，每个子任务内部用 ReAct 处理不确定性。

## 图解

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

## 面试官可能追问

- 追问 1：LangGraph 里怎么同时支持这两种模式？（答题方向：LangGraph 是图结构，ReAct 是一个"条件循环边"回到同一个节点，Plan-and-Execute 是先经过 planner 节点生成状态里的 step 列表，再逐个节点执行，两者都能用同一套图原语表达）
- 追问 2：Plan-and-Execute 的 re-planning 什么时候触发？怎么判断"结果不符合预期"？（答题方向：可以用规则判断如工具报错/返回为空，也可以用一次额外的 LLM 判断调用做"结果是否满足该 step 目标"的校验，本质是引入了一个轻量的评估环节）

## 参考资料

- [ReAct 论文](https://arxiv.org/abs/2210.03629) — ReAct 范式的原始出处
- [LangGraph 官方文档 - Plan and Execute](https://langchain-ai.github.io/langgraph/tutorials/plan-and-execute/plan-and-execute/) — 官方给出的 Plan-and-Execute 参考实现
