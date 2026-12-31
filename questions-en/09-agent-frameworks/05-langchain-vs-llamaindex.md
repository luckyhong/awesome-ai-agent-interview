<!-- question-metadata
---
id: FRM-005
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
source: questions/09-agent-frameworks/05-langchain-vs-llamaindex.md
---
-->

# Q5. LangChain or LlamaIndex: how should you build RAG?

`Role track` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/05-langchain-vs-llamaindex.md)

## 30-second answer

> The libraries overlap. LangChain exposes model, tool and retrieval abstractions and works with LangGraph for orchestration. LlamaIndex supplies data processing, indexing, retrieval and workflows. Choose using document characteristics, retrieval quality and orchestration requirements, not labels.

## Principle

A course PDF may contain tables, eligibility conditions and versions. The bottleneck may be parsing, chunking, retrieval recall or missing evidence rather than orchestration.

| Need | Verification starting point |
|---|---|
| Parsing and indexing | Use representative documents; verify tables, headings and metadata |
| Retrieval | Fix relevance labels; compare Recall@k, rankings and tenant filters |
| Generation | Same model, prompt and evidence; test citations and abstention |
| Multistep control | Compare routing, recovery, authorization and cost |

Both can support RAG and agents. LlamaIndex Workflows offers event-driven orchestration; LangChain high-level agents combine with LangGraph. Keep a common `retrieve(query, filters)` contract to compose or migrate. Start with the simplest working chain.

## Follow-ups

**L1 (concept)**：Must RAG use LangChain?
→ No. Ordinary code and model APIs can implement parsing, retrieval and generation.

**L2 (engineering)**：What if one library parses better but orchestrates poorly?
→ Adapt the parser/retriever separately; share schema, versions and evaluation rather than replacing everything.

**L3 (verification)**：What makes a fair comparison?
→ Fix corpus, queries, model, permissions and compute budget; report parsing, retrieval and answer metrics separately, not a selected best query.

## Common pitfalls

- Attributing RAG quality to a brand.
- Combining frameworks with incompatible document fields.
- Failing to pin corpus and evaluation versions.

## Evidence and sources

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — Graph runtime and explicit control flow.
- [LlamaIndex — Concepts](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — Data and workflow abstractions.
- [LlamaIndex — Product overview](https://developers.llamaindex.ai/python/llamaagents/overview/) — Parsing, extraction and workflow composition.

## Pass criteria

- [ ] Draw parsing, indexing, retrieval and generation.
- [ ] Design two retrieval checks each for table PDFs and plain text.
- [ ] Explain why diagnosis precedes switching frameworks.
