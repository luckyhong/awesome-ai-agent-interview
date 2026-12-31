<!-- question-metadata
---
id: BKE-003
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-003/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/03-database-and-indexes.md
---
-->

# Q3. Databases, indexes and transaction isolation for agents

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/03-database-and-indexes.md)

## 30-second answer

> Databases persist authoritative business state, receipts and events. B-tree family indexes enable ordered lookup and range scans at write/storage cost. Transactions provide atomic boundaries for related writes; isolation governs concurrent visibility. Neither automatically protects external effects, which need reconciliation and idempotency.

## Principle

Consider tasks(tenant_id, id, status, updated_at) and events(task_id, seq, payload). A composite (tenant_id, updated_at) index may support recent-task queries; unique keys identify one task. Inspect EXPLAIN and actual distributions before adding indexes.

| Mechanism | Example |
|---|---|
| Transaction | Task and pending event committed together |
| Unique constraint | (tenant, operation, key) deduplication |
| Conditional update | WHERE status='queued' AND version=n; check affected rows |
| Isolation | PostgreSQL defaults to Read Committed; InnoDB defaults to Repeatable Read, subject to configuration |

B+ tree leaf ordering benefits scans. InnoDB clusters rows in the primary index; secondary lookups may fetch rows. Other engines differ. Under Read Committed, separate statements can see different committed data. Stronger isolation can cause serialization/conflict retries. Wrapping an HTTP call in SQL does not establish global atomicity.

## Runnable Lab

[Local exercise](../../labs/bke-003/lab.py)

```bash
python3 labs/bke-003/lab.py
(cd labs/bke-003 && python3 test_lab.py)
```

Local SQLite transaction and uniqueness exercise; not PostgreSQL/MySQL isolation verification.

## Follow-ups

**L1 (concept)**：Can vector storage replace a relational database?
→ Depends on capabilities and contracts; similarity search does not establish transaction, ACL or authoritative task state.

**L2 (engineering)**：Two workers claim one task. What now?
→ Atomic conditional update, leases and a monotonic fencing token; reject stale completions.

**L3 (verification)**：How to verify?
→ Create real unique constraints, run concurrent connections, rollback and restart; inspect duplicates and query plans.

## Common pitfalls

- Querying without tenant scope.
- Read-then-write instead of conditional update.
- Assuming local rollback reverses remote effects.

## Evidence and sources

- [PostgreSQL — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — Isolation behavior.
- [MySQL — Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.0/en/innodb-index-types.html) — InnoDB index organization.
- [SQLite — Transactions](https://sqlite.org/lang_transaction.html) — Transaction semantics for local exercise.

## Pass criteria

- [ ] Design a composite index and conditional state update.
- [ ] Run SQLite exercise; distinguish engine isolation semantics.
- [ ] Draw local transaction and external call boundary.
