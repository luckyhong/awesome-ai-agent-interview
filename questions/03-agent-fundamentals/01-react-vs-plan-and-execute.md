<!-- question-metadata
---
id: AGT-001
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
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

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/03-agent-fundamentals/01-react-vs-plan-and-execute.md)

国内高频 中 · 国内常见问法：ReAct 有什么缺点？和先规划再执行分别适合什么场景？

## 30 秒速答

> ReAct 根据每次行动的结果决定下一步；Plan-and-Execute 把较高层的目标先拆成计划，再由执行器处理。前者适合信息不足、需要探索的任务；后者有利于明确依赖、分工和预算。计划不是承诺，中间证据变了就要修订。两者都需要实际结果校验和停止条件。

## 原理图解

![AGT-001 — 原理图解](../../assets/diagrams/agt-001-react-vs-plan.png)

源文件: [agt-001-react-vs-plan.excalidraw](../../assets/diagrams/agt-001-react-vs-plan.excalidraw).

假设要回答「A 课程学完后为什么拿不到证书？」。课程目录能查到，能否拿证书还取决于学习状态和考试要求。

| 行动方式 | 实际做法 |
|---|---|
| ReAct | 查证书规则 → 发现还要考试成绩 → 再查成绩 → 得出结论 |
| Plan-and-Execute | 规划查规则、学员状态、考试记录三步；无依赖的查询可以并行；汇总后核验条件 |

ReAct 原论文交替生成推理和行动，再接收环境观察。现代服务可以让模型内部推理；应用只需要保存可观察的行动、输入、结果和决策状态，不必要求模型公开私有思考链。

规划器的价值不是把步骤一次写死，而是把依赖表达出来。比如只有知道课程 ID，才能查考试成绩。如果规则查询返回「此课无考试」，应删除后续成绩查询，而不是照旧执行。

设计时先列出不可变约束：允许的工具、权限、时间、费用上限。再决定在计划层还是执行层重新评估。ReAct 不是必须每步调用一次大模型，Plan-and-Execute 也不保证更省 token。模型大小、并行条件、重复规划和结果体积都会影响总账。

**白板练习：** 两个无依赖的只读查询分别耗时 2 秒、5 秒，忽略调度开销，串行 7 秒、并行 5 秒。如果第二个查询必须等待第一个返回课程 ID，则至少 7 秒。这个例子只解释依赖，不是模型实测性能。

## 追问链

**L1（概念层）**：一定要输出 Thought 才叫 ReAct 吗？
→ 不必。说明模型利用观察决定下一步即可；不要把公开推理文本当成执行证据。

**L2（工程层）**：计划第二步找不到课程，怎么恢复？
→ 区分可补资料、权限拒绝和目标已不可达。只在新证据允许时重规划，已经确认的副作用不再执行；总预算不重置。

**L3（验真层）**：如何证明规划真的更合适？
→ 在同一批任务、模型和预算下比较完成率、工具次数、耗时分位数和重规划率；记录失败路径。仅做白板题时说明尚无实测。

## 常见踩坑

- 把 Plan-and-Solve 提示法当作工具规划架构。
- 批准旧计划后，悄悄扩大操作范围。
- 把互相依赖的调用并行执行。

## 证据与来源

- [ReAct (Yao et al., 2022)](https://arxiv.org/abs/2210.03629) — 交替推理与行动的原始论文。
- [LangChain — Plan-and-Execute Agents](https://www.langchain.com/blog/plan-and-execute-agents) — 规划器与执行器分离的公开实现思路。
- [Plan-and-Solve (Wang et al., 2023)](https://arxiv.org/abs/2305.04091) — 解题提示方法，不等于带工具的架构。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 闭卷画出两条流程，写出重规划条件。
- [ ] 给证书查询标出数据依赖，算出上述耗时。
- [ ] 设计固定预算下的 A/B 验收方案。
