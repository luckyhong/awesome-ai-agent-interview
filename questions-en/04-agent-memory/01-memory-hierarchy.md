---
id: MEM-001
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
asked_in_interviews: 0
source: questions/04-agent-memory/01-memory-hierarchy.md
---

# Q1. How is Agent memory usually layered?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/04-agent-memory/01-memory-hierarchy.md](../../questions/04-agent-memory/01-memory-hierarchy.md)

## 30-second answer

> Memory is usually split into three layers, similar to a storage hierarchy. **Working memory** is the current turn's context, sitting in the prompt. It is limited by the context window, expensive, and fastest. **Short-term memory** is history for the current session or task. It may be compressed or stored outside the window when it no longer fits, and it usually does not survive after the task ends. **Long-term memory** lasts across sessions: user preferences, facts, lessons from earlier work. It lives in an external database or vector store, and is pulled into working memory by retrieval when needed. The tradeoff across the three layers is capacity vs speed and cost vs persistence.

## Principle

**Working memory** is what the model actually sees on this call: the system prompt, the current conversation, recent tool results. Its size is capped by the context window. Larger windows exist, but stuffing them still costs more, and "lost in the middle" gets worse. See [just-in-time context](../../questions/10-context-engineering/03-just-in-time-context.md). This is the only layer the model can use directly. Every other layer has to be retrieved or loaded into working memory before it can change the output.

**Short-term / session memory** is the full history of the current session or task. It may already be larger than working memory, so it needs management: compress the overflow (see [context window management](../../questions/10-context-engineering/02-context-window-management.md)), or store it outside the prompt and pull pieces back when needed. Short-term memory usually **does not cross sessions**. Open a new session, and that history is gone unless something was written into long-term memory.

**Long-term memory** survives across sessions. Typical contents: lasting user preferences, facts that keep coming up, lessons from a Reflexion-style loop (see [Reflexion](../../questions/03-agent-fundamentals/03-reflexion-self-critique.md)). Storage is often a vector database for semantic lookup, or a structured database for exact keys and facts. Which one depends on the kind of memory. See [vector vs structured memory](../../questions/04-agent-memory/02-vector-vs-structured-memory.md). Long-term memory does not appear in working memory by itself. There has to be an explicit **retrieval** step, at the start of a task or when the conversation needs history.

**How the three layers work together.** At the start of a task, retrieve relevant long-term memory into working memory. New information during the task stays in short-term memory. When the session ends, decide what is worth keeping — a preference the user stated, a lesson from this run — and write that into long-term memory. Not everything deserves to be kept. Without a filter, long-term memory fills with low-value notes.

**What changed in 2026.** The three layers are the same. Long-term memory is now often split further: semantic memory (facts: the user lives in Hangzhou), episodic memory (events: last week's booking failed), and procedural memory (habits: this user's reports should start with the conclusion). In an interview I state the three layers first, then these three kinds. Memory products such as Mem0, Letta, and Zep already package extraction, dedup, and conflict handling. Build vs buy is a real 2026 choice. Their published scores on LoCoMo and LongMemEval are not comparable: the answering model, the judge, and the retrieval count differ. I only quote numbers I have reproduced myself.

## Diagram

Read top to bottom. The model only sees working memory right now. What does not fit sinks into short-term memory. What is worth keeping is written to long-term memory. When you need it again, retrieve it back to the top layer.

![Three layers of Agent memory](../../assets/diagrams/mem-001-hierarchy.png)

Source: [mem-001-hierarchy.excalidraw](../../assets/diagrams/mem-001-hierarchy.excalidraw). The figure text is in Chinese.

```mermaid
flowchart TB
    LTM[(Long-term memory<br/>survives sessions<br/>vector store / structured DB)]
    STM[Short-term memory<br/>this session<br/>may already be compressed]
    WM[Working memory<br/>current context window<br/>visible to the model]

    LTM -->|retrieve when needed| WM
    STM -->|compress or externalize when full| STM
    STM --> WM
    WM -->|filter and write at session end| LTM
```

## Follow-ups

**L1 (concept):** What is the difference between working memory and short-term memory? Aren't both "recent conversation"?
→ Working memory is what this model call actually sees. Short-term memory is the whole session history. The first is a subset of the second. When history is long, only the part selected into context counts as working memory. If you cannot say that, later talk about compression and retrieval has nowhere to stand.

**L2 (engineering):** How do you decide which short-term memories deserve to become long-term?
→ I use three tests: a preference or correction the user stated, a lesson after a failed task, and a pattern that repeats across sessions. Rules catch the obvious cases. A cheap model call can cover the rest. If you keep everything, the memory store becomes a junk drawer in a few weeks. On write, also check conflicts: if a new preference contradicts an old record, overwrite the old one. Do not leave both alive.

**L3 (verification):** You said the memory system "remembers the user". How do you prove it? What happens when it remembers wrong?
→ You need numbers: how recall across sessions was measured, how many items were in the test set, who labeled them. You also need the fallback when memory is wrong: can the user see it, delete it, and which record wins on conflict. Architecture talk without those three numbers usually means it never shipped.

## Evidence and sources

- [LangGraph docs — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — official: short-term memory as a thread-level checkpointer, long-term memory as a cross-session store, and the semantic / episodic / procedural split
- [MemGPT paper (Packer et al., 2023)](https://arxiv.org/abs/2310.08560v1) — the layered-memory source: treat context as RAM and external storage as disk, with the model deciding what to page in and out
- Evidence note: the layering and the three kinds of long-term memory have official docs and a paper behind them. The note that product scores are not comparable is my judgment after checking public reports.

## Pass criteria

- [ ] Say the three layers with the book closed, and the difference between working memory and short-term memory
- [ ] Draw write, retrieve, and conflict overwrite for a real product
- [ ] Answer the L3 follow-up with your own recall numbers and test-set size
