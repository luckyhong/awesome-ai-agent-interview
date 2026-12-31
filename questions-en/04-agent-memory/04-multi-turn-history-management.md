<!-- question-metadata
---
id: MEM-004
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/04-agent-memory/04-multi-turn-history-management.md
---
-->

# Q4. How should multi-turn conversation history be managed?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/04-agent-memory/04-multi-turn-history-management.md](../../questions/04-agent-memory/04-multi-turn-history-management.md)

## 30-second answer

> Each inference relies on available context; some APIs or frameworks persist history, but you still manage what reaches the model. Full history can suit short chats; long chats may use recent windows, summaries and retrieved history. Preserve governing constraints, pending calls and verifiable state separately, not as an unreliable narrative summary.

## Principle

Suppose a learner said “Only read my progress; do not edit it yet.” After 50 turns, dropping it from the recent window could produce a write request. Store constraints in checkable task state instead of injecting every past message forever.

| Method | Tradeoff |
|---|---|
| Full history | Easy to inspect; context grows |
| Last N turns | Bounded size; old commitments can disappear |
| Summary | Compresses noise; can omit or corrupt details |
| Window + summary + selective recall | Flexible; needs provenance/version and recoverable state |

Assume 50 turns at 200 tokens each: 10,000 tokens of history. Last 10 turns are 2,000, plus a 600-token summary totals 2,600 (excluding system, tools, new request and output budget), reducing 7,400 tokens. Pricing also depends on caching and model behavior; test answer quality.

Keep invocation IDs paired with tool outputs, avoiding dangling requests after trimming. Summaries are not authorization; persist pending human decisions and arguments as explicit state.

## Follow-ups

**L1 (concept):** Does a session API remove context management?
→ No. Understand effective context and truncation/retention behavior.

**L2 (engineering):** What if a summary loses a constraint?
→ Store critical constraints, pending calls and receipts separately; link summaries to original evidence.

**L3 (verification):** How compare compaction policies?
→ Fixed task sequences, token counts, constraint retention, citation accuracy and latency, including long threads.

## Common pitfalls

- Treating a session API as unlimited context.
- Trimming by count and orphaning tool results.
- Keeping approval status only in a summary.

## Evidence and sources

- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — Thread state, cross-thread memory and write/read patterns.
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Compaction and structured note-taking patterns.

## Pass criteria

- [ ] Calculate the 50-turn example.
- [ ] Draw raw history, summary, constraints and recovery state.
- [ ] Design a regression for unauthorized writing after compaction.
