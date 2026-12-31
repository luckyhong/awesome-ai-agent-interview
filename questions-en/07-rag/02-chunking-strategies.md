<!-- question-metadata
---
id: RAG-002
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/rag-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：RAG 链路 67 位作者 / 82 场，切分是其中常问的一步"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/07-rag/02-chunking-strategies.md
---
-->

# Q2. How do you choose a chunking strategy?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/07-rag/02-chunking-strategies.md](../../questions/07-rag/02-chunking-strategies.md)

Frequently asked in China: high · Common wording in China: How do you split documents? Why this chunk size?

## 30-second answer

> There is no universal chunk size. A chunk that is too large mixes several topics, so the vector is diluted and retrieval gets less precise. A chunk that is too small cuts a complete passage and loses context. From simple to more involved: fixed-size splits, splits on paragraph or sentence boundaries, recursive splits that try a large boundary first and then a smaller one, and semantic splits that cut where neighboring sentences stop looking alike. In practice, recursive splitting plus a modest overlap is the usual tradeoff.

## Principle

**In one sentence.** Chunking balances "chunks too large, so one chunk mixes several topics" against "chunks too small, so context is lost". The usual approach is recursive splitting plus a modest overlap.

**Ways to split, from simple to more careful:**

- **Fixed-size chunking.** Cut every N characters or tokens. It is the simplest, but it ignores semantic boundaries and often cuts a sentence in half, so the retrieved piece has no clear start or end.
- **Structure-aware chunking.** Use the document's own structure (Markdown heading levels, paragraphs, lists) as boundaries, so each chunk stays as close as possible to one complete unit of meaning. On structured documents such as technical docs and codebases, it is clearly better than fixed sizes.
- **Recursive chunking.** Split on the largest unit of meaning first, such as a section. If a piece is still too large, split it again on finer separators (paragraphs, then sentences) until it fits the target size. LangChain's `RecursiveCharacterTextSplitter` follows this idea. It keeps meaning intact while keeping size under control, and it is the most common default.
- **Semantic chunking.** Compare the embedding similarity of neighboring sentences, sentence by sentence, and cut where the similarity drops sharply, which marks a topic change. It usually beats rule-based splits, but it needs extra embedding computation. It suits cases where precision matters and the document volume is not especially large.

**Overlap.** Neighboring chunks share a slice of text, for example 10–20%, so a unit of meaning that sits right on a boundary is not incomplete in both chunks. Too much overlap adds storage and retrieval redundancy. Too little does not cushion the boundary.

**Special cases.** Tables and code do not suit text chunking rules and need dedicated parsers: turn a table into a structured description or index it separately, and split code by function or class.

**A newer idea since 2024: add context back to the chunk.** Once a chunk is taken out of its document, it can lose its start and end. "The company's revenue grew 3%": which company, which quarter, is all gone. Two ways to add it back:

- **Anthropic's Contextual Retrieval.** At indexing time, a model writes a 50–100 token note that places each chunk, and the note is embedded together with the chunk. In their tests, the top-20 retrieval failure rate went from 5.7% to 3.7%. The cost is one extra offline generation step.
- **Late Chunking.** Encode the whole document first with a long-context embedding model, then split and pool the token vectors into chunks. Each chunk naturally carries the context of the full document, with no extra model call. The cost is that the embedding model must support long context.

My order: tune recursive splitting first, and add one of these two only if recall is still short.

**Chunk size depends on the retrieval goal.** To pinpoint one specific fact, use small chunks. To understand a complete argument, keep chunks reasonably large. Too small, and the pieces are fragmented, so the model has trouble reasoning from them.

## Runnable Lab

`labs/rag-002/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

The corpus is a toy: 6 documents. The answer sits across 3 sentences in the after-sales policy. A promotion page repeats the word for refund and does not contain the answer. Scoring uses query-word density, which only imitates the direction of a diluted vector. Read the trend, not the absolute numbers.

Guess before you run: which chunk size, 10, 30, 60, or 120 words, brings the full answer back?

In this toy, 10 words hit the right document but cut the condition away, and completeness is 67%. 30 words hold the full answer, 100%. From 60 words the answer is diluted, the promotion page wins, and completeness falls to 17%. Chunk size has to match the length of the answer. That is why there is no magic number, and why you sweep an eval set.

## Follow-ups

**L1 (concept):** Is there a rule of thumb for chunk size?
→ No golden number. For ordinary text I start around 300–800 tokens, with 10–20% overlap, then sweep Recall@K on my own retrieval eval set. Picking a size and never checking it is the usual failure.

**L2 (engineering):** What if the answer is spread across chunks that are not next to each other?
→ Chunking alone does not fix that. Retrieve a larger K and rerank, then let the model combine the pieces. On the index side, parent-child chunks retrieve with a small child and then return the parent for context. If the chunk lost its surrounding context, add Contextual Retrieval or Late Chunking.

**L3 (verification):** Have you tuned chunk size? How many settings did you try, how much did recall move, and how large was the eval set?
→ You have tuned it only if you can show the comparison. "We use 512" is a copied default.

## Common pitfalls

- Memorizing one chunk size and never sweeping your own eval set.
- Splitting tables and code like ordinary paragraphs.
- When the answer sits on a boundary, only raising the overlap and never checking what the retrieval is for.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — official: how context is added to a chunk, and the 5.7% → 3.7% measurement for Contextual Embeddings alone
- [Late Chunking (Günther et al., 2024)](https://arxiv.org/abs/2409.04701) — official: encode the whole document first, then pool token vectors into chunks
- Evidence note: both methods are from those sources. The 300–800 token starting range and the order of fixes are my judgment.

## Pass criteria

- [ ] Explain, with the book closed, what breaks when chunks are too large and when they are too small
- [ ] Run the Lab and explain why there is no universal chunk size
- [ ] Answer the L3 follow-up with the settings you swept and the recall difference
