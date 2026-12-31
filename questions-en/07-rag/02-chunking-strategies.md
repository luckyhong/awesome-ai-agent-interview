<!-- question-metadata
---
id: RAG-002
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：RAG 链路 67 位作者 / 82 场，切分是其中常问的一步"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/07-rag/02-chunking-strategies.md
---
-->

# Q2. How do you choose a chunking strategy?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/02-chunking-strategies.md](../../questions/07-rag/02-chunking-strategies.md)

Frequently asked in China: high · How do you split documents, and why that size?

## 30-second answer

> Chunking should make evidence easy to retrieve without breaking the conditions needed to answer. Start from natural boundaries, such as headings, paragraphs and tables, then bound length by model and context budget. Overlap may preserve boundary evidence but adds duplication and index cost. Compare evidence coverage, recall, grounded answers and cost on your own queries rather than memorizing a token count.

## Principle

A certificate policy says both “finish required lessons” and “score at least 60 on the exam.” Retrieving only the former may be relevant but insufficient.

| Strategy | Benefit | Risk |
|---|---|---|
| Fixed token window | Simple bounds | Splits conditions or table rows |
| Structural / recursive | Keeps headings, splits oversized sections | Depends on parsing quality |
| Semantic | Attempts to locate topic changes | Extra computation; boundary errors |
| Retrieve children, expand parents | Focused retrieval and context | Oversized or unauthorized parent text |

Keep version, position and parent heading. Contextual Retrieval adds chunk-specific background before indexing; Late Chunking embeds longer context before pooling each chunk. They are distinct techniques.

**Overlap calculation:** a 100-token window with 20 overlap has stride 80; a 1,000-token document needs about 13 windows, with a partial last window. Count actual tokens and duplicated evidence. Offsets can change coverage.

Label evidence spans, fix model and retrieval budget, and sweep size/overlap on the same questions. Report Recall@K, necessary-evidence coverage and redundancy.

## Runnable Lab

[Mechanism exercise: labs/rag-002](../../labs/rag-002/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/rag-002/lab.py
(cd labs/rag-002 && python3 test_lab.py)
```

The fixture ranks whitespace-tokenized text by query-word density and reports answer-key coverage, not vector retrieval or answer correctness. Run the size sweep, then shift the answer boundary: the same 30-word setting can lose conditions. Overlap is not a guarantee. At offset 0, 30/0 gives 100% and 30/10 gives 67%; at offset 25, the same settings give 50% and 100%. These are keyword-coverage values of the winning chunk only.

## Follow-ups

**L1 (concept):** Are smaller chunks always better?
→ No. Focused retrieval trades off against complete conditions.

**L2 (engineering):** What if a table is split?
→ Fix parsing, preserve labels and row context, then adjust length. Check access when expanding parents.

**L3 (verification):** How would you prove overlap helps?
→ Compare offsets, recall and evidence coverage under a fixed budget on the same tasks. Report duplicated tokens.

## Common pitfalls

- Equating a document hit with sufficient evidence.
- Assuming overlap always helps.
- Expanding parents across versions or access boundaries.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — Public experiments with contextualized chunks, BM25 and reranking; numbers are specific to that setup.
- [Late Chunking (Günther et al., 2024)](https://arxiv.org/abs/2409.04701) — Long-context encoding followed by chunk pooling.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Design splits for a table and conditional policy.
- [ ] Run size, overlap and offset counterexamples.
- [ ] Specify metrics for a fair comparison.
