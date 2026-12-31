<!-- question-metadata
---
id: CTX-001
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/10-context-engineering/01-context-vs-prompt-engineering.md
---
-->

# Q1. What is context engineering, and how does it differ from prompt engineering?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/01-context-vs-prompt-engineering.md](../../questions/10-context-engineering/01-context-vs-prompt-engineering.md)

## 30-second answer

> Prompt engineering focuses on instructions, examples and output contracts. Context engineering manages everything actually supplied to each model call: instructions, history, evidence, tools and state, and how they change over the task lifecycle. They overlap. The goal is sufficient, trustworthy information for the next decision within budget, not a longer prompt.

## Principle

A learner asks why a certificate is missing. Even an excellent prompt cannot provide a reliable answer if the context contains obsolete policy but no current exam record.

| Input | Management |
|---|---|
| Stable instructions, access boundaries | Load versioned trusted configuration |
| Request and plan | Retain goal, budget and pending operations |
| External evidence | Query on demand with authority, version and source checks |
| Tool results | Keep call IDs, useful fields and raw-result references |
| History/preferences | Load by scope; compact when appropriate |

Context is the information supplied per request, not long-term memory or a business database. A larger window does not guarantee equal use of every item. Maintain permissions and task state in application code.

Build an observable assembly path: determine goal and trusted constraints, select evidence, estimate tokens, construct roles/structure, call the model and record actual input versions and evidence IDs. This makes instruction, evidence, state and generation failures distinguishable.

## Follow-ups

**L1 (concept)**: Which change works better?
→ Diagnose instruction ambiguity versus missing evidence, conflicting history or budget.

**L2 (engineering)**: How preserve recoverability?
→ Persist pending requests and verified receipts outside transient context.

**L3 (verification)**: How evaluate assembly changes?
→ Use fixed tasks/model and compare completion, evidence coverage, constraint retention and tokens.

## Common pitfalls

- Treating context engineering as renamed prompting.
- Measuring capacity without evidence.
- Inferring access from text.

## Evidence and sources

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context organization, just-in-time retrieval and compaction.

## Pass criteria

- [ ] Draw input sources for one call.
- [ ] Explain stale-policy failure.
- [ ] Design isolated instruction and evidence comparisons.
