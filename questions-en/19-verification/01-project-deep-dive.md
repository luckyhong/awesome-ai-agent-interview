<!-- question-metadata
---
id: VER-001
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform, on-device]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：54 位作者记下了项目深挖。这是面试结构，不是 29 道题排名里的一题"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

source: questions/19-verification/01-project-deep-dive.md
---
-->

# Q1. How to defend a project in a technical deep dive

`Interview verification` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` inference · `Verified` 2026-12-31

China-specific observed interview topic (not a global frequency estimate); see [sources](../../interviews/china-hot/SOURCES.md).

Chinese original: [中文](../../questions/19-verification/01-project-deep-dive.md)

## 30-second answer

> Walk one real request through identity, routing, retrieval, tools, state, output and evaluation. At each boundary explain ownership, failure behavior and trade-offs. If the project is not deployed, say so; demos are not production data.

## Principle

Prepare an architecture diagram and two traces: normal and failed. For an internal policy assistant, authorize before retrieving versioned ACL-scoped materials; ground answers, abstain when evidence is missing, and gate ticket submission with approval and a receipt. Mark simulated versus real parts.

An interviewer can change any boundary: doubled load, revoked document, model outage or disconnect after a tool write. Clarify the new constraint, revise the relevant component and propose verification instead of redrawing everything.

## Follow-ups

**L1 (concept)**：Why an agent?
→ Justify uncertain steps; deterministic paths can be workflows.

**L2 (engineering)**：How measure quality?
→ Dataset, baseline, denominator and critical failures.

**L3 (verification)**：Disable the model now?
→ Show the defined fallback or explicit failure.

## Common pitfalls

- Listing stacks before user needs
- treating screenshots as traces
- claiming deployment without evidence.

## Evidence and sources

- [OPM structured interviews](https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/)
- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Draw in five minutes, run normal and failed requests in five, and have a peer alter one constraint. Point to matching code and trace evidence.
