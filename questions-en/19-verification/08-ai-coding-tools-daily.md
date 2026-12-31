<!-- question-metadata
---
id: VER-008
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：65 位作者 / 83 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/19-verification/08-ai-coding-tools-daily.md
---
-->

# Q8. How do you use AI coding tools in daily engineering?

`Interview verification` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` inference · `Verified` 2026-12-31

China-specific observed interview topic (not a global frequency estimate); see [sources](../../interviews/china-hot/SOURCES.md).

Chinese original: [中文](../../questions/19-verification/08-ai-coding-tools-daily.md)

## 30-second answer

> Do not recite tool names. Describe a task you actually used AI for: define inputs, boundaries and acceptance, request a scoped change, review the diff, run independent tests and decide whether to merge. Speed does not make unexplained code trustworthy.

## Principle

For a history-trimmer overflow, write boundary cases where budget 6 fails and 7 fits. Ask the assistant to diagnose and edit locally. Inspect whether it silently drops system messages, weakens tests or adds dependencies. Run the relevant tests and entry point, and mark actual tokenizer precision as unverified.

Scope AI tool access to the necessary repository; follow team rules for sensitive data, secrets and external actions. Daily use does not imply interview permission; see [live coding](05-live-coding-with-ai.md).

![How do you use AI coding tools in daily engineering?](../../assets/diagrams/en/ver-008-ai-coding-daily.png)

[Editable source](../../assets/diagrams/en/ver-008-ai-coding-daily.excalidraw)

## Follow-ups

**L1 (concept)**：When is it useful?
→ A clear contract, small scope and acceptance criteria.

**L2 (engineering)**：How review generated code?
→ Inspect diff and callers, independent assertions, entry point and failure paths.

**L3 (verification)**：Tool claims success falsely?
→ Require actual test output and change evidence; rerun yourself.

## Common pitfalls

- Tool names as engineering skill
- generated explanations instead of reading
- weakening tests to hide failure.

## Evidence and sources

- [Canva AI interview example (2025)](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Prepare a real small-change log without private information: requirement, diff, independent counterexample, actual results and untested boundaries.
