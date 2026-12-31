<!-- question-metadata
---
id: VER-005
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：保证 AI 生成代码质量 16 位作者 / 18 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

source: questions/19-verification/05-live-coding-with-ai.md
---
-->

# Q5. How to work with AI during an interview that permits it

`Interview verification` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` official · `Verified` 2026-12-31

China-specific observed interview topic (not a global frequency estimate); see [sources](../../interviews/china-hot/SOURCES.md).

Chinese original: [中文](../../questions/19-verification/05-live-coding-with-ai.md)

## 30-second answer

> Confirm interview rules and allowed tools. If AI is allowed, clarify requirements and define examples/boundaries yourself, use it for proposals or scoped implementation, then inspect, execute tests and explain changes. Work independently if AI is prohibited.

## Principle

Example: a retry wrapper sees Retry-After=20 with 10 s remaining. Write assertions first: one call only, no sleep, explicit failure. Ask AI for a scoped diff, run that test, then add invalid credentials and ambiguous-write reconciliation cases.

Canva's engineering post is one company's policy at a particular time, not a universal rule. Do not send private interview questions, credentials or company code to unauthorized tools. Be ready to explain and change any line.

## Follow-ups

**L1 (concept)**：What comes first?
→ Clarify contract and constraints, then counterexamples.

**L2 (engineering)**：Trust AI-generated tests?
→ Validate expected results independently; tests and code can share a bug.

**L3 (verification)**：AI prohibited?
→ Follow the rules; implement and reason independently.

## Common pitfalls

- Using AI without permission
- submitting after one happy path
- reciting an AI explanation.

## Evidence and sources

- [Canva AI interview example (2025)](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/)

## Pass criteria

Implement [COD-005](../16-coding-challenges/05-llm-api-retry-wrapper.md) unaided, then repeat under permitted AI conditions; record tests, time and defects you found.
