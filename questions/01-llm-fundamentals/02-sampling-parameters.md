<!-- question-metadata
---
id: LLM-002
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-002/lab.py
asked_in_interviews: 0
---
-->

# Q2. Temperature、Top-p、Top-k 这些采样参数分别是什么，怎么调？

`地基卷` · `难度` ⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/02-sampling-parameters.md)

## 30 秒速答

> 模型输出 logits，采样把它变成下一 token 的选择。Temperature 缩放 logits，低温更集中、高温更平；Top-k 保留概率最大的 k 个，Top-p 取概率累积达到 p 的最小前缀，再归一化。它们不是准确率开关，低温也会稳定答错。

## 原理图解

设概率 [0.5,0.3,0.15,0.05]，top-k=2 保留前两个并归一为 [0.625,0.375]；top-p=0.9 必须取前三个（累积 0.95），归一约 [0.526,0.316,0.158]。两种截断机制不同。温度作用于 logits：p_i=exp(z_i/T)/Σexp(z_j/T)。T=0 不可直接代入公式，通常由 API 实现 greedy 或另行定义。

不同推理库处理器顺序与支持参数可能不同，锁定模型与接口版本。贪心与固定 seed 也不保证端到端完全可复现，尤其有批处理、外部工具或模型版本变化。Agent 应用先用固定任务集评估参数对结构、工具选择、正确率、成本的影响；权限校验不能依赖采样。

## 可运行 Lab

[本地实验](../../labs/llm-002/lab.py)

```bash
python3 labs/llm-002/lab.py
(cd labs/llm-002 && python3 test_lab.py)
```

真实数值 softmax、熵及候选池计算；固定 logits，不调用或评测真实模型。

## 追问链

**L1 (概念层)**：Top-p 0.9 是随机丢掉 10% token 吗？
→ 不是。按概率排序取最小累积集合，再归一化。

**L2 (工程层)**：结构化输出该设低温还是 strict schema？
→ 低温可能减少变化；schema 约束格式，业务与权限独立核验；具体参数看接口支持。

**L3 (验真层)**：怎样选参数？
→ 固定模型、样本、提示与工具，分别控制参数；多次运行报告得分分布和成本。

## 常见踩坑

- 直接把 T=0 代入除法。
- 说低温必然更正确。
- 同时改多个参数却归因给一个。

## 证据与来源

- [Holtzman et al. — Neural Text Degeneration](https://arxiv.org/abs/1904.09751) — 核采样。
- [Transformers generation utilities](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/utils.py) — 处理器实现，版本需锁定。

## 过关标准（掌握门禁）

- [ ] 手算 Top-k 和 Top-p 概率。
- [ ] 运行不同温度及非法输入实验。
- [ ] 解释可复现与正确性的区别。
