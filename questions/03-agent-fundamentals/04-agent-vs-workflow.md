<!-- question-metadata
---
id: AGT-004
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：17 位作者 / 23 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q4. Agent 和 Workflow 的边界怎么划？什么时候不该用 Agent？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

国内高频 低 · 国内常见问法：Agent 和 Workflow 有什么区别？这个场景为什么适合 Workflow？

## 30 秒速答

> 先看下一步谁说了算。路径写在代码里，模型只负责填内容，这是 Workflow。下一步调哪个工具、要不要再来一次，由模型当场决定，才是 Agent。步骤能列全、延迟和成本要稳、或者做错了收不回来，就别上 Agent。原来单独讲「什么时候不该用 Agent」的那道题，已经并进这一题。

## 原理图解

先问一句：下一步谁说了算。代码说了算，是 Workflow；模型当场决定，才是 Agent。

![Workflow 和 Agent 的边界](../../assets/diagrams/agt-004-workflow-boundary.png)

源文件：[agt-004-workflow-boundary.excalidraw](../../assets/diagrams/agt-004-workflow-boundary.excalidraw)。

Anthropic 在 *Building Effective Agents* 里给出了一个被广泛引用的区分：

- **Workflow**：LLM 和工具按照**预先写好的代码路径**编排，比如"先做意图分类 → 根据分类结果路由到对应的固定处理链 → 生成最终回复"。即使每一步都调用 LLM，整体的**控制流是确定的**，开发者知道执行到第几步、下一步是什么。
- **Agent**：LLM **在运行时自主决定控制流**——要不要调用工具、调用哪个、参数是什么、要不要再调用一次、什么时候算完成，这些决策都交给模型，不是提前写死的分支逻辑。

**为什么优先选 Workflow**：确定性带来的好处是实打实的——单元测试好写、失败排查容易定位到具体节点、成本和延迟可预估、行为可预测（这对客服、金融这类对稳定性要求高的场景尤其重要）。很多"看起来需要 Agent"的需求，拆解后其实是几个固定步骤 + 每步用 LLM 做内容生成/判断，用 Workflow 就能覆盖，没必要上 Agent 的复杂度和不可预测性。

**什么时候真的需要 Agent**：任务的步骤数和顺序本身**无法提前枚举**——比如"帮我调研一个开放性问题并给出结论"，需要几次搜索、搜什么关键词、要不要追问，都取决于中间结果，这种开放性是 Workflow 的固定 DAG 结构无法覆盖的，才值得引入 Agent 的自主决策能力（以及随之而来的不确定性和调试成本）。

我的经验法则：**从 Workflow 开始，只在明确遇到"固定路径覆盖不了的分支爆炸"时，再局部引入 Agent 子模块**，而不是一上来就用一个大 Agent 兜住整个系统。

**这几类情况直接别用 Agent**：

1. 步骤能画成完整流程图。固定路径更可测，也更便宜。
2. 延迟或成本必须稳。Agent 跑几轮事先不知道，最坏会顶到步数上限。
3. 做错了收不回来。转账、删数据、对外发信，让模型给建议，执行前问人。确认界面要写清做什么、参数是什么、依据哪条信息。
4. 正则或几条规则就能解决。套一层 Agent 只是多了不确定性。

不用 Agent 不等于不用模型。Workflow 里每一步都可以调模型，否定的是自主决定路径，不是模型本身。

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

## 追问链

**L1（概念层）**：用了 LLM 的系统就叫 Agent 吗？
→ 不叫。看控制流归谁：路径写死在代码里、LLM 只填内容，是 Workflow；下一步做什么由模型运行时决定，才是 Agent。名字不重要，边界要划得清。

**L2（工程层）**：Workflow 和 Agent 怎么混合？边界画在哪？
→ 顶层 Workflow 编排业务阶段，不确定性高的那一步封成 Agent 子模块，对外就是一个节点。边界画在「这一步的路径能不能提前枚举」：能枚举的归代码，不能的才归模型。子模块要给步数上限和超时，别让它把整个流程拖死。

**L3（验真层）**：举一个你砍掉 Agent、改回 Workflow 的例子。当时为什么砍？砍完指标怎么变？
→ 这题考的是判断力，不是技术。能讲出「原来想上 Agent，拆完发现只有三个固定分支，改回 Workflow 后延迟和成本降了多少」，比讲十个 Agent 架构都加分。判断「不确定性够不够高」时，最好拿历史日志说话：这类任务人工走过多少种路径，最常见的几条覆盖了多少比例。

## 常见踩坑

- 系统里用了 LLM，就把它叫成 Agent。路径写在代码里，那是 Workflow。
- 步骤能提前列全，还硬上 Agent，延迟和成本都更难控。
- 混合架构里，Agent 子模块没有步数上限和超时，把整个流程拖死。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 官方一手：Workflow 与 Agent 的区分、五种 Workflow 模式（Prompt Chaining / Routing / Parallelization / Orchestrator-Workers / Evaluator-Optimizer）都出自这篇
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — 官方一手：什么情况才值得做 Agent 的三条判据
- 证据等级说明：定义与判据有官方出处；「从 Workflow 开始、局部引入 Agent」是两家官方建议一致的方向，我照此执行

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 拿到一个需求，能在两分钟内判断该用 Workflow 还是 Agent，并说清理由
- [ ] L3 追问能用自己的项目数字回答
