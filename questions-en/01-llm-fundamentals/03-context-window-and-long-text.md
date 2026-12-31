<!-- question-metadata
---
id: LLM-003
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-30
half_life_days: 365
lab: labs/llm-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：上下文太长 49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/01-llm-fundamentals/03-context-window-and-long-text.md
---
-->

# Q3. What is an LLM context window, and why can't it grow forever?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-30

Chinese original: [questions/01-llm-fundamentals/03-context-window-and-long-text.md](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md)

Frequently asked in China: high · Common wording in China: What if a document is longer than the window? How do you handle material of one or two hundred pages?

## 30-second answer

> The context window is the token limit for one model call. Input and output both count. It cannot grow forever because compute and memory cannot keep up, and a larger window does not mean the middle of the context is used well. In engineering, ask two things: does it fit, and can the model still find the key sentence if it sits in the middle.

## Principle

Look at the figure first. The window is a ceiling, not a promise of quality.

![The context window is a ceiling, not a quality guarantee](../../assets/diagrams/llm-003-context-window.png)

Source: [llm-003-context-window.excalidraw](../../assets/diagrams/llm-003-context-window.excalidraw). The figure text is in Chinese.

**Fitting is a hard limit.** In one request, the system prompt, history, retrieved passages, and the tokens the model is writing all occupy the window. Past the limit, the usual outcomes are truncating old content or returning an error. In an interview, say input plus output. Do not talk only about the input.

**There are two bills. Do not merge them.** In naive self-attention, every token is compared with the others, so that part of the compute grows close to quadratically with length. During generation, KV Cache keeps past Keys and Values so they are not recomputed, and that cache grows roughly linearly with length. "Double the sequence and both compute and memory become four times" is too strong. The quadratic part is naive attention. Cache memory tracks length. See [KV Cache](../../questions/01-llm-fundamentals/08-kv-cache.md).

**Longer windows come from a bundle of methods, not from brute force.** Sparse or approximate attention, better position encodings, cache compression, and chunked computation are combined differently by different vendors. If you stop at "windows are long now", the follow-up is whether the middle is still usable.

**Fitting is not the same as finding.** In the Lost in the Middle experiments, a key fact placed in the middle of the context is often used less well than the same fact at the start or the end. A advertised 128K window only means the text can be stuffed in. Irrelevant passages also dilute attention. Long context and RAG complement each other: retrieve first, then let the model read the narrowed set. See [the RAG pipeline](../../questions/07-rag/01-rag-pipeline-overview.md).

## Runnable Lab

`labs/llm-003/lab.py` is a toy, not a real model. It shows one thing: the same answer scores high at the start or the end, and the score drops in the middle.

**Guess, then run.** If the answer sits in the middle, will the score be lower than at either end? Guess, then run.

`test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** The window is advertised as 128K. Is quality the same if you fill all 128K?
→ No. The advertised window means it fits, not that every position is used equally well. A key fact in the middle is easier to miss. Fitting and finding are different.

**L2 (engineering):** If we have long context, do we still need RAG?
→ They complement each other. Long context answers how much can be handled at once. RAG answers how to pull the small relevant piece out of a large store. Stuffing everything in raises token cost, and irrelevant text dilutes attention. My habit: retrieve first, then give the long-context model the narrowed material.

**L3 (verification):** How long is the context in your project, in practice? How many tokens and how much money per request? Why not shorter?
→ Give average and P95 input tokens, the rough cost per request, and what compression you actually did. Knowing only that "we used a long-context model" means the cost was never counted.

## Common pitfalls

- Treating quadratic attention compute and linear KV Cache growth as the same bill.
- Treating the advertised window as the effective window, and assuming a full window is equally accurate.
- Dropping retrieval after the window grows, and preloading every document.
- Reporting only the average length, not P95. The tail is where timeouts and bills come from.

## Evidence and sources

- [Lost in the Middle: How Language Models Use Long Contexts (Liu et al., 2023)](https://arxiv.org/abs/2307.03172) — official: key information in the middle is used less well
- Evidence note: the position effect is from the paper. Retrieve first, then use the long window, is my engineering judgment.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, and keep the two bills separate
- [ ] Run the Lab and explain why the middle score is lower
- [ ] Answer the L3 follow-up with token counts and cost from your own project
