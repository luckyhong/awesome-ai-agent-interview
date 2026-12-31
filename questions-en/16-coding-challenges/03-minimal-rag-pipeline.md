<!-- question-metadata
---
id: COD-003
volume: Foundations
chapter: Coding challenges
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-003/lab.py
asked_in_interviews: 0
source: questions/16-coding-challenges/03-minimal-rag-pipeline.md
---
-->

# Q3. Implement minimal retrieval for a RAG pipeline

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/16-coding-challenges/03-minimal-rag-pipeline.md)

## 30-second answer

> Chunk documents offline and build an index in one feature space. Online, vectorize the query, rank by similarity and abstain when evidence is weak or absent. Generation uses authorized evidence and verifies citations against the answer.

## Principle

No external model: split CJK characters and other words, count sparse term frequencies, and compute cosine as dot product divided by both norms. Windows are in characters, not tokens; overlap must be smaller than size. A refund query should retrieve the refund material; ZXQW returns no hits, not K zero-score distractors.

This is lexical retrieval, not semantic embedding or answer generation. In production, filter by tenant and authorization, use compatible embedding versions, retain chunk and document version IDs, and calibrate the threshold on a validation set.

## Runnable Lab

Implement first without looking at the reference; then compare against the local code and tests.

[Reference implementation](../../labs/cod-003/lab.py)

```bash
python3 labs/cod-003/lab.py
(cd labs/cod-003 && python3 test_lab.py)
```

Actual chunking and sparse cosine with abstention; no generation.

## Follow-ups

**L1 (concept)**：Why the same embedding version?
→ Distances across incompatible spaces are not meaningful.

**L2 (engineering)**：How choose K?
→ Measure retrieval recall, distractors and context budget by query slice.

**L3 (verification)**：How test unsupported queries?
→ Abstain for zero vectors, unrelated terms and empty indexes.

## Common pitfalls

- Calling term frequency semantic retrieval
- confusing characters and tokens
- equating retrieval hits with answer correctness.

## Evidence and sources

- [RAG paper](https://arxiv.org/abs/2005.11401v4)
- [LangChain chunking](https://docs.langchain.com/oss/python/langchain/chunking)
- [Recursive splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter)

## Pass criteria

Implement chunking, cosine and filtered Top-K. Add a paraphrase and a long distractor; record hits and failures and explain the sparse method's limits.
