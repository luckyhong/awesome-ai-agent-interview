<!-- question-metadata
---
id: LLM-006
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：24 位作者 / 28 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/01-llm-fundamentals/06-hallucination.md
---
-->

# Q6. Why do language models hallucinate and how can we reduce it?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/06-hallucination.md)

China interview survey: medium · See sample scope in source notes.

## 30-second answer

> Hallucination is output inconsistent with verifiable facts or provided evidence. Next-token prediction and preference objectives are not fact verification; missing evidence, bad retrieval, stale knowledge and incentives to guess contribute. Reduce errors with trusted sources, calibrated abstention, tool verification and independent evaluation, not low temperature alone.

## Principle

If a course policy specifies completion but not grade, "80 or above" is unsupported even if plausible. An existing citation ID does not prove support. Distinguish factual falsehood from unfaithfulness to source; faithful output may still be false if the source is outdated.

| Cause | Response |
|---|---|
| Necessary evidence missing | Abstain/clarify or retrieve more |
| Stale/conflicting source | Verify authority, version and validity |
| Distorted summary | Check necessary fields and support in original |
| Tool reports success | Verify actual receipt/state |
| Confident systematic error | Independent gold label, not voting or low temperature |

Eval should include answerable, unanswerable, conflict, cross-tenant and updates. Report correct-answer coverage, unsupported statements, appropriate abstention and critical authorization failures; refusing everything should not win a single-error metric.

## Follow-ups

**L1 (concept)**：Does RAG eliminate hallucination?
→ No. Retrieval may miss evidence or return irrelevant/stale data; generation may misinterpret it.

**L2 (engineering)**：Why can a real citation accompany a false answer?
→ Existence is not support; inspect the cited passage and revision.

**L3 (verification)**：How evaluate low temperature?
→ Hold prompts/evidence fixed, repeat and compare to verified gold labels, not consistency alone.

## Common pitfalls

- Confidence as truth.
- Citation existence as sufficient evidence.
- Scoring all refusals as high quality.

## Evidence and sources

- [Kalai et al. — Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664) — Research on incentives to guess.
- [Ji et al. — Survey of Hallucination](https://arxiv.org/abs/2202.03629) — Taxonomy and metrics.
- [China interview survey](../../interviews/china-hot/SOURCES.md); not reports submitted here.

## Pass criteria

- [ ] Give an example faithful to a false source.
- [ ] Design answerable, missing and conflicting evidence cases.
- [ ] Explain independent reliability gates.
