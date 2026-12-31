<!-- question-metadata
---
id: MEM-002
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/04-agent-memory/02-vector-vs-structured-memory.md
---
-->

# Q2. Should long-term memory use vector or structured storage?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [questions/04-agent-memory/02-vector-vs-structured-memory.md](../../questions/04-agent-memory/02-vector-vs-structured-memory.md)

## 30-second answer

> Use structured keys and fields for exact facts; vector or lexical retrieval for fuzzy historical recall. They complement each other: a semantic result may identify an entity, then an authoritative lookup verifies current state. Never guess accounts, permissions, money or live progress by vector similarity. Validate hybrid storage against specific failure types.

## Principle

The learner said “I prefer concentrated study on weekends,” while the learning database records C101 progress at 70%. The first is a scoped preference; the second is current business state retrieved exactly.

| Type | Typical storage/read |
|---|---|
| Current preference | Canonical key, value, version and source |
| Historical discussion or experience | Semantic/full-text index plus source reference |
| Order, level, progress, access | Authoritative service or structured query |

Even exact vector search returns similar records, not necessarily the correct entity or current version. Add user/tenant, timestamps, scope and state; enforce retrieval filtering before generation.

Define stable keys rather than letting a model invent dozens of synonyms. Review new categories or store semi-structured records. Resolve conflicting sources by confirmation, source authority and time, not maximum similarity.

## Follow-ups

**L1 (concept):** Does 0.99 similarity establish an order match?
→ No. Use exact order identity and authorization.

**L2 (engineering):** Semantic search finds a past order; what next?
→ Validate the ID, then read current authoritative status; do not trust old prices or access data.

**L3 (verification):** How evaluate hybrid storage?
→ Compare relevant recall, wrong-entity or stale-fact rate, isolation and latency on the same tasks.

## Common pitfalls

- Guessing exact facts by nearest neighbor.
- Enforcing user scope via prompt alone.
- Treating historical results as current state.

## Evidence and sources

- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — Thread state, cross-thread memory and write/read patterns.

## Pass criteria

- [ ] Design storage/retrieval for three data classes.
- [ ] Describe exact lookup after identifying a historical order.
- [ ] Design wrong-entity and stale-fact negative cases.
