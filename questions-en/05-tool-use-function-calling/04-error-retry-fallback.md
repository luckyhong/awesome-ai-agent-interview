<!-- question-metadata
---
id: TOL-004
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/tol-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：32 位作者 / 33 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/05-tool-use-function-calling/04-error-retry-fallback.md
---
-->


# Q4. How should retries and fallback handle tool failures?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/05-tool-use-function-calling/04-error-retry-fallback.md](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md)

Frequently asked in China: medium · What happens when tool calls time out or have invalid arguments?

## 30-second answer

> Classify errors first. Invalid arguments need specific feedback; denied access is not automatically retried; transient failures may be retried with backoff and a shared budget if the operation is safe to repeat. A timed-out write may already have succeeded: reconcile by idempotency key or real status. Degrade or report persistent failure, never fabricate success.

## Principle

| Failure | Handling |
|---|---|
| Missing or malformed arguments | Return field errors; do not repeat identical invalid calls |
| 401 / 403 | Check identity and access; do not guess around it |
| 429 / transient 5xx | Back off only for safely repeatable operations; honor server delay guidance |
| Write timeout or lost receipt | Mark outcome unknown; reconcile by operation identity or safe idempotent replay |
| Persistent outage | Stop at the shared budget; disclose any equivalent read fallback and its limits |

If a write succeeded but its response was lost, another write tool may duplicate the effect. Persist intent, idempotency key and result. Reject reuse with different parameters; scope and retention depend on the external contract. Escalate unresolved outcomes.

**Calculate the tradeoff.** With independent 20% failures and two retries (three attempts), success is `1 - 0.2³ = 99.2%`. For four retries with backoffs [0.5, 1, 2, 4] seconds, expected additional wait is `0.2×0.5 + 0.2²×1 + 0.2³×2 + 0.2⁴×4 = 0.1624s`. Only 0.16% reach the fourth wait; modeled wait P99 is 1.5s, maximum 7.5s. This is not end-to-end latency; correlated failures violate independence. Uniform full jitter halves expected wait for the same caps but cannot guarantee no congestion.

If three layers each retry twice, worst-case downstream attempts can reach `3³=27`. Define a retry owner, shared deadline and attempt limit.

## Runnable Lab

[Mechanism exercise: labs/tol-004](../../labs/tol-004/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/tol-004/lab.py
(cd labs/tol-004 && python3 test_lab.py)
```

The lab computes the independent-failure wait distribution without sending requests or sleeping. Predict the 0.1624s mean and 1.5s P99. The sequential circuit breaker illustrates cooldown only, not concurrent half-open probes.

## Follow-ups

**L1 (concept):** Retry every timeout three times?
→ No. Determine whether an effect may already have happened; non-idempotent writes differ from reads and idempotent operations.

**L2 (engineering):** How do you limit amplification?
→ Assign retries to one owner, share a deadline, limit concurrency, and use jittered backoff.

**L3 (verification):** Does high success imply a good policy?
→ Report initial failure rate, recovered fraction, measured latency quantiles, amplification and duplicate effects. The independent model is not a production failure distribution.

## Common pitfalls

- Equating timeout with non-execution.
- Multiplying retry budgets across layers.
- Reporting maximum as P99 or claiming full jitter preserves the mean.

## Evidence and sources

- [AWS — Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — Bounded retries, backoff, jitter and side-effect risks.
- [AWS — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) — Request identifiers, duplicate intents and late arrivals.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Classify five errors and state how to handle write timeouts.
- [ ] Calculate mean added wait and P99, then run the lab.
- [ ] Explain why correlated failures invalidate the formula.
