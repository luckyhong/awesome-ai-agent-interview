<!-- question-metadata
---
id: LLM-002
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-002/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/02-sampling-parameters.md
---
-->

# Q2. Temperature, top-p and top-k: what do sampling parameters do?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/02-sampling-parameters.md)

## 30-second answer

> Model logits become next-token choices through sampling. Temperature scales logits: lower sharpens, higher flattens. Top-k keeps k highest-probability tokens; top-p retains the smallest sorted prefix reaching cumulative p, then renormalizes. Neither is an accuracy knob; low temperature can reproduce a false answer.

## Principle

For probabilities [0.5,0.3,0.15,0.05], top-k=2 renormalizes to [0.625,0.375]. Top-p=0.9 needs the first three (mass 0.95), yielding approximately [0.526,0.316,0.158]. Temperature acts on logits: p_i=exp(z_i/T)/Σexp(z_j/T). T=0 is not a valid divisor; APIs commonly implement greedy or a documented alternative.

Processor order and supported controls vary; pin model/interface. Greedy and fixed seeds do not guarantee reproducibility across batching, tools or model changes. Evaluate structured output, tool choice, correctness and cost on fixed tasks; permission cannot rely on sampling.

## Runnable Lab

[Local exercise](../../labs/llm-002/lab.py)

```bash
python3 labs/llm-002/lab.py
(cd labs/llm-002 && python3 test_lab.py)
```

Numerical softmax, entropy and candidate-pool model using fixed logits; not a real model evaluation.

## Follow-ups

**L1 (concept)**：Does top-p 0.9 randomly discard 10% of tokens?
→ No. Sort and keep the shortest cumulative prefix, then renormalize.

**L2 (engineering)**：Low temperature or strict schema for structured output?
→ Temperature may reduce variation; schema constrains structure, business and authorization checks remain independent. Check API support.

**L3 (verification)**：How select parameters?
→ Control model, data, prompt and tools; vary one parameter and report repeated score distribution and cost.

## Common pitfalls

- Dividing by T=0.
- Claiming lower temperature guarantees correctness.
- Changing multiple parameters and attributing gain to one.

## Evidence and sources

- [Holtzman et al. — Neural Text Degeneration](https://arxiv.org/abs/1904.09751) — Nucleus sampling.
- [Transformers generation utilities](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/utils.py) — Processor implementation; pin revision.

## Pass criteria

- [ ] Calculate top-k and top-p.
- [ ] Run temperature and invalid-input cases.
- [ ] Distinguish reproducibility from correctness.
