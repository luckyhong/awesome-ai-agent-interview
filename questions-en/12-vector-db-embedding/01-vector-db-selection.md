<!-- question-metadata
---
id: VDB-001
volume: Foundations
chapter: Vector databases and embeddings
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/12-vector-db-embedding/01-vector-db-selection.md
---
-->

# Q1. How do you select a vector database?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/12-vector-db-embedding/01-vector-db-selection.md](../../questions/12-vector-db-embedding/01-vector-db-selection.md)

## 30-second answer

> Start with workload constraints: vector count, dimensions, writes, concurrency, filter selectivity, latency and recall goals, plus existing infrastructure and team capacity. If PostgreSQL is already available, benchmark pgvector first; compare specialist or managed services when sharding, isolation or operations require it. There is no universal row-count cutoff.

## Principle

![VDB-001 — principle diagram](../../assets/diagrams/en/vdb-001-selection.png)

Editable source: [vdb-001-selection.excalidraw](../../assets/diagrams/en/vdb-001-selection.excalidraw).

A lower-bound estimate: one million 768-dimensional float32 embeddings require 1,000,000 × 768 × 4 bytes, about 3.07 GB (2.86 GiB). Add payloads, indexes, WAL, replicas and headroom for a real deployment.

| Option | Strength | Test |
|---|---|---|
| Exact scan | Quality reference; may suffice at small scale | Latency and concurrency |
| PostgreSQL + pgvector | Business data and vector updates can share transactions | Selective filters, build time, workload interference |
| Dedicated vector store | Independent scaling and index controls | Consistency, update/delete and tenant isolation |
| Managed service | Less infrastructure operation | Cost, limits, residency and exit plan |

The full-corpus query and a selective tenant query may have very different candidate counts. Enforce access in retrieval, not by relying on a model to refuse after private data was retrieved. Compare approximate results against exact search under the same filter.

## Follow-ups

**L1 (concept):** Does a million vectors require a dedicated store?
→ No. Test the existing system against workload and service objectives.

**L2 (engineering):** Fewer than K results after filtering?
→ Check eligible count versus approximate misses. Tune index/search budget or partitioning, never access scope.

**L3 (verification):** How do you justify the choice?
→ Compare the same corpus and filter distribution on recall, latency, write freshness, cost and operations.

## Common pitfalls

- Selecting by row count alone.
- Using raw vectors as total storage.
- Widening tenant access to fill K.

## Evidence and sources

- [pgvector — documentation](https://github.com/pgvector/pgvector) — Exact search, HNSW/IVFFlat, filtering and index settings.
- [Qdrant — payload](https://qdrant.tech/documentation/concepts/payload/) — Structured payloads and filtering indexes.

## Pass criteria

- [ ] Compute the storage floor and list overhead.
- [ ] Design workloads at three filter selectivities.
- [ ] Define exact vs approximate evaluation.
