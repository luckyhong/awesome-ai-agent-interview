<!-- question-metadata
---
id: MAS-003
volume: 分轨卷
chapter: 多智能体协作系统
tracks: [agent, 应用]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
lab: labs/mas-003/lab.py
---
-->

# Q3. 多智能体系统常见的失败模式有哪些？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/06-multi-agent-systems/03-common-failure-modes.md)

## 30 秒速答

> 多 Agent 常见故障是错误事实传递、交接丢约束、任务重复或漏做、循环或无法收敛。治理靠可验证证据、结构化任务、独立权限、可追踪状态与有界调度，不是增加一个会说“同意”的审查 Agent。

## 原理图解

课程助手把一份旧政策交给报告 Agent；后者写得很流畅，主管又判通过。所有 Agent 都信了同一份过时证据，一致并不意味着正确。

| 故障 | 可观察信号 | 处理 |
|---|---|---|
| 事实漂移 | 证据 ID/版本与可信源不符 | 回源核对、拒绝过期 |
| 约束丢失 | 必填字段缺失 | 停止并补齐，权限来自独立状态 |
| 重复/漏做 | 必要任务无产物或重复 ID | 分派登记、唯一任务 ID、幂等聚合 |
| 不收敛 | 同一状态重复、超预算 | 停止、交接、输出已验证部分 |

交接可以压缩叙述，不能压缩权限。预算、授权、租户等由可信运行时持有；模型文本只能作为提议。实证研究 MAST 描述了多 Agent 的失败类别，文中样本不能代表你的生产错误率。把防线转成固定反例才有价值。

![Q3. 多智能体系统常见的失败模式有哪些？](../../assets/diagrams/mas-003-failure-spread.png)

[可编辑源文件](../../assets/diagrams/mas-003-failure-spread.excalidraw)

## 可运行 Lab

[本地原理实验](../../labs/mas-003/lab.py)

```bash
python3 labs/mas-003/lab.py
(cd labs/mas-003 && python3 test_lab.py)
```

固定虚构政策与预算，演示旧事实拒绝、缺字段停止和正常情况下只产出提议，不进行实际订单。

## 追问链

**L1 (概念层)**：多一个审查 Agent 能消除错误吗？
→ 不能。共享错误来源和相关偏差会留下相同错误。

**L2 (工程层)**：约束在摘要里丢了怎么办？
→ 缺约束即阻断；按独立可信状态恢复，不猜默认授权。

**L3 (验真层)**：怎么定位误差传播？
→ 以任务 ID 关联分派、证据版本、产物和验证决定；找最早偏离并做故障注入回归。

## 常见踩坑

- 只记录最后的回答。
- 缺预算时变成默认允许。
- 把投票一致性当金标准。

## 证据与来源

- [Cemri et al. — Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) — 研究分类与样本边界。
- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 编排模式与优先采用简单方案；下文数字为教学假设。

## 过关标准（掌握门禁）

- [ ] 画错误传播链并标出独立验证点。
- [ ] 运行正常、旧证据、丢约束三种反例。
- [ ] 设计一个重复产物或遗漏任务的监控指标。
