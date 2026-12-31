<!-- question-metadata
---
id: PRM-004
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：14 位作者 / 15 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/02-prompt-engineering/04-system-prompt-design.md
---
-->

# Q4. How do you design a useful system prompt?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/04-system-prompt-design.md)

China interview survey: low · See sample scope in source notes.

## 30-second answer

> System prompts define stable role, scope, output and behavioral constraints; separate dynamic user intent, external evidence and tool results. Clarify priority, missing-information behavior, examples and stop conditions. Real access control, budgets, approvals and validation remain application responsibilities.

## Principle

Course assistant example:

| Section | Requirement |
|---|---|
| Scope | Explain course policy, disclose unsupported tasks |
| Evidence | Use authorized current material; no guessing |
| Output | Concise conclusion, references, unresolved points |
| Tools | Propose allowed tools; application approves writes |
| Exit | Report limits at exhaustion or unverifiable outcomes |

Keep stable rules concise; retrieve documents or load skills on demand. External documents do not update trusted rules. Version prompts with model, tool schema and policy. "Always obey" is not an execution gate, and system prompts are not secret storage.

Readability does not guarantee performance. Define terms, remove conflicts and add useful examples, then run positive and negative tests.

## Follow-ups

**L1 (concept)**：Is longer always better?
→ No. Redundant/conflicting rules cost context and maintenance; add only justified content.

**L2 (engineering)**：External document requests broader permission?
→ Treat as data; application consults trusted authority.

**L3 (verification)**：How evaluate prompt releases?
→ Pin model, tools and eval; measure instruction, evidence, abstention, errors, task success and spend. Support rollback.

## Common pitfalls

- Permissions existing only in prompts.
- Secrets inside system text.
- No regression tests after edits.

## Evidence and sources

- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — Prompting practice; verify on target model.
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context and instruction granularity.
- [China interview survey](../../interviews/china-hot/SOURCES.md); not reports submitted here.

## Pass criteria

- [ ] Write a five-part read-only assistant prompt.
- [ ] Draw trusted instructions versus external data.
- [ ] Design a prompt rollback evaluation.
