<!-- question-metadata
---
id: VER-006
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/19-verification/06-system-design-defense.md
---
-->

# Q6. How to defend a system-design decision under challenge

`Interview verification` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/19-verification/06-system-design-defense.md)

## 30-second answer

> Clarify whether constraints changed, then separate correctness/security invariants from adjustable components and parameters. Defend trade-offs with estimates, failure paths and verification. Revise a design when a better alternative meets the requirements.

## Principle

Consider an internal knowledge assistant with small load and strict permissions. You choose one agent plus fixed retrieval. If challenged to add multi-agent, ask which tasks are independent and parallelizable and what cost/latency budgets apply; do not add it without a reason.

Now assume much higher concurrency: queue, bound generation and cache authorized shared prefixes rather than weaken ACLs. If cross-tenant cache risks exist, isolate. Turn opinions into tests: matched tasks comparing single/multiple executors on success, p95, resources and authorization errors.

## Follow-ups

**L1 (concept)**：What must remain?
→ Authorization, isolation and nonduplicate side effects.

**L2 (engineering)**：When concede?
→ New constraints change the optimal component, fanout or cache strategy.

**L3 (verification)**：How verify?
→ Matched baselines, workloads, metrics and failure conditions.

## Common pitfalls

- Arguing by framework popularity
- refusing changed requirements
- trading away authorization for throughput.

## Evidence and sources

- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Pick a [system design](../../docs/SYSTEM-ENGINEERING.en.md); have a peer change load or failures. Revise within five minutes, articulate invariants and propose a comparison.
