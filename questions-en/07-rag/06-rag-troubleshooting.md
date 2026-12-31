<!-- question-metadata
---
id: RAG-006
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 30 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/07-rag/06-rag-troubleshooting.md
---
-->

# Q6. How do you diagnose weak RAG results?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/06-rag-troubleshooting.md](../../questions/07-rag/06-rag-troubleshooting.md)

Frequently asked in China: medium · How do you debug irrelevant or incomplete retrieval?

## 30-second answer

> Freeze a failed query and its trace. Check source availability, parsing, authorization, candidate retrieval, ranking, final context and grounded generation. Supplying verified complete evidence under the same generation setup is a useful counterfactual, but one correct answer does not establish that generation is always fine. Retrieval and generation problems can coexist.

## Principle

![RAG-006 — principle diagram](../../assets/diagrams/en/rag-006-bisect.png)

Editable source: [rag-006-bisect.excalidraw](../../assets/diagrams/en/rag-006-bisect.excalidraw).

Keep a reproducible failure trace with the query, currently valid accessible documents, candidate IDs, rerank order, actual context and answer. Redact sensitive data.

| Counterfactual | Likely issue to investigate |
|---|---|
| Source never existed | Coverage or unanswerable question |
| Source exists but parser loses a column/condition | Parsing, table extraction or chunking |
| Evidence absent from candidates | Filters, index, embeddings or query |
| Evidence retrieved but absent from context | Ranking, K, deduplication or budget |
| Complete evidence but wrong answer | Generation, prompt, citations or evaluator |
| Gold evidence works; real context fails | Retrieval/context influence; robustness to noise still needs testing |

An oracle is verified ideal evidence, not a production retriever. Repeat same-query runs and distinguish correct abstention, missing evidence and ungrounded answers. If HyDE generates hypothetical text for search, that text is not evidence.

Repair obvious missing data first where applicable, isolate variables with counterfactual tests and finish with end-to-end regression.

## Runnable Lab

[Mechanism exercise: labs/rag-006](../../labs/rag-006/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/rag-006/lab.py
(cd labs/rag-006 && python3 test_lab.py)
```

Fixed retrieval and a scripted generator simulate missing evidence, failure with gold material, both, and success. The oracle is a diagnostic control, not a measured LLM accuracy.

## Follow-ups

**L1 (concept):** Does success with the gold document prove retrieval is at fault?
→ It narrows the investigation; inspect real context and robustness too.

**L2 (engineering):** Two documents conflict. How to diagnose?
→ Check effective versions and actual supplied context; don't hide governance issues by changing models.

**L3 (verification):** How do you establish a fix?
→ Use the same held-out tasks to measure retrieval, evidence coverage and faithfulness; include unresolved cases and abstention.

## Common pitfalls

- Forcing a retrieval versus generation diagnosis.
- Using obsolete evidence as oracle.
- Citing hypothetical retrieval text as evidence.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — Public experiments with contextualized chunks, BM25 and reranking; numbers are specific to that setup.
- [OpenAI — Retrieval guide](https://developers.openai.com/api/docs/guides/retrieval) — Reference for indexing, retrieval and attribute filtering.
- [HyDE (Gao et al., 2022)](https://arxiv.org/abs/2212.10496) — Hypothetical-document retrieval method, not evidence.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Draw the stage-by-stage diagnosis.
- [ ] Use the lab to compare missing evidence, generation failure and both.
- [ ] Design an end-to-end test including abstention.
