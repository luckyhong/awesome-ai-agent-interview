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
source: questions/07-rag/02-chunking-strategies.md
---

# Q2. How do you choose a chunking strategy?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/07-rag/02-chunking-strategies.md](../../questions/07-rag/02-chunking-strategies.md)

## 30-second answer

> There is no universal chunk size. A chunk that is too large mixes several topics, so the vector is diluted and retrieval gets less precise. A chunk that is too small cuts a complete passage and loses context. From simple to more involved: fixed-size splits, splits on paragraph or sentence boundaries, recursive splits that try a large boundary first and then a smaller one, and semantic splits that cut where neighboring sentences stop looking alike. In practice, recursive splitting plus a modest overlap is the usual tradeoff.

## Principle

**Fixed-size chunking.** Cut every N characters or tokens. It is simple, and it often cuts a sentence in half. The retrieved piece then has no clear start or end.

**Structure-aware chunking.** Use the document's own boundaries: Markdown headings, paragraphs, lists. Each chunk stays closer to one complete unit. This works better than fixed sizes on structured documents such as technical manuals.

**Recursive chunking.** Try a large boundary first, such as a section. If a piece is still too large, split it again on paragraphs, then on sentences, until it fits the target size. This is the idea behind LangChain's `RecursiveCharacterTextSplitter`. It is the usual default because size stays under control and sentences are less often cut in half.

**Overlap.** Neighboring chunks share a slice of text, often 10–20%. That keeps a sentence that sits on a boundary from being incomplete in both chunks. Too much overlap wastes storage. Too little does not help. The right amount depends on the documents.

**Semantic chunking.** Walk sentence by sentence and cut where the embedding similarity drops, which often means the topic changed. It can beat rule-based splits. It also costs an extra embedding pass, so it fits a smaller corpus where retrieval precision matters more.

**Tables and code.** Do not split these like ordinary paragraphs. Tables usually need a parser, or their own index. Code is usually split by function or class, not by character count.

**Adding context back.** A chunk taken out of its document often loses the subject. "Revenue grew 3%" does not say which company or which quarter. Two ways to put context back: Anthropic's Contextual Retrieval asks a model to write a 50–100 token note for each chunk before indexing. On their test, Contextual Embeddings alone moved the top-20 retrieval failure rate from 5.7% to 3.7%. Late Chunking encodes the whole document with a long-context embedding model, then pools the token vectors into chunks, so each chunk keeps the surrounding context without an extra generation step. The first costs an offline model call. The second needs an embedding model that can read a long document. My order: tune recursive splitting first, and add one of these only if recall is still short.

**Match the chunk to the question.** If the goal is one specific fact, use smaller chunks. If the goal is a whole argument, keep more context. Chunks that are too small leave the model with fragments it cannot reason from.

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

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) — official: how context is added to a chunk, and the 5.7% → 3.7% measurement for Contextual Embeddings alone
- [Late Chunking (Günther et al., 2024)](https://arxiv.org/abs/2409.04701) — official: encode the whole document first, then pool token vectors into chunks
- Evidence note: both methods are from those sources. The 300–800 token starting range and the order of fixes are my judgment.

## Pass criteria

- [ ] Explain, with the book closed, what breaks when chunks are too large and when they are too small
- [ ] Run the Lab and explain why there is no universal chunk size
- [ ] Answer the L3 follow-up with the settings you swept and the recall difference
