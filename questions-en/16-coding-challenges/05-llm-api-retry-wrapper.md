<!-- question-metadata
---
id: COD-005
volume: Foundations
chapter: Coding challenges
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-005/lab.py
asked_in_interviews: 0
source: questions/16-coding-challenges/05-llm-api-retry-wrapper.md
---
-->

# Q5. Implement bounded retries for an LLM API

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/16-coding-challenges/05-llm-api-retry-wrapper.md)

## 30-second answer

> Classify errors first: transient throttling and safely repeatable failures can back off; invalid credentials, input and hard quota failures stop. Use capped exponential backoff with jitter, an attempt limit, a wait budget and an end-to-end deadline; honor Retry-After or stop. Reconcile ambiguous writes.

## Principle

Inject call_fn, sleep_fn and the random function. The adapter maps provider errors to RetryableError or NonRetryableError. With three retries, base 1 s, cap 2 s and upper-bound jitter, waits are 1, 2, 2 s, then one final attempt. If Retry-After is 20 s but only 10 s remains, stop rather than retry early.

The sleep budget excludes network time; real calls need a monotonic deadline, per-attempt timeout, cancellation and idempotency. Avoid piling retries on top of SDK defaults. Retry-After may be an HTTP date; normalize it to nonnegative seconds in the adapter.

## Runnable Lab

Implement first without looking at the reference; then compare against the local code and tests.

[Reference implementation](../../labs/cod-005/lab.py)

```bash
python3 labs/cod-005/lab.py
(cd labs/cod-005 && python3 test_lab.py)
```

Injected sleep and randomness verify backoff without API calls; sleep budget excludes call time.

## Follow-ups

**L1 (concept)**：Why jitter?
→ Disperse synchronized retry bursts.

**L2 (engineering)**：Retry every 429?
→ No, distinguish temporary rate limits from hard quota.

**L3 (verification)**：A write times out?
→ It may already be committed; check the idempotency receipt.

## Common pitfalls

- Ignoring server wait hints
- confusing sleep budget with a full deadline
- retries at multiple layers.

## Evidence and sources

- [AWS backoff and jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
- [OpenAI error codes](https://developers.openai.com/api/docs/guides/error-codes)
- [AWS retry and idempotency](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html)

## Pass criteria

Without an API, verify success, permanent failure, exhaustion, wait budget and jitter bounds. Explain which requests are safe to repeat and which require reconciliation.
