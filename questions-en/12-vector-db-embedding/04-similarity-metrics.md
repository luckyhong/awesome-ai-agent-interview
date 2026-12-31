<!-- question-metadata
---
id: VDB-004
volume: Foundations
chapter: Vector databases and embeddings
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-004/lab.py
asked_in_interviews: 0
source: questions/12-vector-db-embedding/04-similarity-metrics.md
---
-->

# Q4. How do cosine similarity, dot product and Euclidean distance differ?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/12-vector-db-embedding/04-similarity-metrics.md](../../questions/12-vector-db-embedding/04-similarity-metrics.md)

## 30-second answer

> Cosine uses direction: divide the dot product by the two nonzero norms. Dot product also reflects magnitude; Euclidean distance measures spatial separation. Higher cosine/dot product and lower Euclidean distance indicate nearer results. With unit vectors the orderings agree; without normalization they may differ. Follow the model's metric contract for indexing and querying.

## Principle

Let q=(1,0), A=(3,0), B=(1,1).

| Formula | A | B |
|---|---:|---:|
| Dot q·x | 3 | 1 |
| Cosine q·x/(‖q‖‖x‖) | 1 | 0.707… |
| Euclidean ‖q−x‖ | 2 | 1 |

A wins by direction; B wins by Euclidean distance. For unit-normalized q and x, cosine equals dot and squared Euclidean distance is `2−2(q·x)`, so ranking agrees, subject to tie handling.

A zero vector has no defined cosine direction; mismatched dimensions and nonfinite values are invalid. A vector DB may return cosine distance rather than similarity, so verify score direction. Recalibrate thresholds after encoding/normalization changes. A cosine score of 0.8 has no universal business meaning.

## Runnable Lab

[Mechanism exercise: labs/vdb-004](../../labs/vdb-004/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/vdb-004/lab.py
(cd labs/vdb-004 && python3 test_lab.py)
```

Compute the three measures for A/B and verify order after normalization. New tests cover zero norm, mismatched dimension and nonfinite values.

## Follow-ups

**L1 (concept):** Why do unit-vector rankings agree?
→ Derive monotonic equivalence from squared distance.

**L2 (engineering):** What about zero vectors?
→ Reject undefined cosine and diagnose encoding/input, rather than invent a score.

**L3 (verification):** Why not copy a threshold?
→ Calibrate on labeled positives and negatives under your model and data; report misses and false hits.

## Common pitfalls

- Silently truncating mismatched dimensions with zip.
- Dividing by a zero norm.
- Sorting cosine distance in the wrong direction.

## Evidence and sources

- [OpenAI — Vector embeddings](https://developers.openai.com/api/docs/guides/embeddings) — Embedding dimensions, normalization and search examples.
- [pgvector — documentation](https://github.com/pgvector/pgvector) — Exact search, HNSW/IVFFlat, filtering and index settings.

## Pass criteria

- [ ] Compute the three scores for q, A and B.
- [ ] Run normalized ranking and invalid-input cases.
- [ ] Define positive/negative calibration labels.
