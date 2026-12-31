<!-- question-metadata
---
id: MAS-003
volume: Role track
chapter: Multi-agent systems
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
lab: labs/mas-003/lab.py
source: questions/06-multi-agent-systems/03-common-failure-modes.md
---
-->

# Q3. Why do multi-agent systems fail?

`Role track` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/06-multi-agent-systems/03-common-failure-modes.md)

## 30-second answer

> Common failures include propagated false facts, lost constraints, duplicate or missing tasks, and nonconverging loops. Defenses are verifiable evidence, structured work, independent authorization, observable state and bounded scheduling, not another reviewer that simply agrees.

## Principle

A course assistant passes obsolete policy to a report writer. Its prose is fluent and the manager approves. All agents believed the same stale evidence; agreement does not establish truth.

| Failure | Signal | Response |
|---|---|---|
| Factual drift | Evidence ID/version differs from trusted source | Recheck source, reject stale |
| Lost constraint | Required field missing | Stop and recover; permission from independent state |
| Duplicate/missing work | Required artifact absent or duplicate ID | Assignment registry, unique task ID, idempotent aggregation |
| Nonconvergence | Repeated state, exhausted budget | Stop, hand off, deliver verified partial results |

A handoff may compress narrative but not permissions. Trusted runtime owns budget, authorization and tenant identity; model text is a proposal. MAST research categorizes multi-agent failures; its sample cannot establish your production failure rate. Convert defenses into regression fixtures.

![Why do multi-agent systems fail?](../../assets/diagrams/en/mas-003-failure-spread.png)

[Editable source](../../assets/diagrams/en/mas-003-failure-spread.excalidraw)

## Runnable Lab

[Local mechanism exercise](../../labs/mas-003/lab.py)

```bash
python3 labs/mas-003/lab.py
(cd labs/mas-003 && python3 test_lab.py)
```

Fictional policy and budget fixtures reject stale facts and missing fields; normal path yields only a proposal, no real order.

## Follow-ups

**L1 (concept)**：Can an extra reviewer eliminate errors?
→ No. Correlated biases and shared false sources remain.

**L2 (engineering)**：What if a summary loses a constraint?
→ Fail closed; restore it from trusted state, never infer authorization.

**L3 (verification)**：How can propagation be traced?
→ Correlate assignment, evidence versions, artifacts and verification decisions by task ID. Locate the first divergence and add a fault regression.

## Common pitfalls

- Logging only the final reply.
- Defaulting to allow when budget is missing.
- Treating voting agreement as ground truth.

## Evidence and sources

- [Cemri et al. — Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) — Empirical taxonomy and sample scope.
- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Orchestration patterns and simplicity; numerical examples here are illustrative.

## Pass criteria

- [ ] Draw an error path and independent verification point.
- [ ] Run valid, stale and missing-constraint cases.
- [ ] Design an alert for duplicate artifact or missing task.
