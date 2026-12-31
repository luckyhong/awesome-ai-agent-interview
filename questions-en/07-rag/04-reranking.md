<!-- question-metadata
---
id: RAG-004
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/rag-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：RAG 链路 67 位作者 / 82 场，重排是其中常问的一步"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/07-rag/04-reranking.md
---
-->

# Q4. What does reranking do in RAG? Why rank again after the first retrieval?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/07-rag/04-reranking.md](../../questions/07-rag/04-reranking.md)

Frequently asked in China: high · Common wording in China: Why rank again after retrieval?

## 30-second answer

> For speed, the first retrieval (vector search or hybrid search) uses a bi-encoder structure: "encode the query and the document into vectors separately, then compute a similarity". It trades precision for the ability to retrieve a candidate set quickly from a huge collection of documents. Reranking uses a more expensive but more precise model, usually a cross-encoder, which joins the query and the document and encodes them together. It rescores and reorders only the small set of candidates from the first retrieval (for example the top 50), and puts the truly most relevant ones first before they are given to the LLM. It is a two-stage design: "cast a wide net with a cheap method first, then pick carefully with an expensive one".

## Principle

**Why bi-encoder retrieval is not precise enough.** Vector search encodes the query and the document **separately and independently** into vectors, and retrieval only compares the similarity of the two vectors (for example cosine similarity). In this process the query and the document never "meet". When the model encodes the document vector, it has no idea what the query is, so the fine-grained interaction between query and document is lost. The benefit is that document vectors can be computed offline and stored. At retrieval time only the query vector needs to be computed, followed by a vector similarity search. This is extremely fast, and can search millions of documents in milliseconds.

**Why a cross-encoder is more accurate.** The cross-encoder used in the reranking stage takes the query and a candidate document **joined together** as one input. The model can see the token-by-token interaction between the two directly. When judging relevance, it has far more information than a similarity computed between two independent vectors, so it is clearly more precise. The cost is that nothing can be precomputed. Every (query, document) pair has to be computed on the spot, so it cannot be run over the whole document collection. It can only rerank the small candidate set from the first retrieval, tens to a hundred or so documents.

**Why the two-stage design is needed.** If a cross-encoder were run directly over the whole collection, the computation on millions of documents would be unacceptable. If only bi-encoder retrieval were used, with no reranking, the top-K is clearly more likely to contain noise documents that are not relevant enough, which lowers the quality of the final generation. The two-stage structure of "bi-encoder first pass + cross-encoder reranking" is a direct reuse, in RAG, of the layered "retrieval, then ranking" approach from search engines.

**Do you always need reranking?** It is not required. It is an optional improvement with a very good cost-benefit ratio. It can be skipped when latency is extremely sensitive, or when the top-K from the first retrieval is already clean enough, for example when the knowledge base itself is small and covers a single topic. When the knowledge base is large, topics are mixed, and the first retrieval has a lot of noise, adding reranking usually improves the final answer quality clearly. In Anthropic's tests, adding reranking on top of contextual embeddings + BM25 (reranking 150 candidates down to 20) lowered the top-20 retrieval failure rate further, from 2.9% to 1.9%. My own order is the same: when RAG performs poorly, add reranking first. It usually works faster than switching the embedding model.

## Runnable Lab

`labs/rag-004/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** Which rerank models can you choose from now?
→ For hosted APIs, look at Cohere Rerank (the current v5 comes in pro and fast tiers, with a 32k context) and Voyage rerank. For self-hosting, the default is bge-reranker-v2-m3: Apache 2.0, multilingual, and it runs on a single GPU. Jina's reranker takes a listwise approach: it reads the whole candidate list at once and then ranks it. You can also have an LLM do the ranking. It may be more precise, and it is also slower and more expensive. Treat vendor self-reported leaderboards as a rough guide, and test on your own eval set.

**L2 (engineering):** Does ranking look only at relevance? Should freshness and authority be included?
→ Yes, but compute them separately. The cross-encoder handles only semantic relevance. Freshness, source authority, and permissions are business signals: score them separately, then combine. A hard constraint such as permissions must not go into the combination at all. Filter first, then rank.

**L3 (verification):** After you added reranking, how much did the metrics rise? How much latency did it add?
→ You should be able to say: how many candidates were reranked down to how many, the Recall@K or nDCG numbers before and after, how many milliseconds were added to p95 latency, and the cost per thousand queries. Just saying "it got better" does not count as having done it.

## Common pitfalls

- Taking only a few results from the first retrieval and reranking those. If the truly relevant document did not make it into the candidates, reranking cannot recover it.
- Putting permissions or freshness straight into the relevance model. Filter hard constraints first, and score business signals separately before combining.
- Saying results got better, but being unable to give the candidate count, the metric change, and the added latency.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — official: the measured drop in retrieval failure rate from 2.9% to 1.9% after adding reranking (150 candidates → 20)
- [Cohere Rerank docs](https://docs.cohere.com/docs/rerank) — official: the current model tiers and context length
- Evidence note: the two-stage principle and the measured numbers are from primary sources. The order of adding reranking before switching the embedding model is my experience.

## Pass criteria

- [ ] Explain, with the book closed, why ranking happens again after the first retrieval
- [ ] Say that reranking cannot recover a document that was not retrieved
- [ ] Answer the L3 follow-up with the candidate count, and the metrics and latency before and after
