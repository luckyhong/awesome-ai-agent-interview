<!-- question-metadata
---
id: LLM-005
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/01-llm-fundamentals/05-pretrain-sft-alignment.md
---
-->

# Q5. What do pretraining, supervised fine-tuning and alignment do?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/05-pretrain-sft-alignment.md)

## 30-second answer

> A typical autoregressive model pretrains to learn language/task structure, uses supervised examples to learn instruction following, and optimizes behavior with preferences or verifiable rewards. Stages can interleave; not every model follows one fixed sequence. Knowledge, instruction following and target behavior differ; none guarantees truth or safety.

## Principle

| Stage | Signal | Example |
|---|---|---|
| Pretrain | Prediction loss over large corpus (typically next token for decoder) | Syntax, statistical associations, knowledge and reasoning patterns |
| SFT | Supervised instruction/target answer loss | Follow course-summary format and abstain |
| Preference/RL | Response comparisons or programmatic rewards | Favor grounded, appropriate, rule-satisfying output |

InstructGPT is one recipe. DPO directly uses preference pairs; RL may use programmatic rewards instead of individually labeled human feedback. Training signals are proxies, not complete truth or values. Applications generally do not pretrain; retrieval, prompts, validation and selective fine-tuning may suffice.

New term course policies call for source updates/versioning, not necessarily retraining. Unstable fields first suggest structured outputs. Consider fine-tuning for persistent high-volume behavior or domain terminology only after evaluation. Training-set performance is not generalization.

![What do pretraining, supervised fine-tuning and alignment do?](../../assets/diagrams/en/llm-005-training.png)

[Editable source](../../assets/diagrams/en/llm-005-training.excalidraw)

## Follow-ups

**L1 (concept)**：Why SFT after pretraining?
→ Predicting text is not the same as following tasks; SFT supplies desired behavior examples.

**L2 (engineering)**：Does RLHF correct every fact?
→ No. Preference signals may favor fluency rather than truth; verify factual and safety criteria independently.

**L3 (verification)**：How measure improvements?
→ Run independent task, general-capability and critical denial cases across base, SFT and preference model; track data provenance.

## Common pitfalls

- Assuming a universal one-pass three-stage pipeline.
- Equating preference scores with truth.
- Training on the test set and reporting its score.

## Evidence and sources

- [Ouyang et al. — Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — InstructGPT training and preference evaluation.
- [Rafailov et al. — Direct Preference Optimization](https://arxiv.org/abs/2305.18290) — Preference loss with reference policy.

## Pass criteria

- [ ] Explain all three signals with one course task.
- [ ] Separate missing behavior from missing evidence.
- [ ] Define an independent metric per stage.
