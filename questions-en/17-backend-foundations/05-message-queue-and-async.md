<!-- question-metadata
---
id: BKE-005
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-005/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/05-message-queue-and-async.md
---
-->

# Q5. Queues, asynchronous work, retries and dead letters

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/05-message-queue-and-async.md)

## 30-second answer

> Decouple long-running work from connections: accept a task ID, execute in workers. Queues absorb bursts but do not increase sustained supply. At-least-once delivery needs idempotent consumers. Use a transactional outbox or same-database task queue to avoid dual-write loss; acknowledge after durable handling and bound retry/dead-letter processing.

## Principle

Create task and outbox entry in one transaction. A publisher sends then marks delivery; if marking fails after send, duplicates remain possible. Consumers deduplicate by task ID. A small service can use the database task table as queue to avoid cross-system writes.

| Failure | Defense |
|---|---|
| DB commits, message unsent | Pending outbox gets published later |
| Message sent, marker lost | Duplicate; deduplicate consumer |
| Effect complete, ack lost | Redeliver; reconcile receipt |
| Worker stalls | Reclaim expired lease; reject stale completion |
| Permanent failure or budget exhausted | Failed/dead-letter with reason; review before redrive |

Broker acknowledgement, DLQ and delivery semantics depend on configuration. DLQ is not a guarantee against all loss. Task state, business effect and acknowledgement are separate boundaries. Arrival 30/s vs supply 20/s for 60s grows backlog by 600; limit or expand.

![Diagram](../../assets/diagrams/en/bke-005-outbox.png)

[Editable source](../../assets/diagrams/en/bke-005-outbox.excalidraw)

## Runnable Lab

[Local exercise](../../labs/bke-005/lab.py)

```bash
python3 labs/bke-005/lab.py
(cd labs/bke-005 && python3 test_lab.py)
```

Offline outbox and duplicate consumer fixture, not a broker; capstone uses a durable task table.

## Follow-ups

**L1 (concept)**：Does queue durability alone ensure reliability?
→ No. Check DB/message coordination, publish, consume, receipts and broker settings.

**L2 (engineering)**：How handle redelivery?
→ Look up scoped operation ID, atomically persist local effect, use remote idempotency or reconciliation.

**L3 (verification)**：How to verify?
→ Inject failure around commit, send/mark and effect/ack; inspect durable task state, unique effects and unresolved dead letters.

## Common pitfalls

- Unprotected DB/broker dual-write.
- Ack before durable outcome.
- Unlimited retry or blind redrive.

## Evidence and sources

- [AWS — Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) — Dual-write failures and duplicate delivery.
- [RabbitMQ — Consumer acknowledgements](https://www.rabbitmq.com/docs/confirms) — Consumer and publisher acknowledgements.
- [RabbitMQ — Dead Letter Exchanges](https://www.rabbitmq.com/docs/dlx) — Dead-letter conditions and configuration.

## Pass criteria

- [ ] Draw atomic and non-atomic outbox boundaries.
- [ ] Calculate backlog and bounded admission.
- [ ] Run duplicate delivery receipt exercise.
