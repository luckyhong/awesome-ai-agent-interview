<!-- question-metadata
---
id: BKE-001
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-001/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/01-http-and-api-design.md
---
-->

# Q1. HTTP APIs: status codes, idempotency, versions and errors

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/01-http-and-api-design.md)

## 30-second answer

> HTTP defines request/response semantics. Idempotency means identical requests have the same intended effect, not necessarily the same response. Retry only safely repeatable failures. For task creation, use an owner-scoped idempotency key, payload fingerprint and durable receipt; standardize machine-readable errors and test compatibility.

## Principle

| Request | Suggested contract |
|---|---|
| GET /tasks/{id} | Read status for authenticated owner |
| POST /tasks | Accept async task, return 202 and ID, not completion |
| POST /tasks/{id}/cancel | Request cancellation; query actual terminal status |
| 400/422 | Invalid input/semantics; correct first |
| 401/403 | Identity/permission, no blind retries |
| 429/503 | Respect Retry-After and deadline if safe to repeat |

RFC 9110 defines PUT, DELETE and safe methods as idempotent; an incorrect GET implementation can still be unsafe. POST can implement business idempotency. Uniqueness is scoped to tenant, operation and key. Same key/payload returns original receipt; changed payload conflicts; handle expiry and unknown outcomes. A transaction/unique constraint handles concurrency and durability, not an in-memory dictionary. RFC 9457 problem+json can carry a machine code without stack traces. Version paths or headers both work with compatibility tests.

## Runnable Lab

[Local exercise](../../labs/bke-001/lab.py)

```bash
python3 labs/bke-001/lab.py
(cd labs/bke-001 && python3 test_lab.py)
```

Single-process in-memory model of identity-scoped keys; not an HTTP or distributed-lock implementation.

## Follow-ups

**L1 (concept)**：Is DELETE idempotent if the second response is 404?
→ Yes if intended removal remains the same; responses may differ.

**L2 (engineering)**：What if create succeeds but its response is lost?
→ Reconcile or safely replay with the original key; do not create using a new key.

**L3 (verification)**：What tests matter?
→ Two identities, same key/different payload, concurrency, restart, expiry and denials; check actual task counts and receipts.

## Common pitfalls

- Automatically retrying every 5xx.
- Sharing keys across tenants.
- Treating 202 as complete.

## Evidence and sources

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — HTTP methods, status codes and idempotency semantics.
- [RFC 9457 — Problem Details](https://www.rfc-editor.org/rfc/rfc9457.html) — Machine-readable errors.
- [Stripe — Idempotent requests](https://docs.stripe.com/api/idempotent_requests) — Provider-specific fingerprint and retention example, not universal.

## Pass criteria

- [ ] Design status semantics for create, read and cancel.
- [ ] Run idempotency counterexamples; distinguish simulation from transactional implementation.
- [ ] Explain backward compatibility for older clients.
