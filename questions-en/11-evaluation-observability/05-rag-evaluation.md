<!-- question-metadata
---
id: EVL-005
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-005/lab.py
asked_in_interviews: 0
source: questions/11-evaluation-observability/05-rag-evaluation.md
---
-->

# Q5. Which metrics should you use for RAG evaluation?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/05-rag-evaluation.md](../../questions/11-evaluation-observability/05-rag-evaluation.md)

## 30-second answer

> Evaluate retrieval, evidence, generation and downstream outcome separately. Recall@K measures coverage of labeled relevant items; Precision@K measures relevant items in the first K slots; MRR uses first relevant reciprocal rank, and nDCG supports graded relevance. Multi-fact questions need all-required evidence coverage. Faithfulness to sources is not the same as factual correctness if sources are obsolete or false.

## Principle

![EVL-005 — principle diagram](../../assets/diagrams/en/evl-005-rag-metrics.png)

Editable source: [evl-005-rag-metrics.excalidraw](../../assets/diagrams/en/evl-005-rag-metrics.excalidraw)

A certificate query requires evidence {A,B}. Results [C,A,D] at K=3:

- Recall@3=1/2; Precision@3=1/3.
- Reciprocal rank is 1/2 for this query; MRR averages across queries.
- Full necessary evidence coverage fails: B is absent. Even with A first and RR=1, the answer may remain unsupported.

| Stage | Signal |
|---|---|
| Candidates | Recall@N, authorization and active version |
| Rerank and final context | Recall/Precision@K, ranking, complete conditions |
| Answer | Correctness, claim support, citation correctness, abstention |
| Task | Actual user outcome and critical failures such as unauthorized progress change |

If no relevant evidence exists, use an unanswerable subset and abstention metrics. Zero denominators should be explicit NA with valid sample counts. State fixed-slot versus returned-count precision when fewer than K results exist; duplicates do not create more related evidence.

Ragas has context recall, faithfulness and other metrics. Variants may require references, contexts or judge models; names are not formulas, and judge scores are not ground truth.

## Runnable Lab

[Mechanism exercise: labs/evl-005](../../labs/evl-005/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/evl-005/lab.py
(cd labs/evl-005 && python3 test_lab.py)
```

Fixed relevance sets and rankings. No relevant IDs yields None for recall/RR. Precision uses K slots, duplicate IDs count once. RR is per query; aggregate separately.

## Follow-ups

**L1 (concept)**: Does RR=1 mean answerable?
→ No; another required piece may be missing.

**L2 (engineering)**: How score no-relevant-document cases?
→ Recall is NA; evaluate abstention separately.

**L3 (verification)**: How separate rerank and generation contributions?
→ Use fixed candidates and gold evidence controls, then end-to-end tests with denominators.

## Common pitfalls

- Calling one query's RR the mean.
- Treating undefined recall as zero.
- Equating faithfulness with factual truth.

## Evidence and sources

- [Ragas — Available metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) — Context, relevancy and faithfulness metric implementations.
- [RAGAS (Es et al., 2023)](https://arxiv.org/abs/2309.15217) — Original evaluation framework and assumptions.

## Pass criteria

- [ ] Calculate recall, precision, RR and all-evidence coverage.
- [ ] Run duplicates, undefined denominator and multi-evidence cases.
- [ ] Distinguish source faithfulness from factual accuracy.
