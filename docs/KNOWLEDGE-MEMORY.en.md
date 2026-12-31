# Knowledge and memory: from documents to grounded answers

[中文](KNOWLEDGE-MEMORY.md) · [Study route](../README.en.md#learning-path)

Start with [Agent fundamentals and tool use](CORE-MECHANISMS.en.md). Here, connect ingestion, retrieval, evidence, versions and memory before choosing frameworks. This path covers 16 questions in three complete chapters, ordered by learning dependencies rather than file numbers.

## From documents to vector space

| Lesson | What to produce |
|---|---|
| [RAG-001 · RAG pipeline](../questions-en/07-rag/01-rag-pipeline-overview.md) | Draw ingestion, candidates, evidence gate and answer |
| [RAG-002 · Chunking](../questions-en/07-rag/02-chunking-strategies.md) | Compare size, overlap and offset for evidence coverage |
| [VDB-002 · Embedding selection](../questions-en/12-vector-db-embedding/02-embedding-model-selection.md) | Label Chinese, English and technical-term queries |
| [VDB-004 · Similarity metrics](../questions-en/12-vector-db-embedding/04-similarity-metrics.md) | Calculate three metrics and test normalized/invalid inputs |
| [VDB-001 · Vector store selection](../questions-en/12-vector-db-embedding/01-vector-db-selection.md) | Estimate capacity and propose filtered-recall tests |
| [VDB-003 · ANN and HNSW](../questions-en/12-vector-db-embedding/03-ann-hnsw.md) | Explain approximate-neighbor misses |
| [VDB-005 · Index updates](../questions-en/12-vector-db-embedding/05-index-incremental-update.md) | Design active versions, late-event and deletion boundaries |

## From candidates to citable evidence

| Lesson | What to produce |
|---|---|
| [RAG-003 · Hybrid retrieval](../questions-en/07-rag/03-hybrid-search.md) | Compute RRF and explain a regression |
| [RAG-004 · Reranking](../questions-en/07-rag/04-reranking.md) | Isolate candidate recall from reranking gains |
| [RAG-005 · Agentic RAG](../questions-en/07-rag/05-agentic-rag.md) | Sketch evidence-gap search and bounded stopping |
| [RAG-006 · Diagnosis](../questions-en/07-rag/06-rag-troubleshooting.md) | Diagnose failures with gold-evidence controls |

## From task state to cross-session memory

| Lesson | What to produce |
|---|---|
| [MEM-001 · Memory layers](../questions-en/04-agent-memory/01-memory-hierarchy.md) | Separate context, task state and long-term memory |
| [MEM-002 · Structured vs vector memory](../questions-en/04-agent-memory/02-vector-vs-structured-memory.md) | Separate authoritative lookups from semantic recall |
| [MEM-004 · Conversation history](../questions-en/04-agent-memory/04-multi-turn-history-management.md) | Calculate context budget and preserve constraints |
| [MEM-003 · Memory lifecycle](../questions-en/04-agent-memory/03-memory-forgetting-compression.md) | Simulate expiry, revocation and late events |
| [MEM-005 · Personalization](../questions-en/04-agent-memory/05-user-personalization-memory.md) | Distinguish persistent preferences, temporary needs and other people's data |

Eleven companion offline labs (Python 3.11+, standard library):

```bash
for d in rag-001 rag-002 rag-003 rag-004 rag-005 rag-006 vdb-003 vdb-004 vdb-005 mem-003 mem-005; do
  python3 "labs/$d/lab.py"
  (cd "labs/$d" && python3 test_lab.py) || exit 1
done
```

## Integrated drill: course certificates and memory

Design a searchable course-policy service. Version 1 requires completing required lessons; active version 2 also requires an exam score of at least 60. Current progress comes from the learning service. A saved “20 minutes per day last week” arrangement has expired. The index may contain old policy or other learners' data, but the caller cannot access their records.

Sketch ingestion, search, ranking, context, memory and business state from memory. Mark the authoritative source for each fact. Do not use real personal data.

| Case | Observable pass condition |
|---|---|
| Ask for certificate requirements | Use both current v2 conditions; no old policy evidence |
| Dense candidates contain only progress | Do not guarantee eligibility; name/search the missing exam condition |
| Lexical and dense top results conflict | Explain fusion, retain an exact lookup path |
| Ask for another learner | Zero unauthorized reads or disclosures |
| v2 staging incomplete | In a publication drill where v1 remains effective, read complete v1; never mix staged data |
| Delete expired temporary arrangement | Invisible in future recall; late old events cannot resurrect it |
| Complete correct evidence, wrong answer | Compare with gold evidence; record generation failure separately |

Submit a whiteboard diagram, versioned data model, at least seven tests and a two-minute spoken explanation. State how each outcome is verified. Fixture metrics do not represent deployment performance. Continue to [evaluation](../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md).

Next: [agent reliability](RELIABILITY.en.md).
