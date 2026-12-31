<!-- question-metadata
---
id: PLT-001
volume: Specialist tracks
chapter: Specialist tracks
tracks: [platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/plt-001/lab.py
asked_in_interviews: 0
source: questions/20-role-tracks/05-model-gateway.md
---
-->

# Q5. Model gateways: routing, quota and cost attribution

`Specialist tracks` · `Difficulty` ⭐⭐⭐⭐ · `Track` platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/20-role-tracks/05-model-gateway.md)

## 30-second answer

> A model gateway centralizes identity, capability matching, quotas, retry/fallback and usage attribution. Filter authorization, region, tools and context first, then select by health, latency and cost. Reserve budget atomically and reconcile actual usage; count failed attempts too.

## Principle

Tenant budget 1000 tokens, two concurrent requests estimate 700 each. If both read the same balance and pass, the budget is exceeded; reserve atomically so the second waits or rejects. Reconcile actual usage afterward; failed requests of unknown usage need reconciliation, not zero accounting. Estimates are not hard spending caps: record overruns and block subsequent admission. A hard cap requires conservative reservations plus enforced provider output limits and deadlines.

Use logical model aliases mapped to pinned versions and capabilities (tools, structured output, context, data policy). One alias does not guarantee equal quality; evaluate fallback. Scale the gateway, version configs, isolate credentials and trace routing. Do not let tenant-supplied parameters bypass controls.

![Model gateways: routing, quota and cost attribution](../../assets/diagrams/en/plt-001-quota.png)

[Editable source](../../assets/diagrams/en/plt-001-quota.excalidraw)

## Runnable Lab

Two real threads race to reserve quota; exactly one succeeds. Unknown usage retains the reservation, duplicates do not grant another execution, and overruns are recorded. A process-local lock is not a distributed gateway.

[Reference implementation](../../labs/plt-001/lab.py)

```bash
python3 labs/plt-001/lab.py
(cd labs/plt-001 && python3 test_lab.py)
```

## Follow-ups

**L1 (concept)**：RPM vs TPM?
→ Request vs token limits; concurrency and monetary budgets can also matter.

**L2 (engineering)**：Fail over how?
→ Filter constraints, handle in-flight streams and unknown usage, record reasons.

**L3 (verification)**：Prove no oversubscription?
→ Concurrent requests with checks for reservations, cancellation and reconciliation.

## Common pitfalls

- Allocating cost only by request count
- unconditional cross-region/model fallback
- omitting failed-call usage.

## Evidence and sources

- [LiteLLM routing](https://docs.litellm.ai/docs/routing)

## Pass criteria

Use atomic budgeting like the [task-platform Lab](../../labs/bke-012/lab.py); design two tenants, two models and five failure cases, explaining both spend and quality gates.
