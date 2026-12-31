<!-- question-metadata
---
id: VDB-002
volume: Foundations
chapter: Vector databases and embeddings
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/12-vector-db-embedding/02-embedding-model-selection.md
---
-->

# Q2. How do you choose an embedding model? Is higher dimension better?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/12-vector-db-embedding/02-embedding-model-selection.md](../../questions/12-vector-db-embedding/02-embedding-model-selection.md)

## 30-second answer

> An embedding encodes text as a vector for comparison, but dimensionality is not a quality score. Evaluate domain queries and labeled documents across languages, identifiers and lengths, then compare recall, latency and storage. Query and document encoders must share a compatible space; plan migrations when changing them, even if dimensions match.

## Principle

For course search, don't choose solely by public leaderboard position. Gather redacted representative requests and label the required evidence. Separate paraphrases, technical terms and cross-language queries.

| Dimension | Comparison |
|---|---|
| Retrieval quality | Recall@K, MRR and all-required evidence coverage |
| Language and domain | Chinese, English and mixed terms |
| Input contract | Truncation, text length, query/document prefixes |
| Cost | Actual tokens, encoding time, memory and update expense |

One million 768-dimensional float32 vectors occupy about 3.07 GB raw, versus 6.14 GB at 1536 dimensions. Quality does not double. Where supported, shortened embeddings still need evaluation.

Record encoder identity/version/dimension/metric. Backfill a new compatible space, evaluate with its corresponding query encoder, and switch versions together before retiring the old one. Reranking cannot save missing candidates.

## Follow-ups

**L1 (concept):** Can equal-dimensional models be mixed?
→ No. Shape is not compatibility.

**L2 (engineering):** How do you migrate without downtime?
→ Backfill separate indexes, use matching query encoders, switch by version and retain rollback.

**L3 (verification):** How do you show improvement?
→ Hold labels, K, filtering, chunks and generation setup constant. Break down by language and measure cost.

## Common pitfalls

- Replacing task tests with leaderboards.
- Querying old vectors with an incompatible encoder.
- Counting one hit when several facts are necessary.

## Evidence and sources

- [OpenAI — Vector embeddings](https://developers.openai.com/api/docs/guides/embeddings) — Embedding dimensions, normalization and search examples.
- [BGE-M3 (Chen et al., 2024)](https://arxiv.org/abs/2402.03216) — Example of multilingual dense, sparse and multi-vector design.

## Pass criteria

- [ ] Explain embeddings versus source text.
- [ ] Calculate raw storage for two dimensions.
- [ ] Design a labeled set and migration gate for three query classes.
