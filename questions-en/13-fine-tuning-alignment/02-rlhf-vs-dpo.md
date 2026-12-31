<!-- question-metadata
---
id: FTN-002
volume: Role track
chapter: Fine-tuning and alignment
tracks: [agent, application, platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-002/lab.py
asked_in_interviews: 0
source: questions/13-fine-tuning-alignment/02-rlhf-vs-dpo.md
---
-->

# Q2. How do RLHF and DPO differ?

`Role track` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/13-fine-tuning-alignment/02-rlhf-vs-dpo.md)

## 30-second answer

> Classical RLHF trains a reward model on preferences and then optimizes a policy through reinforcement learning, often with reference regularization. DPO constructs a loss directly from preference pairs and log probabilities relative to a reference, avoiding a separate learned reward model and online RL loop. The objectives are related under assumptions; training distribution, implementation and outcomes differ.

## Principle

For prompt x, chosen y_w, rejected y_l, policy π, fixed reference π_ref, β>0, DPO loss = -log σ(β[(log π(y_w|x)-log π_ref(y_w|x))-(log π(y_l|x)-log π_ref(y_l|x))]).

With relative log-ratio margin 0, loss=log 2≈0.693; margin 2 at β=1 gives ≈0.127; margin -2 gives ≈2.127. Optimization favors chosen relative to rejected, not necessarily an absolute probability increase in real multicandidate outputs, and not truth.

| Route | Data/operations |
|---|---|
| Classical RLHF | Preferences, reward model, rollouts, optimization and reference constraint |
| DPO | Static pairs, reference log probabilities, policy training |
| RL with verifiable reward | Program/environment scoring, exploration and reward/eval design |

Original DPO derives from a particular KL-regularized preference model, not all RL objectives. RLHF need not use PPO; RLVR is not identical to human feedback. Watch label noise, length bias, reward hacking, general capability and safety.

![How do RLHF and DPO differ?](../../assets/diagrams/en/ftn-002-preference.png)

[Editable source](../../assets/diagrams/en/ftn-002-preference.excalidraw)

## Runnable Lab

[Local exercise](../../labs/ftn-002/lab.py)

```bash
python3 labs/ftn-002/lab.py
(cd labs/ftn-002 && python3 test_lab.py)
```

Actual scalar two-choice DPO loss and gradient with fixed reference; not an LLM training result.

## Follow-ups

**L1 (concept)**：Does DPO need no reference?
→ Original DPO uses a reference policy; log probabilities may be precomputed. Variants differ.

**L2 (engineering)**：DPO or RL?
→ Consider trustworthy pairs versus verifiable environmental reward, exploration, compute and evaluation, not popularity.

**L3 (verification)**：How detect reward overoptimization?
→ Independent tasks, paraphrases, boundaries, safety and general-capability tests; training loss/reward alone is insufficient.

## Common pitfalls

- Claiming all RLHF and DPO objectives are identical.
- Equating preference scores with truth.
- Assuming larger β guarantees quality.

## Evidence and sources

- [Ouyang et al. — Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — InstructGPT training and preference evaluation.
- [Rafailov et al. — Direct Preference Optimization](https://arxiv.org/abs/2305.18290) — Preference loss with reference policy.

## Pass criteria

- [ ] Compute three losses and explain relative probability.
- [ ] Diagram reward model versus direct preference loss.
- [ ] Run scalar gradient exercise; distinguish it from LLM training.
