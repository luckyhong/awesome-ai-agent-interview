<!-- question-metadata
---
id: COD-004
volume: Foundations
chapter: Coding challenges
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-004/lab.py
asked_in_interviews: 0
source: questions/16-coding-challenges/04-conversation-history-trimming.md
---
-->

# Q4. Implement budgeted conversation-history trimming

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/16-coding-challenges/04-conversation-history-trimming.md)

## 30-second answer

> Reserve output, tool definitions and protocol overhead from the total context first. Keep system constraints and recent complete turns, selecting newest-first within a hard history budget. If mandatory material cannot fit, fail explicitly or invoke a defined compression policy.

## Principle

Assume an optional leading system message, user/assistant pairs and an optional final unanswered user. A system cost of 3 plus mandatory turn of 4 cannot fit a budget of 6; budget 7 can. The injected counter defaults to characters for arithmetic tests only.

Real tool calls and multiple results must remain atomic. Images, schemas and chat templates have extra token rules. Summaries are lossy new context, not a replacement for policies or current instructions; preserve necessary original evidence and versions.

![Implement budgeted conversation-history trimming](../../assets/diagrams/en/cod-004-budget.png)

[Editable source](../../assets/diagrams/en/cod-004-budget.excalidraw)

## Runnable Lab

Implement first without looking at the reference; then compare against the local code and tests.

[Reference implementation](../../labs/cod-004/lab.py)

```bash
python3 labs/cod-004/lab.py
(cd labs/cod-004 && python3 test_lab.py)
```

Character-budget proxy verifies impossible budgets and atomic turns; a real tokenizer is separate.

## Follow-ups

**L1 (concept)**：Why trim whole turns?
→ Avoid orphan answers and context gaps.

**L2 (engineering)**：What if the system message alone exceeds budget?
→ Reject or change product policy explicitly, never silently drop safeguards.

**L3 (verification)**：Boundary test?
→ Six fails, seven fits, a pending user stays without overflow.

## Common pitfalls

- Overflowing to keep recent messages
- treating characters as model tokens
- leaving orphan tool results.

## Evidence and sources

- [LangChain trim_messages](https://reference.langchain.com/python/langchain-core/messages/utils/trim_messages)

## Pass criteria

Implement a hard-budget trimmer. Test exact boundaries, empty history, pending user, malformed ordering and custom counters. Describe preserving tool-call relationships when extending it.
