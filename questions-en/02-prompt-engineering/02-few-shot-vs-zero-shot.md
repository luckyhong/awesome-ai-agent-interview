<!-- question-metadata
---
id: PRM-002
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/02-prompt-engineering/02-few-shot-vs-zero-shot.md
---
-->

# Q2. Few-shot versus zero-shot prompting: choosing useful examples

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/02-few-shot-vs-zero-shot.md)

## 30-second answer

> Zero-shot specifies task and rules; few-shot supplies examples that illustrate classification, format or boundaries. Establish a zero-shot baseline and add representative examples that address failures. More examples consume context, introduce bias or leak tests.

## Principle

For course queries classify catalog, progress or unknown. "What courses→catalog" and "how much completed→progress" omit refunds, mixed intents and ambiguity. Include positive, boundary, abstention and unclear inputs; use real ambiguity without personal data.

| Approach | Fit |
|---|---|
| Zero-shot | Clear/common task, low overhead |
| Few-shot | Examples clarify hard-to-describe distinctions |
| Structured output | Constrains shape, not label correctness; can coexist |

Compare zero, two and four examples. Group splits by source/template to prevent near-duplicate leakage. Additional 300 input tokens × 100k calls = 30M tokens; account for cost, caching conditions and budget. Evaluate per-class precision/recall, abstention and execution safety rather than cherry-picking.

## Follow-ups

**L1 (concept)**：Are three examples optimal?
→ No. Quality, coverage and ordering matter; use independent evaluation.

**L2 (engineering)**：Why might adding examples worsen accuracy?
→ Conflicting labels, class imbalance, duplicate leakage or longer context.

**L3 (verification)**：How prevent leakage?
→ Group by source, template and population. Select examples on dev, then evaluate a frozen held-out set.

## Common pitfalls

- Prompting with test examples.
- Showing only easy positives.
- Treating valid JSON as correct classification.

## Evidence and sources

- [Brown et al. — Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — In-context examples research.
- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — Prompting practice; verify on target model.

## Pass criteria

- [ ] Write four fictional examples including unknown.
- [ ] Estimate incremental tokens.
- [ ] Design grouped splits and fair evaluation.
