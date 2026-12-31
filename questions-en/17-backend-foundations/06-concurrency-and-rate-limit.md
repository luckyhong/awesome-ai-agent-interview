<!-- question-metadata
---
id: BKE-006
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-006/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/06-concurrency-and-rate-limit.md
---
-->

# Q6. Concurrency, rate limiting and circuit breakers

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/06-concurrency-and-rate-limit.md)

## 30-second answer

> Concurrency limits bound in-flight work, rate limits govern admission over time, and circuit breakers fail fast under persistent dependency failures. They are distinct. LLM services account for RPM, input/output TPM, in-flight, spend and wait budget; reject or queue explicitly.

## Principle

A bucket with capacity 10 and refill 2/s admits 10 of 15 at t=0; after 3s it admits six of the next 15. Long-term rate is roughly 2/s, with bursts. A 200k-token teaching bucket accepts six 30k requests; no wait can satisfy a request above capacity.

| Mechanism | Protection |
|---|---|
| Semaphore/worker slots | In-flight work and resource bounds |
| Token bucket | Request/token rate; jointly check dimensions |
| Deadline/queue | Bounded wait and expiration |
| Circuit breaker | Persistent failure and bounded recovery probes |

Reserve multiple quotas atomically; do not debit RPM permanently if TPM rejects. Reconcile estimated tokens to actual provider accounting. Replicas need shared quota coordination; a local bucket is not global enforcement.

## Runnable Lab

[Local exercise](../../labs/bke-006/lab.py)

```bash
python3 labs/bke-006/lab.py
(cd labs/bke-006 && python3 test_lab.py)
```

Single local bucket with fake clock; no real parallelism or provider calls.

## Follow-ups

**L1 (concept)**：Do more threads increase provider quota?
→ No; extra in-flight work may increase 429s.

**L2 (engineering)**：What if one request exceeds capacity?
→ Reject or split; no finite wait can fill above the cap.

**L3 (verification)**：How verify?
→ Use a fake clock for bursts/refill, then real concurrent multi-replica, cancellation, half-open and quota feedback tests.

## Common pitfalls

- Counting requests but not tokens.
- Allowing negative costs to mint tokens.
- Independent retries at each layer.

## Evidence and sources

- [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html) — 429 and Retry-After.
- [Anthropic — Rate limits](https://platform.claude.com/docs/en/api/rate-limits) — Provider-specific quota example.

## Pass criteria

- [ ] Compute admitted counts of 10 and six.
- [ ] Run invalid costs, oversized requests and fake clock tests.
- [ ] Explain distinct roles of limits and breakers.
