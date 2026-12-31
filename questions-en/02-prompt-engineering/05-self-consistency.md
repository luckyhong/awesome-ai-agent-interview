<!-- question-metadata
---
id: PRM-005
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/prm-005/lab.py
asked_in_interviews: 0
source: questions/02-prompt-engineering/05-self-consistency.md
---
-->

# Q5. What is self-consistency, and when does voting help?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/05-self-consistency.md)

## 30-second answer

> Self-consistency aggregates matching answers from multiple samples; the original work voted over final answers from diverse reasoning paths. It helps when correct answers converge but correlated errors may dominate. Votes are signals, not verification. Ties or no majority should be explicit uncertainty.

## Principle

Five answers [42,41,42,7,42] give 42 three of five; if gold is 42, voting recovers random errors. [41,41,42,41,41] gives four of five for wrong 41. Shared evidence, model and prompt cause correlations.

Assume three independent binary trials with p(correct)=0.7 and majority correctness determines task success. Probability = C(3,2)×0.7²×0.3+0.7³=0.784. This does not apply to correlated failures, open answers or unverified voting. Normalize comparable final answers and account for invalid/refused samples; do not force diverse outputs into one attractive answer.

Use independent calculators for computation and evidence checks for Q&A. Never authorize risky actions by vote.

## Runnable Lab

[Local exercise](../../labs/prm-005/lab.py)

```bash
python3 labs/prm-005/lab.py
(cd labs/prm-005 && python3 test_lab.py)
```

Fixed candidate votes, no model. Absolute majority, ties, empty samples and systematic-error counterexample.

## Follow-ups

**L1 (concept)**：Does self-consistency require high temperature?
→ Diversity is useful, high temperature is not mandatory; evaluate on target model.

**L2 (engineering)**：Two of five support one answer. Choose it?
→ That is plurality, not absolute majority. Return uncertainty or verify under explicit aggregation rules.

**L3 (verification)**：How assess cost-benefit?
→ Same dataset, compare one, three/five samples plus independent verification; report accuracy and cost including failures.

## Common pitfalls

- Resolving ties by arbitrary first choice.
- Equating agreement with calibrated confidence.
- Assuming repeated outputs are independent.

## Evidence and sources

- [Wang et al. — Self-Consistency](https://arxiv.org/abs/2203.11171) — Original aggregation method; gains are task-specific.

## Pass criteria

- [ ] Compute 0.784 and explain independence.
- [ ] Run majority, tie and systematic-error cases.
- [ ] Explain why approval never comes from votes.
