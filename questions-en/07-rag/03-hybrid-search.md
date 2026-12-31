<!-- question-metadata
---
id: RAG-003
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-003/lab.py
asked_in_interviews: 0
source: questions/07-rag/03-hybrid-search.md
---
-->

# Q3. Why combine lexical and vector search?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/03-hybrid-search.md](../../questions/07-rag/03-hybrid-search.md)

## 30-second answer

> Lexical retrieval preserves literal signals such as error codes and identifiers. Dense retrieval can find paraphrases, but either can miss. Hybrid retrieval combines rankings and should be evaluated under a fixed budget. RRF merges ranks without assuming comparable scores; it does not improve every query. Exact identifiers may deserve a dedicated lookup.

## Principle

![RAG-003 — principle diagram](../../assets/diagrams/en/rag-003-hybrid.png)

Editable source: [rag-003-hybrid.excalidraw](../../assets/diagrams/en/rag-003-hybrid.excalidraw).

BM25 scores token matches using frequency, length and inverse document frequency. Dense retrieval ranks by a model's similarity measure. Raw scores may not be on the same scale, so do not add them without calibration.

RRF uses `score(d)=Σ 1/(k+rank_i(d))`; ranks start at 1, absence contributes zero. The original paper found k=60 near-optimal in its experiments, not universally. Weighted variants multiply contributions by tuned route weights.

| Query | Candidate strategy |
|---|---|
| ERR_504 | Exact field or lexical search; dense retrieval adds explanations |
| How do I send clothes back for a refund? | Semantic matches |
| Code plus natural language | Separate routes and fusion, followed by evidence checks |

Counterexample: a correct document ranks first lexically but low on the vector route. Documents scoring well on both can push it out of the fused Top-2. Evaluate by query class; route depth and weights also matter. Apply access and active-version filtering before presenting evidence.

## Runnable Lab

[Mechanism exercise: labs/rag-003](../../labs/rag-003/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/rag-003/lab.py
(cd labs/rag-003 && python3 test_lab.py)
```

Rankings are fixed fixtures; no embedding or BM25 engine runs. The ERR_504 example improves, but in a second fixture the lexical-first A falls outside fused Top-2. Calculate first, then verify.

## Follow-ups

**L1 (concept):** Why use ranks rather than raw scores?
→ Route scores may be incomparable. Rank fusion avoids calibration but discards score magnitude.

**L2 (engineering):** Exact codes fall in the fused list. What next?
→ Evaluate exact lookup or query-aware routing; keep abstention and multi-evidence paths.

**L3 (verification):** How much better is hybrid?
→ Fix tasks, K and access scope. Report recall, evidence coverage and latency separately for literal, semantic and multi-condition queries.

## Common pitfalls

- Assuming RRF helps every query.
- Confusing k=60 with output Top-K.
- Ignoring access or expired candidates.

## Evidence and sources

- [Reciprocal rank fusion (Cormack et al., 2009)](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) — Original formula and empirical choice of k.
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — Public experiments with contextualized chunks, BM25 and reranking; numbers are specific to that setup.
- [BGE-M3 (Chen et al., 2024)](https://arxiv.org/abs/2402.03216) — Supports dense, sparse and multi-vector retrieval.

## Pass criteria

- [ ] Calculate a two-route RRF ranking.
- [ ] Run both an improvement and a regression fixture.
- [ ] Design a per-query-class evaluation.
