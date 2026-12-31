<!-- question-metadata
---
id: TRN-004
volume: 转型卷
chapter: 转型卷
tracks: [agent, 应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q4. 测试如何转向 Agent 评估？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/04-qa-to-eval.md)

## 30 秒速答

> 测试的核心资产是场景设计、复现和回归；Eval 需要再补统计、模型输出的判分与工程实现。先把任务成功和安全条件写成可执行断言；主观质量再用人工和校准过的模型裁判，不只看平均分。

## 原理图解

从固定的 20 条合成支持任务开始，包含正常、资料缺失、越权和工具失败。对正常题检查答案依据，对越权题检查实际拒绝且无副作用。冻结标签和版本；同一模型多次跑时按任务聚合，不把重复采样充作独立用户。

pass@k 衡量 k 次至少一次成功，pass^k 衡量 k 次全成功（估计方法和独立性假设要注明）。主观裁判先由人工双标校准，报告分歧和关键错误。测试人员若还不会写代码，就从 Python 字典、断言和 JSONL 开始。

## 追问链

**L1（概念）**：为何不能只用模型裁判？
→ 可能有位置、长度等偏差且遗漏真实状态。

**L2（工程）**：如何做回归？
→ 版本固定、相同任务、保留逐条差异。

**L3（验真）**：怎样验证你的评测器？
→ 塞一个文笔好但越权的假答案，关键断言必须失败。

## 常见踩坑

- 用同一个模型评分就当真值
- 只测成功案例
- 以总体均值掩盖关键错误。

## 证据与来源

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [LLM-as-a-Judge paper](https://arxiv.org/abs/2306.05685)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

从 [Agent 评估](../11-evaluation-observability/01-how-to-evaluate-agents.md) 开始，写一个可复跑的评估脚本，报告分母、类别和两类误判。
