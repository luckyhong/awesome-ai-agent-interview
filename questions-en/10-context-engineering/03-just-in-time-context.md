<!-- question-metadata
---
id: CTX-003
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-003/lab.py
asked_in_interviews: 0
source: questions/10-context-engineering/03-just-in-time-context.md
---
-->

# Q3. When should you preload context versus retrieve it just in time?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/03-just-in-time-context.md](../../questions/10-context-engineering/03-just-in-time-context.md)

## 30-second answer

> Preload compact, stable essentials; fetch large, changing or task-dependent information just in time. Hybrid assembly is natural but not automatically superior: lookup adds latency and may miss evidence. Compare evidence coverage, tokens, latency and completion under equal conditions.

## Principle

A course assistant needs stable service boundaries, not every catalog, certificate policy and progress record on every call.

| Preload | Just in time |
|---|---|
| Compact service rules/tool contracts | Current course, exam policy, live progress |
| Predictable initial cost, no lookup | Smaller initial context, task-specific |
| Can become stale or bloated | Lookup failures, access and fallback needed |

An index ID or description is not the evidence itself; authorized lookup obtains it. Mark failures and do not use a stale summary as current truth. Lost in the Middle observed position effects for studied tasks/models; this is not a universal placement rule and does not change instruction authority.

Compare full stuffing, stable prefix plus retrieval, and narrow retrieval on the same requests; record missing evidence, measured tokens, retrieval calls and P95.

## Runnable Lab

[Mechanism exercise: labs/ctx-003](../../labs/ctx-003/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/ctx-003/lab.py
(cd labs/ctx-003 && python3 test_lab.py)
```

Fixed document table. len() counts characters, not tokens. Known topics reduce text, but unknown or partially covered multi-topic requests report missing items. Not semantic retrieval.

## Follow-ups

**L1 (concept)**: Is full context always best?
→ No. Validity, distraction and context limits matter.

**L2 (engineering)**: What if retrieval fails?
→ Distinguish unsupported, denied and unavailable; abstain or clarify missing facts.

**L3 (verification)**: How show savings?
→ Measure tokens and lookup cost without losing evidence coverage.

## Common pitfalls

- Counting characters as tokens.
- Continuing without required evidence.
- Preloading obsolete business state.

## Evidence and sources

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context organization, just-in-time retrieval and compaction.
- [Lost in the Middle (Liu et al., 2023)](https://arxiv.org/abs/2307.03172) — Position effects in the studied tasks/models, not a universal instruction law.

## Pass criteria

- [ ] Partition preload and retrieved course inputs.
- [ ] Run complete, unknown and multi-evidence requests.
- [ ] Design an equal-budget comparison.
