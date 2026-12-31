<!-- question-metadata
---
id: BKE-011
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-011/lab.py
asked_in_interviews: 0
source: questions/17-backend-foundations/11-cost-and-capacity-basics.md
---
-->

# Q11. Capacity and cost estimation for agent products

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/11-cost-and-capacity-basics.md)

## 30-second answer

> Translate requirements into arrival rate, mean residence, model calls, input/output tokens, storage and bandwidth. Steady-state Little’s law L=λW estimates mean in-flight; worker slots depend on measured service time and headroom. Itemize spend and distinguish assumptions, observations and unknowns.

## Principle

Assume 10k DAU, five tasks each, peak factor four and 90s mean residence during a steady peak regime.

| Metric | Calculation |
|---|---|
| Daily / average QPS | 50,000; 50,000/86,400≈0.579 |
| Peak-regime rate | 2.315/s assumed |
| Mean in-flight | 2.315×90≈208.3, including queue if W includes waiting |
| Workers | Assuming no wait, 20 running slots/worker, 1.5 headroom: ceil(208.3/20×1.5)=16 |
| Daily storage | 2 MB/task → 100 GB before replication/retention |
| Tokens | 20k input × $1/M + 3k output × $5/M = $0.035/task, $1,750/day illustrative |

If 90s includes 30s queue wait, use 60s for worker occupancy. At three model calls/task, peak RPM is 2.315×60×3≈417; input TPM ≈ 2.778M if 20k is total input per task. A supply deficit invalidates steady-state assumptions. Means cannot guarantee P95; load test distributions, bursts, retries and failure limits.

## Runnable Lab

[Local exercise](../../labs/bke-011/lab.py)

```bash
python3 labs/bke-011/lab.py
(cd labs/bke-011 && python3 test_lab.py)
```

Illustrative price and worker-slot calculator; includes queue versus service duration, not measured performance.

## Follow-ups

**L1 (concept)**：Can P95 replace W in Little’s law?
→ Not as stated. It uses long-run means in a stable system; measure P95 separately.

**L2 (engineering)**：Do ten times tasks require ten times workers?
→ Reassess provider quotas, queues, compute, DB, bandwidth and spend; measure worker slots.

**L3 (verification)**：How present estimates?
→ Show assumptions, formulas, units, results and sensitivities. Do not present illustrative prices or invented scale as measured.

## Common pitfalls

- Calling mean in-flight instantaneous peak.
- Treating all queue time as worker execution.
- Ignoring output, failed runs and tool cost.

## Evidence and sources

- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — Resource estimates and constraints; examples here are hypothetical.
- [Little (1961) — A Proof for the Queuing Formula](https://doi.org/10.1287/opre.9.3.383) — Relationship of long-run mean count and residence.

## Pass criteria

- [ ] Recompute 50k, 2.315, 208.3, 16 and 1750.
- [ ] Change wait to 30s and explain worker estimate.
- [ ] Calculate three-call RPM and token throughput.
