<!-- question-metadata
---
id: RAG-006
volume: Foundations
chapter: Retrieval-augmented generation
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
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

# Q6. Your RAG system performs poorly. How do you find the cause?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/07-rag/06-rag-troubleshooting.md](../../questions/07-rag/06-rag-troubleshooting.md)

Frequently asked in China: medium · Common wording in China: The retrieved content is barely relevant. How do you troubleshoot it?

## 30-second answer

> The key is to **locate the problem stage by stage, instead of saying vaguely that "RAG performs poorly"**. Start with one decisive test: put the document that holds the correct answer into the context **by hand**, and see whether the model can answer correctly. If it can, generation is fine, and the problem is in retrieval (the right document was not found). If it still cannot, the problem is in generation (the model did not use the given material correctly). Once you know it is a retrieval problem, check the earlier stages one by one: was the document parsed correctly → did chunking break the meaning → does the embedding fit this domain or language → does retrieval need hybrid search → is reranking missing. This "split in half" approach quickly cuts the search space in half, and in an interview it shows engineering judgment.

## Principle

Start with one split: put the correct passage into the prompt yourself. If the model answers correctly, check retrieval. If it still answers wrong, check generation.

![The split-in-half method for troubleshooting RAG](../../assets/diagrams/rag-006-bisect.png)

Source: [rag-006-bisect.excalidraw](../../assets/diagrams/rag-006-bisect.excalidraw). The figure text is in Chinese.

**Step one: tell a retrieval problem apart from a generation problem**

This is the most important step in the whole process, and the method is simple. Take a few failed cases, **find by hand the passage in the original documents that holds the correct answer, and put it straight into the prompt**. Give that to the model and see whether it answers correctly this time.

- **It answers correctly** → generation is fine, and the problem is in retrieval: the right material was not retrieved. Go on to check the retrieval pipeline.
- **It still answers wrong** → the problem is in generation: even with the right material, the model does not use it well. Check the generation side.

If you skip this step and start tuning chunk size or swapping the embedding model, you may waste time going in the wrong direction.

**Checking the retrieval side, stage by stage, from the start**

1. **Document parsing.** This stage is the easiest to underrate and the easiest to get wrong. A multi-column PDF can be parsed into text in the wrong order, a table can be flattened into a meaningless string, and a scanned file may never have gone through OCR. If the raw text is already wrong at this stage, every later stage is optimizing on a broken base. **How to check: open the parsed plain text and read a few documents yourself, to confirm they are normal content a person can understand.**
2. **Chunking.** Was the correct answer cut across the boundary of two chunks? Is the chunk too large (one chunk mixes several topics, and the meaning is diluted) or too small (needed context is lost)? See [chunking strategies](../../questions/07-rag/02-chunking-strategies.md). **How to check: print the chunk that contains the correct answer, and judge whether it is a complete unit of meaning that can answer the question on its own.**
3. **Embedding model.** Does it fit the current domain and language? A general embedding model trained mostly on English may do clearly worse on Chinese documents in a specialized domain. See [choosing an embedding model](../../questions/12-vector-db-embedding/02-embedding-model-selection.md).
4. **Retrieval method.** Does the query contain proper nouns, model numbers, or error codes, where a literal match matters more than a semantic one? Pure vector search is weak on such queries, and adding BM25 for hybrid search usually helps clearly. See [hybrid search](../../questions/07-rag/03-hybrid-search.md).
5. **Top-K and rerank.** Was the right document actually retrieved, but ranked too low (in the top 20 but not in the top 3)? **How to check: raise K to 50 and see whether the right document is there.** If it is, recall is fine and the problem is ranking, which adding rerank can fix (see [reranking](../../questions/07-rag/04-reranking.md)). Only if it is still missing at 50 is it a real recall problem, and you go back to the earlier steps.

**Checking the generation side**

- **The material is right but the model answers wrong.** The prompt may not clearly require the model to answer only from the given material, so the model mixes in knowledge from its parameters. Or the material may be too much and too mixed, so the key information is buried (the attention dilution problem described in [just-in-time context](../../questions/10-context-engineering/03-just-in-time-context.md)).
- **The model made up content that is not in the material.** This is faithfulness hallucination. Asking the model to cite its sources helps reduce and detect it (see [hallucination](../../questions/01-llm-fundamentals/06-hallucination.md)).
- **Retrieved passages contradict each other.** Outdated and current versions coexist in the knowledge base. This needs fixing at the data-governance level: clean out outdated documents, or tag freshness in metadata so the model prefers the newest.

**Build a measurable basis for troubleshooting.** The methods above locate a single failed case. To judge whether a change helped, use measures such as Recall@K and MRR. See [RAG evaluation](../../questions/11-evaluation-observability/05-rag-evaluation.md). This question is about how to investigate, and that one is about how to measure, which is why they are not merged.

## Diagram

```mermaid
flowchart TB
    S[RAG performs poorly] --> T{Put the right document in by hand: does it answer correctly?}
    T -->|yes| R[Problem is in retrieval]
    T -->|no| G[Problem is in generation]
    R --> R1[1. Was the document parsed correctly]
    R1 --> R2[2. Did chunking cut the meaning]
    R2 --> R3[3. Does the embedding fit the domain / language]
    R3 --> R4[4. Is hybrid search needed]
    R4 --> R5[5. Raise K: recall problem or ranking problem]
    G --> G1[Does the prompt require answering from the material]
    G1 --> G2[Is there so much material that key information is buried]
    G2 --> G3[Is there faithfulness hallucination]
```

## Runnable Lab

`labs/rag-006/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** The user's wording is too far from the document's wording, so retrieval finds nothing. What do you do?
→ Work on the query side. Use one cheap model call to rewrite the colloquial question into wording closer to the documents, or generate several query variants from different angles, retrieve with each, and merge the results. There is also HyDE: have the model first imagine an answer, then retrieve with that imagined text. The imagined answer uses words closer to the real documents. It does not matter if its details are wrong, because retrieval compares semantic neighborhoods.

**L2 (engineering):** The knowledge base has no answer at all. How should the system behave?
→ Say plainly that nothing was found. Do not make something up. Do both layers: on the retrieval side, set a relevance threshold, and treat anything below it as not found; on the prompt side, clearly require the model to say honestly when the material is not enough. In settings such as enterprise customer service, a made-up wrong answer costs far more than saying "I don't know".

**L3 (verification):** Have you actually done this troubleshooting? How many failed cases were there, what share was retrieval and what share was generation, and how much did the metrics move after the fix?
→ Only if you can give these three numbers did you really troubleshoot. If you can only recite a checklist and cannot describe the failure breakdown in your own system, the interviewer will see it with one question.

## Common pitfalls

- Swapping the embedding model as soon as results are poor, without first putting the correct document in by hand.
- The table was already broken at the parsing stage, and you are still tuning chunking parameters.
- Looking only at the final answer, without separating retrieval from generation.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — official: how to measure the retrieval failure rate (1 − recall@20), and measured gains from each added layer
- [HyDE (Gao et al., 2022)](https://arxiv.org/abs/2212.10496) — official: the original paper on retrieval with a hypothetical answer
- Evidence note: the measurement method and HyDE are from primary sources. The split-in-half test and the order of checking each stage are my engineering experience.

## Pass criteria

- [ ] Say, with the book closed, which split-in-half test comes first
- [ ] Check in order: parsing, chunking, retrieval, rerank, generation
- [ ] Use one troubleshooting experience of your own to show which stage was stuck
