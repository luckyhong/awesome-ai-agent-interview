<!-- question-metadata
---
id: LLM-001
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-001/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/01-self-attention-mechanism.md
---
-->

# Q1. How does Transformer self-attention work?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/01-self-attention-mechanism.md)

## 30-second answer

> Self-attention scores visible keys against each position’s query, then forms a weighted sum of values. Scaling, softmax and masks govern weights; multiple heads learn different projections. Autoregressive decoders normally use a causal mask: no future positions. Training can parallelize positions, while generation remains sequential.

## Principle

Query as lookup, key as matching label and value as content is an analogy; all are projections of input representations.

$$
A = \operatorname{softmax}(QK^T/\sqrt{d_k}+M)V
$$

For Q=[1,0], K=[1,0],[0,1], V=[2,0],[0,4], d_k=2: scores ≈[0.707,0], weights ≈[0.670,0.330], output ≈[1.340,1.321]. Mask the second position and weights become [1,0], output [2,0]. Attention weights are not a causal explanation.

Dense attention over n tokens has n×n scores and roughly O(n²d) computation. Memory depends on implementation; optimized kernels reduce intermediate storage, not all quadratic work. MHA uses multiple projections; GQA shares KV heads among query groups, MQA uses one KV head. Measure quality and performance rather than inferring them from cache savings.

![How does Transformer self-attention work?](../../assets/diagrams/en/llm-001-attention.png)

[Editable source](../../assets/diagrams/en/llm-001-attention.excalidraw)

## Runnable Lab

[Local exercise](../../labs/llm-001/lab.py)

```bash
python3 labs/llm-001/lab.py
(cd labs/llm-001 && python3 test_lab.py)
```

Actual standard-library dot products, scaling, softmax and weighted sum; no Transformer training.

## Follow-ups

**L1 (concept)**：Are Q, K, V manually written?
→ No, typically learned linear projections of hidden states.

**L2 (engineering)**：Why divide by square root of d_k?
→ Under common independent-variance assumptions it limits dot-product growth and softmax saturation.

**L3 (verification)**：How verify understanding?
→ Calculate masked weights/outputs then run the vector exercise; distinguish training parallelism from sequential generation.

## Common pitfalls

- Allowing future tokens in a causal decoder.
- Treating attention weights as reliable attribution.
- Assuming GQA divides every computation by four.

## Evidence and sources

- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Scaled dot-product attention, heads and masks.
- [Ainslie et al. — GQA](https://arxiv.org/abs/2305.13245) — Grouped KV heads and experiments.

## Pass criteria

- [ ] Write the formula and explain its terms.
- [ ] Calculate two-position weights and masked output.
- [ ] Distinguish MHA, GQA and MQA by KV heads.
