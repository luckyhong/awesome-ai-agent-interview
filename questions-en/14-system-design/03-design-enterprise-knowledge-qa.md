<!-- question-metadata
---
id: SYS-003
volume: Distinction
chapter: System design
tracks: [agent, application, fde, platform, on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：从零设计 Agent 11 位作者 / 11 场，场景里包括企业知识库"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/14-system-design/03-design-enterprise-knowledge-qa.md
---
-->

# Q3. Design an enterprise knowledge Q&A service

`Distinction` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/03-design-enterprise-knowledge-qa.md)

China interview survey: low · See sample scope in the source notes.

## 30-second answer

> Start with the data lifecycle: authorized ingestion, parsing/chunking, versioned index publication, access-constrained retrieval, sufficient evidence and feedback. Enterprise RAG hinges on permission changes, document updates and verifiable evidence.

## Principle

Example: a certification policy has v1 and v2; some documents are departmental. Persist document ID, version, tenant, visibility, chunk ID, source location and validity. Stage and verify an updated index before publishing. On deletion, block reads first and clean underlying stores; late events must not resurrect data.

| Stage | Checks |
|---|---|
| Ingest | Content quality, ownership, version and access |
| Retrieve | Lexical + vector candidates within trusted ACL; recheck before disclosure |
| Rank | Reranker sees only authorized candidates |
| Answer | Necessary evidence coverage and citation location; clarify gaps/conflicts |
| Feedback | Relevance, answer correctness, permissions and update lag |

Assume 100,000 documents, 20 chunks each, 768-dimensional float32: 2M × 768 × 4 ≈ 6.144 GB of raw vectors, excluding graph, text, metadata, replicas and logs. With 1% daily document updates and 20 chunks each, re-embed roughly 20,000 chunks/day. Measure real distributions and spikes.

Answer cache keys need tenant, ACL/document revision, model and prompt config. Revoked access must block even when a cache hits. Isolation precedes latency optimization.

![Design an enterprise knowledge Q&A service](../../assets/diagrams/en/sys-003-enterprise-rag.png)

[Editable source](../../assets/diagrams/en/sys-003-enterprise-rag.excalidraw)

## Follow-ups

**L1 (concept)**：Why not apply permissions only to final output?
→ Unauthorized candidates may already reach a model, logs or third party. Restrict retrieval and read paths first.

**L2 (engineering)**：What if indexing is half complete?
→ Read the published version or report unavailability; switch after validation. Deletion/revocation blocks first.

**L3 (verification)**：How is it verified?
→ Use fixed queries, relevance labels, required evidence, deletion and revocation failures. Report retrieval, answer, latency and authority metrics separately.

## Common pitfalls

- Mixing old and new policy indices.
- Sharing semantic cache across tenants.
- Equating citation with correct policy.

## Evidence and sources

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — Retrieval design on specific corpora; gains are not universal.
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — Resource estimates and constraints; examples here are hypothetical.
- [China interview survey notes](../../interviews/china-hot/SOURCES.md); not real reports submitted here.

## Pass criteria

- [ ] Draw write, read and authorization paths.
- [ ] Calculate raw vector capacity and update volume.
- [ ] Create revocation/cache and stale-policy regression cases.
