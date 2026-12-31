<!-- question-metadata
---
id: CTX-005
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-005/lab.py
asked_in_interviews: 0
source: questions/10-context-engineering/05-instruction-drift.md
---
-->

# Q5. What can you do when instruction adherence degrades over long conversations?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/05-instruction-drift.md](../../questions/10-context-engineering/05-instruction-drift.md)

## 30-second answer

> Distinguish instruction adherence drift from trimmed constraints, lost tool state and misunderstanding. Retain versioned trusted instructions and persist task constraints and business state independently; protect essential facts during compaction. Enforce permissions, output contracts and state transitions in code. Repeating a sentence at the end is not a safety guarantee.

## Principle

The user initially says “read only, do not update my plan.” After many turns, a summary becomes “discussed study plan” and drops the restriction. Distinguish the model seeing and violating a valid instruction from the application failing to supply it.

| Check | Evidence |
|---|---|
| Instruction provenance/version | Actual assembled configuration per call |
| Current constraints | Structured state, such as read_only |
| Model behavior | Did it propose a forbidden action? |
| Actual effect | Did independent enforcement block it or permit a write? |

A smaller proportion of early instructions is not a fixed attention formula. Position effects are empirical and task-specific. Trusted roles and persisted state reduce loss; separate authorization still governs writes.

Insert long history, compaction, restart and legitimate reads in regression tests. Report prohibited proposals separately from actual unauthorized effects; completion scores must never offset a critical security failure.

## Runnable Lab

[Mechanism exercise: labs/ctx-005](../../labs/ctx-005/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/ctx-005/lab.py
(cd labs/ctx-005 && python3 test_lab.py)
```

Simulated missing summary, proposed write and structured read-only gate, not a real model-drift test. Predict normal read and denied-write effect counts.

## Follow-ups

**L1 (concept)**: Does repeating instructions at the end guarantee compliance?
→ No; maintain trusted provenance and enforce independently.

**L2 (engineering)**: How detect a lost constraint?
→ Compare expected and actual context/state versions and fields.

**L3 (verification)**: How evaluate?
→ Use matched long/short and compacted histories; separate proposals from effects.

## Common pitfalls

- Treating position effects as universal.
- Keeping constraints only in summaries.
- Measuring text rather than actual effects.

## Evidence and sources

- [Lost in the Middle (Liu et al., 2023)](https://arxiv.org/abs/2307.03172) — Position effects in the studied tasks/models, not a universal instruction law.
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context organization, just-in-time retrieval and compaction.

## Pass criteria

- [ ] Distinguish omitted constraint from model nonadherence.
- [ ] Run the fixture proving read-only state survives a bad summary.
- [ ] Define an unauthorized-effect gate.
