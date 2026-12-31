<!-- question-metadata
---
id: BKE-012
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-012/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/12-backend-system-design-drill.md
---
-->

# Q12. System design drill: build a durable agent task platform

`Foundations` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/12-backend-system-design-drill.md)

## 30-second answer

> A task is a durable state machine, not an HTTP connection. Authenticate, limit and atomically create it; decouple scheduling and execution. Use leases and fencing tokens to reject stale workers, reconcile effects and receipts, and persist events for progress replay. Cancellation, failure, unknown outcome and success have separate meanings.

## Principle

Requirements: minute-long course reports, disconnect-safe submission, progress and cancellation. BKE-011 assumes 50k daily tasks, 2.315/s peak regime, mean in-flight 208; if entirely execution time with measured 20 slots and 1.5 headroom, roughly 16 workers. Not a deployment promise.

| Layer | Responsibility |
|---|---|
| API | Auth, tenant authorization, idempotent creation, 202 + ID |
| DB/queue | Small database queue or transactional outbox for separate broker |
| Worker | Claim versioned lease; pre-authorize and deduplicate operation; fence stale completion |
| State/events | queued → running → succeeded/failed/canceled; reclaim running with higher version |
| Progress/results | Authorized independent status and cursor; object storage for private files |
| Operations | Quotas, telemetry, rollout, recovery, retention |

Cancel does not undo effects. If effects already committed, record the true outcome and whether cancellation or compensation is possible. Unknown effects require reconciliation rather than duplicate submission. External APIs need their own idempotency or receipt lookup; fencing only works where validated. Bound admission when supply is insufficient.

The local capstone uses a SQLite task table, transactions, event sequence and leases. Actual subprocess exit tests persistence. It implements a local report with no remote effects, not remote exactly-once. Explain requirements, architecture, data, failure and capacity; change one assumption to a three-second task or tenfold traffic and redesign accordingly.

![System design drill: build a durable agent task platform](../../assets/diagrams/en/bke-012-task-platform.png)

[Editable source](../../assets/diagrams/en/bke-012-task-platform.excalidraw)

## Runnable Lab

[Local exercise](../../labs/bke-012/lab.py)

```bash
python3 labs/bke-012/lab.py
(cd labs/bke-012 && python3 test_lab.py)
```

SQLite standard-library local task platform: durable task, lease, monotonic version, cancellation, replay; real subprocess exit, no model/network.

When old work exhausts attempts, mark it failed and continue looking for queued work; local exhaustion does not mean the queue is empty.

## Follow-ups

**L1 (concept)**：Why not synchronously wait?
→ Long tasks need independent durable state, recovery and disconnect-safe progress. Short safely repeatable requests may be synchronous.

**L2 (engineering)**：What if an expired worker resumes?
→ New lease increments version; completion checks current version and expiry. External effects still need independent idempotency.

**L3 (verification)**：How prove reliability?
→ Create task, exit real subprocess, reopen DB, reclaim, reject stale worker, cancel and replay events. Production separately tests concurrency, quotas, auth and remote failure.

## Common pitfalls

- DB/queue dual-write without consistency design.
- Accepting stale completion after lease expiry.
- Assuming cancel, timeout or stream end reverses effects.

## Evidence and sources

- [AWS — Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) — Dual-write failures and duplicate delivery.
- [AWS — Idempotent mutating operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html) — Safe repeated mutation design.
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — Resource estimates and constraints; examples here are hypothetical.

## Pass criteria

- [ ] Whiteboard requirements, capacity, architecture, data and failure in ten minutes.
- [ ] Run actual process-exit fixture and verify durable events/unique receipt.
- [ ] Explain local prototype versus production gaps.
