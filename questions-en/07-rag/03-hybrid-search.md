<!-- question-metadata
---
id: RAG-003
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/rag-003/lab.py
asked_in_interviews: 0
source: questions/07-rag/03-hybrid-search.md
---
-->

# Q3. Why do many RAG systems use hybrid search? Isn't vector search enough?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/07-rag/03-hybrid-search.md](../../questions/07-rag/03-hybrid-search.md)

## 30-second answer

> Vector search is good at meaning. "Vehicle" and "car" can match. It is weaker when the query is an exact keyword, a product name, an abbreviation, or a code symbol. The embedding model may never have seen that name, or it may place a different string nearby because the meaning is close. Hybrid search runs vector search and a keyword method such as BM25, then merges the two ranked lists. Reciprocal Rank Fusion is the usual merge. Production RAG systems treat this as the default, not as an optional extra.

## Principle

Look at the two paths separately. Vectors look for meaning. Keywords look for the literal string. The lists are then merged by rank.

![The two paths of hybrid search and RRF](../../assets/diagrams/rag-003-hybrid.png)

Source: [rag-003-hybrid.excalidraw](../../assets/diagrams/rag-003-hybrid.excalidraw). The figure text is in Chinese.

**What vector search does well, and where it misses.** It generalizes by meaning. A user asks how to get a refund, and a document titled "return process" can still match. It is weak on exact strings: a model number such as "GPT-4o", an error code such as "ERR_504", a person or a place. Those tokens may not sit close to the query in embedding space, especially if the embedding model was not trained on that domain.

**What BM25 does well, and where it misses.** BM25 is a keyword ranking method based on term statistics. It has been used in search for decades, and it is stable on proper nouns and exact phrases. It does not understand meaning. If the query and the document say the same thing in different words, BM25 misses it.

**How the lists are merged.** The usual method is Reciprocal Rank Fusion, RRF. Each path returns its own ranked list. RRF scores a document by the reciprocal of its rank in each list, then adds those scores. A higher rank contributes more. The two scores do not need to be normalized onto one scale, which is why the method is simple and steady. Several vector databases, including Weaviate and Qdrant, ship it as a default merge. A simpler alternative is a weighted sum of normalized scores, which needs the weight to be tuned.

**Where hybrid search helps most.** Queries that contain a proper noun, a model number, a code snippet, or an exact date. Technical docs, legal search, and support knowledge bases full of product codes are typical. On open-domain questions written in ordinary language, vector search alone is closer to hybrid search.

**A cheaper variant.** A model such as BGE-M3 can produce a dense vector, sparse term weights, and multi-vector output in one pass. The sparse path is learned keyword matching, so you do not have to keep a separate BM25 index. My choice: if Elasticsearch or OpenSearch is already there, use real BM25. If you are starting from zero and want one less system, the dense and sparse outputs of BGE-M3 are enough.

## Diagram

```mermaid
flowchart LR
    Q[User query] --> V[Vector search<br/>meaning]
    Q --> B[BM25 keyword search<br/>literal match]
    V --> F[RRF merge]
    B --> F
    F --> Top[Final top-K]
```

## Runnable Lab

`labs/rag-003/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** What is the RRF formula, and why is k often 60?
→ `score(d) = Σ 1 / (k + rank_i(d))`. Add the reciprocal of the rank from each list. k=60 was near the best value in the 2009 paper's pilot on TREC. It keeps one list's first place from dominating. Values from 20 to 100 behave similarly, so it does not need fine tuning.

**L2 (engineering):** Besides BM25 and vectors, what else can be a path?
→ A structured filter on time, permission, or category. Graph retrieval for multi-hop questions. The idea is the same: another signal covers a blind spot. Filtering is not the same as merging. A hard constraint such as permission must filter. It cannot rely on the merge score to "probably rank it lower".

**L3 (verification):** After you added hybrid search, how much did recall move? Which queries moved most?
→ Report by query type: how much queries with a model number or an error code improved, and whether plain semantic queries got worse. One overall average means the measurement was not careful.

## Common pitfalls

- The knowledge base is full of model numbers and error codes, and search is vector-only. The proper nouns do not match.
- Leaving permission filtering to the merge score. A hard constraint has to filter first.
- Reporting one overall recall gain, without separating code-like queries from plain semantic queries.

## Evidence and sources

- [Reciprocal Rank Fusion (Cormack et al., SIGIR 2009)](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) — official: the RRF formula and the source of k=60
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — official: BM25 covering exact matches that vector search misses, including the TS-999 error-code example
- [BGE-M3 (Chen et al., 2024)](https://arxiv.org/abs/2402.03216v4) — official: one model producing dense, sparse, and multi-vector output
- Evidence note: the method and the formula are from those sources. The choice between BM25 and BGE-M3's sparse path is my judgment.

## Pass criteria

- [ ] Explain, with the book closed, which gap vector search and BM25 each cover
- [ ] Write the RRF formula and say where k=60 comes from
- [ ] Answer the L3 follow-up with recall changes split by query type
