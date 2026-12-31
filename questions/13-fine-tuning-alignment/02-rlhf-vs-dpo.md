<!-- question-metadata
---
id: FTN-002
volume: 分轨卷
chapter: 微调与对齐
tracks: [agent, 应用, 平台]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-002/lab.py
asked_in_interviews: 0
---
-->

# Q2. RLHF 和 DPO 分别是什么，有什么区别？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` agent / 应用 / 平台 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/13-fine-tuning-alignment/02-rlhf-vs-dpo.md)

## 30 秒速答

> 经典 RLHF 用偏好对训练奖励模型，再以强化学习优化策略并约束偏离参考策略。DPO 直接从偏好对和参考模型的相对 log probability 构造损失，不需要单独训练奖励模型或在线 RL 循环。两者目标有关联但训练分布、实现和效果不同。

## 原理图解

设 prompt x、偏好回答 y_w 与 y_l，策略 π、冻结参考 π_ref，β>0。DPO loss 为 -log σ(β[(log π(y_w|x)-log π_ref(y_w|x))-(log π(y_l|x)-log π_ref(y_l|x))])。

若策略相对参考的偏好 log-ratio 差为 0，loss=log 2≈0.693；差为 2、β=1 时 loss≈0.127。差为 -2 则 loss≈2.127。训练目标倾向增加 chosen 相对 rejected 的优势，不保证某个绝对概率一定增加，也不直接保证真实正确。

| 路线 | 数据与成本 |
|---|---|
| 经典 RLHF | 偏好、奖励模型、策略 rollout、优化和参考约束 |
| DPO | 静态偏好对、参考模型 log probability、训练策略 |
| 可验证奖励 RL | 程序或环境评分，仍需奖励设计、探索、评估 |

DPO 从特定 KL 正则化偏好模型的推导出发，并非所有 RL 优化的等价替代。RLHF 不一定使用 PPO，RLVR 不等同人工反馈。观察标签噪声、长度偏差、reward hacking、通用能力和安全退化。

![Q2. RLHF 和 DPO 分别是什么，有什么区别？](../../assets/diagrams/ftn-002-preference.png)

[可编辑源文件](../../assets/diagrams/ftn-002-preference.excalidraw)

## 可运行 Lab

[本地实验](../../labs/ftn-002/lab.py)

```bash
python3 labs/ftn-002/lab.py
(cd labs/ftn-002 && python3 test_lab.py)
```

真正计算二选一标量策略的 DPO loss 和梯度，固定参考；不是训练 LLM，不证明实际微调效果。

## 追问链

**L1 (概念层)**：DPO 完全不需要参考模型吗？
→ 原始 DPO 需要参考策略（可预计算 log probabilities）；其他变体不同。

**L2 (工程层)**：选择 DPO 还是 RL？
→ 看数据是可靠偏好对还是可核验环境奖励、探索需求、算力与实际评估；不能只按流行度。

**L3 (验真层)**：怎么验证优化不是迎合奖励？
→ 独立任务、改写、边界、安全与通用能力评估；不要只报训练 loss 或奖励分。

## 常见踩坑

- 宣称所有 RLHF 与 DPO 优化目标完全相同。
- 把训练偏好分数当真实性。
- 假设 β 越大质量越好。

## 证据与来源

- [Ouyang et al. — Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — InstructGPT 的训练和人类偏好评估。
- [Rafailov et al. — Direct Preference Optimization](https://arxiv.org/abs/2305.18290) — 固定参考策略下的偏好损失。

## 过关标准（掌握门禁）

- [ ] 计算三个 loss 并解释相对概率。
- [ ] 用图比较 reward model 与直接偏好损失。
- [ ] 运行数值梯度实验，说明不是真实 LLM 微调。
