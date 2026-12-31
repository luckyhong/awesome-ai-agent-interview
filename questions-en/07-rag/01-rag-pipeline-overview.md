<!-- question-metadata
---
id: RAG-001
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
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
-->

# Q1. What does the full RAG pipeline look like?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/01-rag-pipeline-overview.md](../../questions/07-rag/01-rag-pipeline-overview.md)

Frequently asked in China: high · Common wording in China: How does the retrieval pipeline run? How are documents chunked? Why rerank?

## 30-second answer

> Retrieval-augmented generation (RAG) finds external evidence before asking a model to answer. Offline, parse and chunk documents, represent them as vectors or build a lexical index. Online, retrieve permitted relevant passages, optionally rerank them, and provide supported evidence to the model. If evidence is missing, abstain or ask for clarification. Evaluate retrieval and answer fidelity separately.

## Principle

![RAG: indexing, retrieval, evidence checks and answering](../../assets/diagrams/en/rag-001-pipeline.png)

Editable source: [rag-001-pipeline.excalidraw](../../assets/diagrams/en/rag-001-pipeline.excalidraw).

Imagine a refund policy states that returns are allowed for 30 days after receipt and tags must remain attached. It says nothing about refund fees or a warranty. A search for the refund window and a search for refund fees may both retrieve the same policy, but only the former is supported. **Finding the right document is different from finding enough evidence to answer.**

### Offline indexing

| Stage | What it does | Considerations |
|---|---|---|
| Parse documents | Extract usable content from PDFs, pages, and tables | Preserve titles, source and version |
| Chunking | Split by meaning, structure or length | Do not lose qualifying conditions |
| Represent/index | Encode chunks with embeddings, or index keywords | Match the embedding model's distance metric; keep source text |
| Update | Add, replace or remove indexed material | Stale policy must not override current policy |

A vector database is not a requirement for RAG. Small collections can be traversed directly or searched lexically; approximate nearest neighbor (ANN) indexes are an option at larger scale. See [vector similarity metrics (Chinese)](../../questions/12-vector-db-embedding/04-similarity-metrics.md).

### Online answering

1. Understand the query, optionally rewrite or split it, preserving exact identifiers.
2. Enforce user or tenant access at the retrieval boundary. Use lexical, vector or hybrid search; reranking reorganizes candidates but cannot replace authorization.
3. Check passage coverage, version and contradictions. If evidence is insufficient, abstain, ask, or escalate.
4. Generate the answer with specific citations, then validate that cited material supports the claims.

A valid source ID is not proof of support. A document that mentions refunds need not contain a refund fee.

```mermaid
flowchart TB
    D[Documents and metadata] --> I[Parse chunk index]
    Q[User query] --> A[Authorization and query handling]
    I --> S[Retrieve candidates]
    A --> S
    S --> R[Optional reranking]
    R --> E{Evidence covers the question?}
    E -->|Insufficient| H[Abstain or clarify]
    E -->|Sufficient| G[Generate cited answer]
    G --> V[Check support]
```

### When can you skip RAG?

Anthropic's 2024 Contextual Retrieval article suggests considering the whole knowledge base in a prompt, optionally cached, when it is under about 200,000 tokens. That rule of thumb assumes the model window can hold the material and the whole input is appropriate; it is not a universal threshold. Account for access controls, cost, recency, long-context performance and evidence coverage. Compare a simple whole-context baseline with retrieval on the same questions.

## Runnable Lab

[Principle exercise labs/rag-001](../../labs/rag-001/lab.py) uses three fabricated documents, character-overlap retrieval and template answers. No embeddings or model API.

```bash
python3 labs/rag-001/lab.py
cd labs/rag-001 && python3 test_lab.py
```

The Chinese fixture exposes a failure where an unrelated weather query shares one character with a refund policy:

| Query (translated for readability) | Character-overlap baseline | Explicit evidence gate |
|---|---|---|
| Refund window | Refund policy | Refund policy |
| Tomorrow's weather | Wrongly retrieves refund policy | No supporting evidence found |
| Refund fee | Wrongly retrieves refund policy | No supporting evidence found |

English variants of supported and unsupported questions also appear in the guarded fixture. The second approach only accepts a small hand-authored set of answerable intents and abstains on unknown wording. It is not a general semantic retriever or a validated superior RAG algorithm. Add answerable paraphrases and unsupported near misses; hold back some questions for testing before tuning your approach.

## Follow-ups

**L1 (concept):** Can RAG and long context replace each other?
→ Not entirely. Long context controls how much fits; retrieval selects what to include. Small permitted corpora may be simplest as whole context. Large or frequently updated corpora, and user-specific retrieval, benefit from candidate selection. Compare task results and cost.

**L2 (engineering):** Search found the correct document, but an important condition was missing. How do you debug?
→ Inspect parsing, chunk boundaries, candidate coverage, reranking, generation and citation validation. Retrieval can use Recall@K and MRR, plus whether all needed spans were found; generation needs fidelity and correct abstention. Anthropic's published experiment measured top-20 retrieval failure rates of 5.7% for vector baseline, 3.7% for contextual embeddings, 2.9% with contextual BM25, and 1.9% after reranking. These are results under their test conditions, not predictions for your project.

**L2 (engineering):** If authorization leaves no results, should you search the entire corpus and let the model filter it?
→ No. Do not send unauthorized material to the model. Report insufficient accessible evidence and follow the product clarification or escalation policy. Ranking is not authorization.

**L3 (verification):** How do you prove a reduction in unsupported answers?
→ Freeze a task set with needed evidence spans, answerability labels and baseline versions. Report source-hit and evidence-completeness on answerable tasks separately from abstention on unanswerable tasks. Check whether citations actually support claims. Include sample sizes, definitions, failure examples and resource use. Label toy data as synthetic rather than production measurements.

## Common pitfalls

- Assuming the presence of a hit means the answer is known. Try the refund-fee variant.
- Mixing retrieval recall and answer correctness, then optimizing the wrong stage.
- Treating 200,000 tokens as a universal cutoff or a published result as your own improvement.
- Filtering permissions after unauthorized passages already entered the model's context.

## Evidence and sources

- [Lewis et al. — Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401): foundational retrieval-assisted generation research.
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval): long-context alternative and retrieval experiments under specified conditions.
- [OpenAI — Retrieval guide](https://developers.openai.com/api/docs/guides/retrieval): reference for indexing, attribute filters and ranking.
- Refund policies and the gate in this exercise are fabricated examples. Authorization, abstention and metric choices are application-design recommendations.

## Pass criteria

- [ ] Draw the offline and online pipeline, marking permission enforcement and evidence checks.
- [ ] Run the Lab; explain the irrelevant refund hit and design two new failure cases.
- [ ] Explain the difference between finding a document, covering required evidence and generating a faithful answer.
- [ ] Compare full-context, lexical and vector/hybrid retrieval with a fair test.
