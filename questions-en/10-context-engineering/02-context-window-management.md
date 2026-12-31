<!-- question-metadata
---
id: CTX-002
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/10-context-engineering/02-context-window-management.md
---
-->

# Q2. How do you manage context as an agent runs many steps?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/02-context-window-management.md](../../questions/10-context-engineering/02-context-window-management.md)

Frequently asked in China: high · What should survive compaction?

## 30-second answer

> Calculate the usable input budget after reserving output and necessary space. Preserve governing constraints, pending operations and tool-call/result relationships. Externalize large results, retrieve relevant history, and trim or summarize low-value text. Summaries are lossy, not a state store. If the budget is exhausted, stop or select required information rather than truncating arbitrarily.

## Principle

![CTX-002 — principle diagram](../../assets/diagrams/en/ctx-002-compression.png)

Editable source: [ctx-002-compression.excalidraw](../../assets/diagrams/en/ctx-002-compression.excalidraw)

Assume a 128,000-token window, with 25,000 reserved for configuration, tools, evidence and output, and 3,400 added per step. At step 31 the occupancy is 130,400, exceeding the limit. These are teaching assumptions, not a model specification.

| Operation | When to use |
|---|---|
| Trim | History no longer needed and covered by current state |
| Externalize results | Durable references with access checks and lookup |
| Summarize | Preserve essential older semantics; test that constraints survive |
| Split or stop | Required inputs themselves do not fit |

Keep tool requests and receipts together; pending writes need exact arguments. Summaries can go stale, so retain versioned source links. Externalization adds storage, retrieval and lifecycle costs. Measure actual input tokens using the appropriate counter before tuning.

## Runnable Lab

[Mechanism exercise: labs/ctx-002](../../labs/ctx-002/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/ctx-002/lab.py
(cd labs/ctx-002 && python3 test_lab.py)
```

Fixed token assumptions over 40 steps. Predict naive, sliding and externalized occupancy. Externalized tool results are recoverable references, not raw results still in context.

## Follow-ups

**L1 (concept)**: Can 128K all be input?
→ Reserve output and honor endpoint limits.

**L2 (engineering)**: What if compaction drops pending approval?
→ Persist exact operation and approval state; a summary is not authorization.

**L3 (verification)**: How measure?
→ Compare actual input, peak, overflow, fetch latency and constraint retention on fixed tasks.

## Common pitfalls

- No output reserve.
- Treating a summary as approval.
- Confusing recoverable storage with active context.

## Evidence and sources

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context organization, just-in-time retrieval and compaction.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; wording is paraphrased.

## Pass criteria

- [ ] Derive overflow at step 31.
- [ ] Run the lab and distinguish in-context from externally retained data.
- [ ] Design a lost-constraint regression.
