<!-- question-metadata
---
id: AGT-004
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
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

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/03-agent-fundamentals/04-agent-vs-workflow.md)

国内高频 低 · 国内常见问法：Agent 和 Workflow 有什么区别？这个场景为什么适合 Workflow？

## 30 秒速答

> 看控制流由谁决定。Workflow 的路径由代码规定，模型可以分类或生成内容；Agent 的一部分行动和结束时机由模型在运行中决定。固定路径能满足需求就优先用 Workflow，只有需要探索时才引入 Agent。即使有 Agent，权限、审批、预算、结果验收仍归应用。

## 原理图解

![AGT-004 — 原理图解](../../assets/diagrams/agt-004-workflow-boundary.png)

源文件: [agt-004-workflow-boundary.excalidraw](../../assets/diagrams/agt-004-workflow-boundary.excalidraw).

拿三个课程服务需求比较：

| 需求 | 先选 | 理由 |
|---|---|---|
| 查询学习进度 | Workflow | 校验身份 → 查进度 → 展示结果，只有有限分支 |
| 解释为什么无法观看课程 | 混合 | 固定身份与权限检查；故障排查需要根据证据决定下一次只读查询 |
| 给学员发补课通知 | Workflow 审批节点 | 模型可拟文案；确认收件人与内容后才允许发送 |

固定控制流不代表所有输出确定。同一步模型分类可能不稳定；固定图也能有条件分支、循环和并行。相反，Agent 也可以运行在图内的一个节点。判断关键是模型是否能在运行时选择行动，而不是框架宣称自己叫 Agent。

从固定路径上线基线，再看历史请求中有多少需要额外工具或新路径。仅在基线不够的部分引入 Agent，并限制可调用集合和退出条件。对外写入仍通过代码定义的确认与执行路径。

**练习：** 一个流程的 90 条已标注请求中，80 条可由三条固定路径处理，10 条需要探索。这个假设样本只能说明覆盖范围，不能据此认定混合架构节省多少钱。还需要比较两种方案在相同测试集上的任务成功、延迟、成本和安全失败。

## 追问链

**L1（概念层）**：每个节点都调用 LLM，还是 Workflow 吗？
→ 可以是。模型处理内容，代码决定允许的分支；要区分模型分类和开放式行动选择。

**L2（工程层）**：哪些逻辑不能交给模型？
→ 租户权限、写入授权、额度与最终状态核验应独立于模型输出。探索子模块超限后要能退回固定流程。

**L3（验真层）**：怎么决定是否砍掉 Agent？
→ 对比同类真实请求的路径覆盖、任务完成率、P95、费用与安全事件；给出分母和未覆盖请求。没有上线数据就讲可复现原型。

## 常见踩坑

- 只看有没有模型，不看控制权。
- 因存在条件分支就把 Workflow 改成 Agent。
- 把确认与权限交给模型判断并执行。

## 证据与来源

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — 区分固定编排与动态决策、强调可靠反馈和清晰停止条件。
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — Agent 适用场景与安全控制的设计建议；上面的课程例子是教学假设。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 闭卷给三个新需求选方案并讲清理由。
- [ ] 画出混合流程的权限与退出边界。
- [ ] 解释 80/90 的含义以及还缺哪些验收数据。
