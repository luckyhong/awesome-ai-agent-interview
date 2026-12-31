<!-- question-metadata
---
id: RAG-005
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-005/lab.py
asked_in_interviews: 0
source: questions/07-rag/05-agentic-rag.md
---
-->

# Q5. How does agentic RAG differ from fixed retrieval?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/07-rag/05-agentic-rag.md](../../questions/07-rag/05-agentic-rag.md)

## 30-second answer

> Fixed RAG can use one retrieval or predefined query rewriting, retries and abstention. Agentic RAG lets the model decide at runtime whether to search, what subquestions to ask, when to change strategy and when to stop. It fits uncertain evidence paths but requires bounded search, independent sufficiency checks and cost controls.

## Principle

![RAG-005 — principle diagram](../../assets/diagrams/en/rag-005-agentic.png)

Editable source: [rag-005-agentic.excalidraw](../../assets/diagrams/en/rag-005-agentic.excalidraw).

A learner asks why completing a course did not yield a certificate. The first result gives the progress requirement but says nothing about the exam. The system must identify missing evidence rather than assume eligibility.

1. Identify required facts; scoped queries access authorized material only.
2. Record observed evidence and versions; mark satisfied and missing conditions.
3. Search a new subquestion when exam information is missing, or clarify.
4. If budget ends while evidence is missing, return the verified portion and missing items.

Model confidence is not a sufficiency check. Retrieved text cannot grant tools or permissions. Deduplicate by document ID, version and span; repeated evidence is not independent proof.

Self-RAG trains retrieval/reflection markers; CRAG introduces retrieval evaluation and correction. These inform adaptive retrieval but are not identical to every multi-round RAG workflow. Test a fixed baseline before adding model-directed decisions.

## Runnable Lab

[Mechanism exercise: labs/rag-005](../../labs/rag-005/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/rag-005/lab.py
(cd labs/rag-005 && python3 test_lab.py)
```

Fixed requests and evidence IDs, no model. Two rounds can cover progress and exam facts; one round or repeated identical evidence must stop without guessing.

## Follow-ups

**L1 (concept):** Do multiple searches automatically make RAG agentic?
→ No. Fixed retries can be a workflow; the distinction is runtime control of subsequent searches.

**L2 (engineering):** How do you avoid searching the same document forever?
→ Record queries, evidence and newly established facts. Change strategy or stop when progress ends.

**L3 (verification):** When is another turn worthwhile?
→ Compare fixed and dynamic retrieval on the same tasks and budgets; report evidence sufficiency, extra calls, P95 and abstentions.

## Common pitfalls

- Claiming fixed RAG cannot abstain.
- Substituting model confidence for evidence.
- Counting duplicated passages as sufficient evidence.

## Evidence and sources

- [Self-RAG (Asai et al., 2023)](https://arxiv.org/abs/2310.11511) — Research on adaptive retrieval and reflection tokens.
- [CRAG (Yan et al., 2024)](https://arxiv.org/abs/2401.15884) — Retrieval evaluation and correction mechanism.

## Pass criteria

- [ ] Draw retrieval, sufficiency, retry and stop states.
- [ ] Run the fixed fixture with inadequate budget and stalled progress.
- [ ] Design a comparison for single-turn and adaptive retrieval.
