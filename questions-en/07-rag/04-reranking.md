<!-- question-metadata
---
id: RAG-004
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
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

# Q4. What does reranking do after initial retrieval?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/04-reranking.md](../../questions/07-rag/04-reranking.md)

Frequently asked in China: high · Why rank candidates again?

## 30-second answer

> Initial retrieval finds candidates efficiently; reranking scores a limited set more carefully. A cross-encoder often reads the query and document jointly. Reranking may improve early ranks but cannot recover missing candidates. Tune candidate depth, reranker and context budget together using recall, ranking, evidence sufficiency and latency.

## Principle

For “Can I return an item within 30 days of receipt if the tag is removed?”, a promotional page might mention refunds without the start date or tag condition. Prefer evidence covering the necessary conditions.

Initial retrieval can be lexical, structured, dense or hybrid; it is not necessarily a bi-encoder. Cross-encoders are common rerankers but score query-document pairs, expensive to run over an entire large corpus. Relevance is not correctness: obsolete rules may be written more clearly.

| Measure | What it answers |
|---|---|
| Candidate Recall@N | Did necessary evidence enter? |
| MRR / nDCG@K | Did early ranks improve? |
| Final evidence coverage | Are all required conditions supported? |
| P95 / tokens | Is the budget acceptable? |

First hold candidate lists fixed to isolate reranking, then sweep N and final K. Filter permissions and active versions before ranking and check answerability afterwards.

## Runnable Lab

[Mechanism exercise: labs/rag-004](../../labs/rag-004/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/rag-004/lab.py
(cd labs/rag-004 && python3 test_lab.py)
```

Fixed candidates and keyword scoring demonstrate the candidate boundary, not a cross-encoder benchmark. Predict the 2-candidate versus 4-candidate result and verify.

## Follow-ups

**L1 (concept):** Can a reranker place an absent document first?
→ No. It operates only on candidates.

**L2 (engineering):** Answers remain wrong after reranking. How to debug?
→ Compare candidates, ordered results and the actual context; verify every condition and version.

**L3 (verification):** Is larger N always better?
→ Compare recall, final coverage, P95 and cost on the same data; report latency alongside gains.

## Common pitfalls

- Measuring top rank while ignoring missed candidates.
- Equating relevance with truth or authorization.
- Presenting vendor experiment numbers as local results.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — Public experiments with contextualized chunks, BM25 and reranking; numbers are specific to that setup.
- [Cohere — Rerank](https://docs.cohere.com/docs/rerank) — Query-candidate reranking interface.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Explain the two stages and candidate boundary.
- [ ] Run a promotion and a dropped-candidate case.
- [ ] Design a fixed-candidate and depth-sweep evaluation.
