<!-- question-metadata
---
id: MAS-002
volume: 分轨卷
chapter: 多智能体协作系统
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mas-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：50 位作者 / 63 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. 什么时候该用多智能体系统，而不是单个 Agent + 多个工具？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/06-multi-agent-systems/02-when-to-use-multi-agent.md)

国内高频 高 · 国内常见问法：为什么要拆成多个 Agent？单 Agent 为什么不行？

## 30 秒速答

> 只有拆分带来可以测量的收益才值得。典型信号是需要不同专长或独立上下文、子任务可并行、权限隔离确有价值。固定查询并发通常一个 Agent 加多个工具就够。强耦合任务拆分会增加成本、延迟与交接错误。

## 原理图解

假设两项独立资料查询分别 2s 和 3s，汇总 1s：串行 6s，并行约 4s，若新增分派和交接开销 2s，收益消失。若 A 的结果是 B 的必要输入，并行也无效。这个计算是理想时延模型，不是基准实测。

按同一模型、同一输入集、同一工具权限和验收规则比较：

- 单 Agent 顺序工具；单 Agent 并行工具；主管 + 专员。
- 成功率按完整任务计算，缺一项不能算成功；看 P50/P95 与总 token。
- 比较每成功任务成本，统计超时、重复写入、人工介入。假设单 100 次花 10 元、80 次成功：每成功任务 0.125 元；多 100 次花 20 元、90 次成功：约 0.222 元。是否值得取决于业务收益和关键失败。

不要把多 Agent 的内部评估提升推广到所有任务；[Anthropic 研究系统](https://www.anthropic.com/research/multi-agent-research-system) 的设计是特定任务、成本与上下文拆分的案例。

## 可运行 Lab

[本地原理实验](../../labs/mas-002/lab.py)

```bash
python3 labs/mas-002/lab.py
(cd labs/mas-002 && python3 test_lab.py)
```

离线算关键路径和模拟并发覆盖；无真实睡眠。核对冲突时缺失结果，再用独立产物合并。

## 追问链

**L1 (概念层)**：并行工具调用等于多 Agent？
→ 否。多个独立模型决策循环才是这里的多 Agent；并发 I/O 可以由一个应用调度。

**L2 (工程层)**：怎么拆强耦合修改任务？
→ 优先一个 writer，多个 reviewer 给建议；共享状态显式合并。

**L3 (验真层)**：对比结果怎么汇报？
→ 说明样本、固定变量、成功定义、单位成本及关键失败，不报选出的最佳一次。

## 常见踩坑

- 忽略交接耗时、协调 token 和失败分母。
- 并发改共享结果，无冲突检查。
- 每个子 Agent 各给无限预算。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 编排模式与优先采用简单方案；下文数字为教学假设。
- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — 不同编排方式与应用代码控制流程。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 手算两个查询并行和串行的临界开销。
- [ ] 能设计三个基线及一致的评估集。
- [ ] 运行 Lab 并说明结果不是框架性能。
