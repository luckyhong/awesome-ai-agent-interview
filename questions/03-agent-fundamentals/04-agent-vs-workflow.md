# Q4. Agent 和 Workflow（固定流程编排）的边界怎么划？

`难度` ⭐⭐⭐ · `标签` #Agent架构 #Workflow #架构选型 · `更新` 2026-09-02 · `来源` 国外（Anthropic）

## 30 秒速答

> 判断标准是"下一步做什么，是代码里写死的，还是由 LLM 在运行时动态决定的"。Workflow 是预先定义好的固定路径（DAG），LLM 只负责填充某些节点里的内容；Agent 是路径本身也由 LLM 决定，包括要不要调用工具、调用哪个、调用几次。工程上优先选 Workflow，因为更可控、可测试、成本可预测；只有任务的不确定性/开放性高到用固定流程无法覆盖时，才升级到 Agent。

## 详细解析

Anthropic 在 *Building Effective Agents* 里给出了一个被广泛引用的区分：

- **Workflow**：LLM 和工具按照**预先写好的代码路径**编排，比如"先做意图分类 → 根据分类结果路由到对应的固定处理链 → 生成最终回复"。即使每一步都调用 LLM，整体的**控制流是确定的**，开发者知道执行到第几步、下一步是什么。
- **Agent**：LLM **在运行时自主决定控制流**——要不要调用工具、调用哪个、参数是什么、要不要再调用一次、什么时候算完成，这些决策都交给模型，不是提前写死的分支逻辑。

**为什么优先选 Workflow**：确定性带来的好处是实打实的——单元测试好写、失败排查容易定位到具体节点、成本和延迟可预估、行为可预测（这对客服、金融这类对稳定性要求高的场景尤其重要）。很多"看起来需要 Agent"的需求，拆解后其实是几个固定步骤 + 每步用 LLM 做内容生成/判断，用 Workflow 就能覆盖，没必要上 Agent 的复杂度和不可预测性。

**什么时候真的需要 Agent**：任务的步骤数和顺序本身**无法提前枚举**——比如"帮我调研一个开放性问题并给出结论"，需要几次搜索、搜什么关键词、要不要追问，都取决于中间结果，这种开放性是 Workflow 的固定 DAG 结构无法覆盖的，才值得引入 Agent 的自主决策能力（以及随之而来的不确定性和调试成本）。

一个实用的经验法则：**从 Workflow 开始，只在明确遇到"固定路径覆盖不了的分支爆炸"时，再局部引入 Agent 子模块**，而不是一上来就用一个大 Agent 兜住整个系统。

## 图解

```mermaid
flowchart TB
    subgraph WF["Workflow：路径固定"]
        direction LR
        W1[意图分类] --> W2{路由}
        W2 -->|类型A| W3[固定处理链A]
        W2 -->|类型B| W4[固定处理链B]
        W3 --> W5[生成回复]
        W4 --> W5
    end

    subgraph AG["Agent：路径由模型决定"]
        direction LR
        A1[LLM 决策] -.动态选择.-> A2[工具1]
        A1 -.动态选择.-> A3[工具2]
        A1 -.动态选择.-> A4[直接回答]
        A2 --> A1
        A3 --> A1
    end
```

## 面试官可能追问

- 追问 1：能不能举一个"看起来需要 Agent，实际上 Workflow 就够"的反例？（答题方向：比如"客服工单自动分类并回复"，看似需要"智能判断"，但分类类别、每类的处理话术都是有限且提前可枚举的，用固定分类节点 + 路由链就够，没必要让 LLM 自主决定要不要调用工具/调几次）
- 追问 2：Workflow 和 Agent 可以混合吗？怎么混合？（答题方向：可以——顶层用 Workflow 编排大的业务阶段，某个不确定性高的节点内部封装成一个 Agent 子任务，对外表现为 Workflow 里的一个"黑盒节点"，这样兼顾整体可控性和局部灵活性）

## 参考资料

- [Anthropic - Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — Workflow vs Agent 区分的权威出处，附带多种 Workflow 模式（Prompt Chaining、Routing、Parallelization、Orchestrator-Workers、Evaluator-Optimizer）
