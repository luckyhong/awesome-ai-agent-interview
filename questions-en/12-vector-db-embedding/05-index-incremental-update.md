<!-- question-metadata
---
id: VDB-005
volume: Foundations
chapter: Vector databases and embeddings
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-005/lab.py
asked_in_interviews: 0
source: questions/12-vector-db-embedding/05-index-incremental-update.md
---
-->

# Q5. How do you update a vector index when source documents change?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/12-vector-db-embedding/05-index-incremental-update.md](../../questions/12-vector-db-embedding/05-index-incremental-update.md)

Common wording in China: How do you update a knowledge base without downtime? (reported wording; no separate frequency count).

## 30-second answer

> Store document identity, version, position, encoder configuration and access policy for every chunk. Build and validate a complete replacement version, then switch readers to it before retiring old chunks. For deletion, block reads immediately and clean index/cache data. Do not mix versions; incompatible embedding spaces need separate migration.

## Principle

![VDB-005 — principle diagram](../../assets/diagrams/en/vdb-005-version-switch.png)

Editable source: [vdb-005-version-switch.excalidraw](../../assets/diagrams/en/vdb-005-version-switch.excalidraw).

Policy v1 says 30 days; v2 says 7. Deleting v1 first creates a gap. Writing v2 without an active-version filter can retrieve conflicting rules.

One versioned publishing approach:

1. Receive a monotonically versioned change and deduplicate; reject stale events.
2. Stage complete chunks, vectors and access metadata under stable document/version/chunk IDs.
3. Verify count, integrity and sample queries; then switch the active version for that document.
4. New readers use that version; in-flight reads have explicit snapshot scope. Clean old chunks and caches.
5. Deletion blocks access first with a tombstone. Late events must not resurrect it; physically purge copies according to retention policy.

Chunk reuse can save encoding, but cache keys must cover text, encoder, prefix and contextualization configuration. Update permissions and version even when content is unchanged. Cross-store atomic publication needs an application publication transaction, read filter or documented backend mechanism; two successful API calls are not atomicity.

## Runnable Lab

[Mechanism exercise: labs/vdb-005](../../labs/vdb-005/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/vdb-005/lab.py
(cd labs/vdb-005 && python3 test_lab.py)
```

An in-memory version table models publication, not real vector search or concurrent DB transactions. Incomplete v2 leaves v1 active; completed v2 replaces it; stale writes and resurrection after deletion are rejected.

## Follow-ups

**L1 (concept):** Why is append-only indexing dangerous?
→ Stale policy remains eligible. Queries need an explicit active version.

**L2 (engineering):** v3 finishes before v2. How avoid rollback?
→ Compare monotonic versions and expected pointer at publication. Reject stale updates and tombstone resurrection.

**L3 (verification):** How test downtime and freshness?
→ Inject incomplete staging, reads before/after switch, duplicate and out-of-order changes and cached reads after deletion. Track stale leaks, gaps and freshness latency.

## Common pitfalls

- Deleting the active index before backfill.
- Searching all versions after publication.
- Resurrecting deleted data via late events.

## Evidence and sources

- [Qdrant — points](https://qdrant.tech/documentation/manage-data/points/) — Point updates, conditional versions and filtered deletion.
- [Qdrant — collections](https://qdrant.tech/documentation/manage-data/collections/) — Collections and aliases; per-document version pointers are an application design fixture.
- [pgvector — documentation](https://github.com/pgvector/pgvector) — Exact search, HNSW/IVFFlat, filtering and index settings.

## Pass criteria

- [ ] Draw v1/v2 staging, publication and cleanup.
- [ ] Run incomplete staging, stale-event and deletion cases.
- [ ] Identify what distributed migration still needs to prove.
