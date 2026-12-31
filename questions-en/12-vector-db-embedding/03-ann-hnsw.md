<!-- question-metadata
---
id: VDB-003
volume: Foundations
chapter: Vector databases and embeddings
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-003/lab.py
asked_in_interviews: 0
source: questions/12-vector-db-embedding/03-ann-hnsw.md
---
-->

# Q3. Why use ANN and how does HNSW work?

`Foundations` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/12-vector-db-embedding/03-ann-hnsw.md](../../questions/12-vector-db-embedding/03-ann-hnsw.md)

## 30-second answer

> Exact nearest neighbors compare every eligible candidate; ANN inspects fewer candidates in exchange for possible misses. HNSW builds a multilayer proximity graph: navigate sparse upper levels toward a region, then explore candidates at denser lower levels. M, ef_construction and ef_search affect build cost, memory and query effort. Compare against exact results under the same filter.

## Principle

![VDB-003 — principle diagram](../../assets/diagrams/en/vdb-003-hnsw.png)

Editable source: [vdb-003-hnsw.excalidraw](../../assets/diagrams/en/vdb-003-hnsw.excalidraw).

Sparse upper layers use fewer nodes and longer links. The bottom layer contains the data points and neighbor links. Search starts at an entry point, follows improving distances, descends layers and expands a candidate queue at the bottom. It is not simply cluster assignment, and does not guarantee strict O(log N).

| Parameter | Intuition |
|---|---|
| M | Connection count; usually extra memory and build work when increased |
| ef_construction | Build-time candidate exploration |
| ef_search | Query candidate exploration; possible recall gains at extra cost |
| K | Requested result count, not search budget |

Exact Top-5 [A,B,C,D,E] and ANN [A,B,C,F,G] overlap in 3, yielding 60% ANN Recall@5. This is vector-neighbor recall, not business evidence recall. Keep eligibility and metric fixed.

Exact scans may win on small or highly selective data. Measure disk, build time, and update behavior too.

## Runnable Lab

[Mechanism exercise: labs/vdb-003](../../labs/vdb-003/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/vdb-003/lab.py
(cd labs/vdb-003 && python3 test_lab.py)
```

A toy layered routing fixture with predefined entry neighborhoods, not HNSW or a speed benchmark. Includes both an exact match and an approximate miss.

## Follow-ups

**L1 (concept):** Does approximate search always return the true nearest?
→ No; search effort matters.

**L2 (engineering):** Increasing ef_search still misses?
→ Check filters, index content, metric and encoder. Compare exact neighbors query by query.

**L3 (verification):** How tune parameters?
→ Sweep on the same data, measure exact-relative recall, P95, build time and memory. Evaluate business relevance separately.

## Common pitfalls

- Calling a layered toy search HNSW.
- Equating ANN recall with evidence recall.
- Promising uniformly faster and more accurate settings.

## Evidence and sources

- [HNSW (Malkov & Yashunin, 2018)](https://arxiv.org/abs/1603.09320) — Original hierarchical navigation and neighbor selection.
- [pgvector — documentation](https://github.com/pgvector/pgvector) — Exact search, HNSW/IVFFlat, filtering and index settings.

## Pass criteria

- [ ] Draw upper-to-lower layer navigation.
- [ ] Compute 3/5 and reproduce an approximate miss.
- [ ] Explain the two different recall metrics.
