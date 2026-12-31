<!-- question-metadata
---
id: CTX-002
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/ctx-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/10-context-engineering/02-context-window-management.md
---
-->

# Q2. After many steps, an Agent's context overflows. How do you manage it?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/10-context-engineering/02-context-window-management.md](../../questions/10-context-engineering/02-context-window-management.md)

Frequently asked in China: high · Common wording in China: What do you do when the context gets too long? What do you keep after compression?

## 30-second answer

> There are three common approaches, usually combined. (1) **Compaction**: periodically summarize the conversation history or tool results into a shorter summary that replaces the original content. (2) **Trimming / sliding window**: keep the full information of only the last N turns, and either drop older turns or compress them first. (3) **External storage**: store information that does not need to be in context at every step, such as a full tool result, outside the context (a file system or database). Keep only a reference or a summary in context, and read the full content when it is needed. The core principle: **keep in context only the information actually needed to make the next decision, instead of piling up all the history as it is.**

## Principle

Follow the order in this figure: slim down, move out, trim old content, and summarize only at the end. Do not start by compressing the history into one paragraph.

![The order of handling a context overflow](../../assets/diagrams/ctx-002-compression.png)

Source: [ctx-002-compression.excalidraw](../../assets/diagrams/ctx-002-compression.excalidraw). The figure text is in Chinese.

**1. Compaction / summarization.** Trigger a summary periodically, for example every N steps, or when the context gets close to a token threshold. Replace the earlier conversation history with a shorter natural-language summary. The benefit is that the main points of the history are kept. The cost is that **summarizing is lossy compression**. If the timing is wrong or the summary is not careful, specific details that later steps need, such as exact numbers or edge conditions, may be compressed away, and you only find out the information is gone when you need it. To reduce this: separate information that can be summarized from information that cannot. Key structured data, such as the user's original constraints and specific parameters already confirmed, should always stay in its original form and not go through summarization.

**2. Trimming / sliding window.** Simple and direct: keep the full context of only the last N turns, and drop older turns (or compress them first, then drop the original). It fits tasks where recent information is usually more relevant than older information. But be careful: an important constraint set early in the task can be lost completely once it is trimmed, unlike compression, which at least keeps a summary. A common engineering practice is to **always keep the system prompt and the core task goal, outside the trimming**, and apply the sliding window only to the tool-call history in the middle.

**3. External storage (externalize / offload).** Not all information needs to stay in context, visible at all times. For example, one tool call returns a full data table of several thousand rows, but the Agent's later decisions may only need to know that "N records were found, and here is a summary of the first few". The full table can be written to a temporary file or a database, and context keeps only a reference (a file path or a record ID). When one specific record is needed, a tool reads it on demand. This is **pulling on demand instead of stuffing everything in ahead of time**, the same idea as retrieval in RAG: keep the large amount of information in external storage, and keep in context only an index that says where to find it, instead of keeping all the information resident in a limited context window.

**How to combine them.** A typical strategy: keep the system prompt and the core task goal permanently; keep the last few rounds of tool calls in full (sliding window); periodically compress older history into a summary; and never put very large intermediate products (long documents, large datasets) directly into context at all, but send them to external storage and retrieve them on demand.

```mermaid
flowchart TB
    New[New tool result] --> Size{Result large?}
    Size -->|yes| Store[Store outside, keep only a reference in context]
    Size -->|no| Window[Enter the sliding window]
    Window --> Check{Window / token limit exceeded?}
    Check -->|yes| Comp[Trigger compaction: history to summary]
    Check -->|no| Keep[Keep the full original]
    Comp --> Ctx[Final context = fixed system prompt + summary + last N turns in full + references]
    Keep --> Ctx
```

**Where things stand in 2026.** Compaction has gone from scripts you write yourself to an API feature. The major vendors offer server-side compaction and tool-result clearing, and Agent frameworks include automatic compaction. I now prefer the official mechanisms and only set the policy myself: what is never compressed (original constraints, confirmed parameters), when to trigger, and how to check after compression. There is also a new pitfall: the summary itself can be injected into or drift, so treat a summary as untrusted content before it enters context, and check key fields against the originals with rules.

## Runnable Lab

`labs/ctx-002/lab.py` has no dependencies and runs directly: a 128K window, 25K of fixed overhead, 3.4K added per step, and four approaches, each run for 40 steps.

**Guess, then run.** If you do nothing, at which step does it overflow? Among the sliding window, periodic compaction, and externalized tool results, which has the lowest peak, and which loses the least information?

Results: with no management, **it overflows at step 31**. The sliding window (keeping the last 8 steps) peaks at 52.2K, but after 40 steps only 8 steps of original text remain, and an early constraint that is lost stays lost. Periodic compaction peaks at 82.8K, and the summary is lossy. Externalized tool results have the lowest peak (47K) and keep every step of the original text, at the cost of an extra layer of storage and retrieval logic. A real system combines these. The Lab works out the cost of each approach separately for you.

## Follow-ups

**L1 (concept):** Compaction costs an extra model call. Is it worth it?
→ Usually yes. Without compaction, every step pays for and slows down under the full history, and finally fails when the limit is hit. Periodic compaction is a one-time cost that makes every later step cheaper. Measure the frequency against the average number of steps. Do not guess.

**L2 (engineering):** How do you verify that compaction did not lose key information?
→ Two checks. After compaction, have the model answer a few key questions about the history. If it cannot, something was lost. Key structured fields (constraints, parameters, amounts) stay out of the summary, keep their original text, and are reconciled with rule checks. Letting the model vouch for itself is not enough.

**L3 (verification):** At how many tokens does your system trigger compaction? How much did the task success rate change after compaction?
→ Have these ready: the trigger threshold, the success rate before and after compaction, and the change in cost per task. If you cannot explain how the threshold was set, the interviewer will assume you used the framework default all the way.

## Common pitfalls

- Summarizing first as soon as the context gets long. Summaries lose numbers and constraints. Slim down the tool results first.
- Splitting the question and the answer of one turn apart when trimming.
- Keeping only a summary in external storage, so the original cannot be found when it is needed.

## Evidence and sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — official: compaction, structured notes, and sub-agents, the three approaches for long tasks, come from this post
- Evidence note: the approaches are from the official source. Treating summaries as untrusted content is my own security judgment, labeled as inference.

## Pass criteria

- [ ] Say, with the book closed, what compaction, trimming, and external storage are each good for
- [ ] Explain why summarization should not be the first move
- [ ] Describe how your own system handles the context before and after it hits the limit
