<!-- question-metadata
---
id: LLM-001
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-001/lab.py
asked_in_interviews: 0
---
-->

# Q1. Transformer 的自注意力机制（Self-Attention）是怎么工作的？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/01-self-attention-mechanism.md)

## 30 秒速答

> 自注意力让每个位置根据 Query 与其他可见位置的 Key 算相关性，再对 Value 加权求和。缩放、softmax 和 mask 控制权重；多头学习多套投影。生成式模型通常用因果 mask，当前 token 不能看到未来。训练时多个位置可并行，但生成仍逐 token 依赖。

## 原理图解

把 Q 当查询、K 当匹配标签、V 当待汇聚内容，只是直觉类比。它们实际上由输入向量和学习得到的矩阵投影出来。

$$
A = \operatorname{softmax}(QK^T/\sqrt{d_k}+M)V
$$

单头例：Q=[1,0]，两个 K=[1,0]、[0,1]，V=[2,0]、[0,4]，d_k=2。分数约 [0.707,0]，softmax 权重约 [0.670,0.330]，输出约 [1.340,1.321]。若 mask 禁止第二位置，权重 [1,0]，输出 [2,0]。这里权重不能直接当语言模型解释或因果证据。

长度 n 的标准稠密注意力有 n×n 分数，计算约 O(n²d)，具体内存取决于实现（FlashAttention 等可减少中间存储，不消除所有二次计算）。多头 MHA 有多套 Q/K/V；GQA 让若干 Query 头共享 KV 头，MQA 只用一个 KV 头，降低 KV 缓存，实际质量/速度需测试。

![Q1. Transformer 的自注意力机制（Self-Attention）是怎么工作的？](../../assets/diagrams/llm-001-attention.png)

[可编辑源文件](../../assets/diagrams/llm-001-attention.excalidraw)

## 可运行 Lab

[本地实验](../../labs/llm-001/lab.py)

```bash
python3 labs/llm-001/lab.py
(cd labs/llm-001 && python3 test_lab.py)
```

标准库真实数值点积、缩放、softmax 与加权和，不训练 Transformer。

## 追问链

**L1 (概念层)**：Q、K、V 是手工写的吗？
→ 不是，通常是由隐藏状态经过可训练线性投影得到。

**L2 (工程层)**：为什么除以根号 d_k？
→ 在常见独立方差假设下限制点积分数随维度变大，避免 softmax 过于饱和。

**L3 (验真层)**：怎么验证理解？
→ 手算带 mask 的输出，再运行小向量实验；解释并行训练与逐步生成不同。

## 常见踩坑

- 解码模型允许查看未来 token。
- 把 attention 权重当可靠解释。
- 把 GQA 等同于减少所有计算四倍。

## 证据与来源

- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762) — 缩放点积、多头与 mask。
- [Ainslie et al. — GQA](https://arxiv.org/abs/2305.13245) — 共享 KV 头的设计与验证。

## 过关标准（掌握门禁）

- [ ] 写出公式并解释每一项。
- [ ] 手算两位置权重和 mask 后输出。
- [ ] 区分 MHA、GQA、MQA 的 KV 头。
