<!-- question-metadata
---
id: PRM-006
volume: 地基卷
chapter: Prompt 工程
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/prm-006/lab.py
asked_in_interviews: 0
---
-->

# Q6. Prompt 效果不稳定，你会怎么系统性地调优？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/02-prompt-engineering/06-prompt-iteration-workflow.md)

## 30 秒速答

> 把 Prompt 当版本化工程产物：定义真实任务成功和关键失败，建立分组的开发与保留测试集，固定基线，分类失败，一次改清一个假设，评估回归、成本及安全，达门槛才发布。避免让不断调参的测试集变成训练数据。

## 原理图解

例：课程分类基线 100 题正确 85。候选版本正确 90，但在未授权用户输入上多出一次不该执行的动作。总体准确率提高 5 个百分点，不代表可以上线；实际副作用门禁必须拒绝。再检查错误是否来自知识缺失、证据、路由、schema、权限或模型能力，不是什么都归结为提示词。

| 数据 | 角色 |
|---|---|
| 训练/示例 | 用来编提示、训练或调整 |
| 开发 | 比较候选版本并归因 |
| 保留测试 | 冻结后只做独立验收 |
| 线上监控 | 观察漂移与新失败，脱敏回流到下一轮开发 |

每次记录模型、提示 hash、工具/schema 版本、采样配置、输入集版本与成本。固定随机和环境只能减少变量，不能证明完全确定。小样本波动大，报告分母、错误类别与重复运行。关键失败单独门禁，不用平均分掩盖。

![Q6. Prompt 效果不稳定，你会怎么系统性地调优？](../../assets/diagrams/prm-006-evaluation.png)

[可编辑源文件](../../assets/diagrams/prm-006-evaluation.excalidraw)

## 可运行 Lab

[本地实验](../../labs/prm-006/lab.py)

```bash
python3 labs/prm-006/lab.py
(cd labs/prm-006 && python3 test_lab.py)
```

固定虚构结果评估两个候选，按开发/保留分组，门禁基于独立标签。不是实际模型评测。

## 追问链

**L1 (概念层)**：每次改一个字才科学吗？
→ 不是。一次检验一个可解释假设，可能需多行一致变更；版本明确、变量可控。

**L2 (工程层)**：候选提高总体准确率但新出现关键错误怎么办？
→ 阻断发布，定位失败并补测试；不能以平均提升覆盖权限或副作用错误。

**L3 (验真层)**：什么时候更新测试集？
→ 从新失败构建下一轮开发/保留集，防重复和污染；冻结已承诺的验收集。

## 常见踩坑

- 只手测两个顺眼的例子。
- 用同一保留集反复挑版本。
- 把所有错误归为 Prompt。

## 证据与来源

- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — 提示工程方法，实际以目标模型评测为准。
- [OpenAI — Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) — 推理模型提示建议，避免依赖显式思维链。

## 过关标准（掌握门禁）

- [ ] 写一份基线、候选、关键门禁的评估表。
- [ ] 计算 5 个百分点提升但拒绝发布的例子。
- [ ] 运行固定评估夹具，解释与真实模型评测的差别。
