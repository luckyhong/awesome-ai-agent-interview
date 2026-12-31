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

[English](../../questions-en/06-multi-agent-systems/01-multi-agent-architecture-patterns.md)

国内高频 高 · 国内常见问法：多个 Agent 怎么拆？结果谁汇总？

## 30 秒速答

> 先看谁掌握控制流与共享状态。可预测任务用固定工作流；需要专业分工时，用 Supervisor 分派并汇总；需要专员接管用户会话时用 Handoff；独立子任务可并行。多 Agent 不是默认选择。

## 原理图解

用同一个课程咨询任务比较：查课程、核对成绩、生成学习建议。

| 模式 | 控制归属 | 主要代价 |
|---|---|---|
| 固定流水线 | 应用顺序 | 不适合动态推断下一步 |
| Supervisor / workers | 主管持有目标与汇总 | 分派错误和上下文传递 |
| Handoff | 当前专员接管对话 | 交接约束、回退与循环 |
| 并行 fan-out/fan-in | 调度器分发、聚合 | 冲突、慢分支、预算 |

这些维度可以组合，不是四个互斥框架。Supervisor 可以使用固定并行查询，也可以让模型调用专员。写操作应由一个受权的执行入口负责，其他 Agent 返回提案或证据。先定结果契约、责任人、最大深度和总预算，再确定角色。流程图中的聚合阶段要校验必要输出是否齐全。

![Q1. 多智能体协作有哪些常见架构模式？](../../assets/diagrams/mas-001-supervisor.png)

[可编辑源文件](../../assets/diagrams/mas-001-supervisor.excalidraw)

## 追问链

**L1 (概念层)**：主管和 Handoff 最大区别？
→ 主管保留最终控制，Handoff 把当前交互交给另一 Agent。

**L2 (工程层)**：两个专员都能写同一个结果怎么办？
→ 分配互不重叠的产物或由唯一写入者合并；冲突拒绝而不是后写覆盖。

**L3 (验真层)**：如何选对架构？
→ 给固定流程、动态分派、并行三种实现同一评估集，比较成功、P95、成本、重复副作用。

## 常见踩坑

- 按角色数衡量系统复杂度价值。
- 让所有 Agent 互相对话却无退出规则。
- 把主管模型当权限系统。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 编排模式与优先采用简单方案；下文数字为教学假设。
- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — 不同编排方式与应用代码控制流程。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 对同一任务画出主管与交接架构，标注最终所有者。
- [ ] 解释为什么两次独立 API 调用未必需要两个 Agent。
- [ ] 列出预算耗尽的退出行为。
