<!-- question-metadata
---
id: FTN-005
volume: Role track
chapter: Fine-tuning and alignment
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/13-fine-tuning-alignment/05-catastrophic-forgetting.md
---
-->

# Q5. What is catastrophic forgetting and how can it be mitigated?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/13-fine-tuning-alignment/05-catastrophic-forgetting.md)

## 30-second answer

> Catastrophic forgetting occurs when adaptation improves a new task but harms previous abilities. Updating shared weights or enabling an adapter may change old behavior; a frozen base does not ensure active-adapter performance is preserved. Mix representative data, bound learning rate/steps, regularize, isolate adapters and support rollback, all subject to evaluation.

## Principle

Suppose course classification rises from 70/100 to 90/100, general instructions fall from 95/100 to 82/100 and critical safety passes fall from 20/20 to 19/20. New task +20pp, general -13pp, one critical regression. Average may improve while release should fail. Predefine general and critical gates.

| Method | Tradeoff |
|---|---|
| Mixed representative old/domain data | May preserve old behavior but weaken target gain |
| Lower learning rate/steps | Less over-updating; may underfit |
| Regularization/reference constraint | Limit drift with extra cost |
| Separate adapters | Base recoverable; test active adapter regressions |
| Versioned release/rollback | Record data, base and adapter; keep recovery path |

Evaluate old-task distributions, not selected examples, including class and language slices. Fix training/test leakage first. Without actual user data/training, report only methodology and local fixtures.

## Follow-ups

**L1 (concept)**：Does LoRA eliminate forgetting?
→ No. Inactive frozen base is preserved; enabled adapter changes the function and merging can add error.

**L2 (engineering)**：What old-data mixing ratio works?
→ No universal ratio; compare target/general performance on dev, not held-out hyperparameter selection.

**L3 (verification)**：How decide release?
→ Use predeclared gates on target gain, general regression, critical failure, cost and rollback.

## Common pitfalls

- Reporting only the new training task.
- Hiding severe regressions in averages.
- Losing base/version records.

## Evidence and sources

- [Luo et al. — Catastrophic Forgetting](https://arxiv.org/abs/2308.08747) — Empirical continual fine-tuning results and sample scope.
- [Hu et al. — LoRA](https://arxiv.org/abs/2106.09685) — Low-rank update and paper experiments.

## Pass criteria

- [ ] Compute +20pp and -13pp.
- [ ] Design independent general/safety tests.
- [ ] Explain disabling adapter or rollback.
