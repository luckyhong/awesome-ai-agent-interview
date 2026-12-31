---
id: RAG-001
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-29
half_life_days: 180
lab: labs/rag-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：67 位作者 / 82 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/07-rag/01-rag-pipeline-overview.md
---

# Q1. What does the full RAG pipeline look like?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/07-rag/01-rag-pipeline-overview.md](../../questions/07-rag/01-rag-pipeline-overview.md)

Frequently asked in China: high · Common wording in China: How does the retrieval pipeline run? How are documents chunked? Why rerank?

## 30-second answer

> RAG (Retrieval-Augmented Generation) has two lines. Offline **index building**: documents → chunking → embedding → store in a vector database. Online **retrieve, then generate**: embed the user question → retrieve related chunks → optional rerank → put those chunks in the prompt → the model answers from them. The point is that the answer can be checked against a source, hallucination goes down, and private knowledge does not have to be fine-tuned into the weights.

## Principle

**Offline (build the index):**

1. **Parse the documents.** Turn PDF, Word, or web pages into plain text. This step is easy to underrate. Parse quality sets the ceiling. If tables or multi-column layout come out wrong, the later steps cannot recover.
2. **Chunking.** Split long documents into pieces small enough to retrieve. The split strategy changes retrieval precision. See [chunking strategies](../../questions/07-rag/02-chunking-strategies.md).
3. **Embedding.** An embedding model turns each chunk into a list of numbers. Texts with similar meaning get similar lists.
4. **Index.** Store the vectors in a vector database and build an ANN (approximate nearest neighbor) index. ANN trades exactness for speed. It does not guarantee the true nearest item every time. See the [vector DB category](../../questions/12-vector-db-embedding/).

**Online (retrieve, then generate):**

1. **Query processing.** Optional rewrite or expansion: turn a colloquial question into a form that retrieves better, or split it into sub-queries.
2. **Retrieve.** Vector search returns the top-K chunks. In practice this is often combined with keyword search (BM25, which scores by whether a word appears and how often) as **hybrid search**, because pure vector search is weak on exact keywords and proper nouns. See [hybrid search](../../questions/07-rag/03-hybrid-search.md).
3. **Rerank, a second and more careful sort (optional, usually worth it).** A more precise, more expensive model reorders the first-pass hits so the truly relevant chunks come first. See [reranking](../../questions/07-rag/04-reranking.md).
4. **Generate.** Put the chosen chunks into the prompt, usually with source labels. The model answers from those chunks, and ideally can cite where a claim came from.

**The problem RAG is for.** Weights freeze the knowledge that was in training. They do not cover private data or data that changes. Fine-tuning is expensive and hard to repeat often. RAG keeps knowledge in an external store you can search. The model reasons and summarizes from the material it was given. Updating knowledge means updating the index, not retraining the model.

**One counter-intuitive line first.** If the knowledge base is small, do not start with RAG. Anthropic's rule of thumb is: under about 200,000 tokens (about 500 pages), putting the full text in the prompt with caching is simpler and more accurate. RAG is complexity worth paying when the knowledge base does not fit, or changes too often.

## Diagram

The top four steps build the index offline. The bottom four run when a user asks. Step 6, retrieval, reads the index built above.

![RAG: offline index and online question answering](../../assets/diagrams/rag-001-pipeline.png)

Source: [rag-001-pipeline.excalidraw](../../assets/diagrams/rag-001-pipeline.excalidraw). The figure text is in Chinese.

```mermaid
flowchart TB
    subgraph Offline["Offline: build the index"]
        D[Raw documents] --> P[Parse]
        P --> C[Chunk]
        C --> EM[Embed]
        EM --> VDB[(Vector database)]
    end

    subgraph Online["Online: retrieve, then generate"]
        Q[User question] --> QR[Rewrite / expand]
        QR --> RT[Retrieve top-K]
        VDB --> RT
        RT --> RR[Rerank]
        RR --> CTX[Assemble context]
        CTX --> LLM[Model answers]
    end
```

## Runnable Lab

`labs/rag-001/lab.py` has no third-party dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** Can RAG and a long context window replace each other?
→ Not completely. A long window answers "how much can I stuff in at once". RAG answers "how do I pull the small relevant piece out of a large store". Even a large window makes stuffing the whole knowledge base expensive, and unrelated noise dilutes attention. My habit is to combine them: retrieve a slightly wider candidate set, then let a long-context model pull the useful part out of the larger chunks.

**L2 (engineering):** How do you evaluate a RAG system?
→ Split the eval. Do not mix the two sides. Retrieval: Recall@K and MRR — did the relevant chunk come back, and at what rank. Generation: faithfulness — did the answer stay inside the material, and are the citations right. Mix them, and you cannot tell whether retrieval or generation failed. Anthropic published a reference set of top-20 retrieval failure rates: vector only 5.7%; add Contextual Embeddings, 3.7%; add Contextual BM25, 2.9%; add rerank, 1.9%. Each layer helps. That is the order I use when ranking optimizations. Do not quote 2.9% for "contextual retrieval" alone — that step has not yet added BM25.

**L3 (verification):** You said RAG reduced hallucination. By how much, and how did you measure it?
→ You need: how many items in the test set, who labeled them, whether the baseline was the bare model or the previous version, and how hallucination was defined and judged (human spot check, or automatic citation check). If you cannot give the denominator, "reduced hallucination" is a slogan.

## Common pitfalls

- Using RAG when the knowledge base is small. Under about 200,000 tokens, the full text plus caching is often simpler.
- Quoting the 3.7% for Contextual Embeddings as 2.9%. The 2.9% also includes Contextual BM25.
- Evaluating retrieval and generation together, so when something breaks you cannot tell which part failed.

## Evidence and sources

- [RAG paper (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401) — official: the original RAG proposal
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — official: the under-200k-token rule of thumb; failure rate 5.7% → 3.7% (Contextual Embeddings) → 2.9% (plus Contextual BM25) → 1.9% (plus rerank)
- Evidence note: the pipeline and the numbers are from primary sources. Widening the candidate set and handing it to a long-context model is my own engineering tradeoff.

## Pass criteria

- [ ] Draw the offline index-building line and the online question-answering line with the book closed
- [ ] Explain when you should not use RAG
- [ ] Answer the L3 follow-up with the denominator behind a hallucination or recall number
