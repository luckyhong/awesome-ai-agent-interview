<!-- question-metadata
---
id: MEM-001
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：48 位作者 / 56 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/04-agent-memory/01-memory-hierarchy.md
---
-->

# Q1. How should an agent's memory be layered?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/04-agent-memory/01-memory-hierarchy.md](../../questions/04-agent-memory/01-memory-hierarchy.md)

Frequently asked in China: high · How do short- and long-term memory differ? How is memory different from RAG?

## 30-second answer

> An engineering split is working context for the current request, recoverable state for the active task/thread, and cross-session memory. These are not three mandatory databases. Context is bounded, task state supports recovery, and long-term memory is read by user scope, access and relevance. RAG retrieves evidence; memory manages lifecycle-aware interaction state or user facts. They may share retrieval technology.

## Principle

![MEM-001 — principle diagram](../../assets/diagrams/en/mem-001-hierarchy.png)

Editable source: [mem-001-hierarchy.excalidraw](../../assets/diagrams/en/mem-001-hierarchy.excalidraw).

Consider a learner asking, “Last time I said I study 30 minutes each evening. Where did I stop?”

| Layer | Example | Lifetime |
|---|---|---|
| Working context | Current question, tool output, necessary rules | One inference request |
| Thread/task state | Job ID, query results, pending approval | Thread persistence and recovery |
| Cross-session memory | An explicitly saved study-time preference | Scoped, time-aware, user-managed |

Actual learning progress comes from the course service, not historical memory text. Long-term records can retain source, time, expiry, status and user/task scope. A changed preference must be resolved in context; old memory cannot overrule a current request.

MemGPT illustrates hierarchical context management; LangGraph distinguishes thread checkpoints and cross-thread stores. Whether to persist short-term state and how to store long-term memory are engineering decisions, not mandatory categories.

Load only records needed for the current task. Put receipts and pending approval in checkable state, not in text the model might happen to remember.

## Follow-ups

**L1 (concept):** Does persisting a thread make it long-term memory?
→ Not necessarily. Scope and lifecycle, not disk storage, distinguish them.

**L2 (engineering):** What cannot rely only on a summary during recovery?
→ Exact pending arguments, approvals, receipts and operation IDs.

**L3 (verification):** How evaluate memory?
→ Compare relevant tasks with/without memory, stale errors, isolation and cost. Recall alone is insufficient.

## Common pitfalls

- Replay every interaction into every request.
- Treat memory as the source of business truth.
- Confuse thread recovery with cross-user sharing.

## Evidence and sources

- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — Thread state, cross-thread memory and write/read patterns.
- [MemGPT (Packer et al., 2023)](https://arxiv.org/abs/2310.08560) — OS-inspired hierarchical context management.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Draw the layers and authoritative business source.
- [ ] Choose sources for preference and progress.
- [ ] Design cross-session, cross-user and stale-preference tests.
