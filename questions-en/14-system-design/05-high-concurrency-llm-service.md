<!-- question-metadata
---
id: SYS-005
volume: Distinction
chapter: System design
tracks: [agent, application, fde, platform, on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/14-system-design/05-high-concurrency-llm-service.md
---
-->

# Q5. Design a high-concurrency LLM service

`Distinction` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/05-high-concurrency-llm-service.md)

## 30-second answer

> Start with QPS, token throughput, in-flight connections, upstream quota and spend. Authenticate and limit at the gateway, use bounded fair queues, schedule within actual quota, and separate streaming from task state. Reject or degrade safely during overload. For self-hosting, measure real model/GPU throughput.

## Principle

Assume a sustained peak of 20 requests/s, 3,000 input and 500 output tokens per request across model turns, and 15s mean residence. Need 1,200 RPM for one call/request, 3.6M input TPM and 600k output TPM; count extra model rounds separately for RPM. Mean in-flight is approximately 300 under steady-state Little's law, not instantaneous peak or queue capacity.

An upstream input quota of 1.8M TPM permits roughly 10 requests/s given this workload, before other limits. With continuing arrival at 20/s, backlog grows about 10/s or 600/min. Queues only delay overload; use admission control, deadlines, rejection or more real supply.

| Layer | Design |
|---|---|
| Gateway | Tenant/user quotas, reserve input/output and total budget |
| Queue | Bounded, priority with starvation prevention, deadline |
| Workers | Concurrency plus RPM/TPM; reconcile provider usage |
| Failures | Honor Retry-After when provided, backoff under shared budget |
| Self-hosted | Measure throughput, memory, KV cache, batching and TTFT/P95 |

Async I/O avoids one dedicated thread per stream, not all memory or buffering. Cancellation distinguishes model stop, task terminal state and already committed effects.

![Design a high-concurrency LLM service](../../assets/diagrams/en/sys-005-capacity.png)

[Editable source](../../assets/diagrams/en/sys-005-capacity.excalidraw)

## Follow-ups

**L1 (concept)**：Why fail at low QPS?
→ Long residence increases in-flight work, long inputs consume token quota and memory.

**L2 (engineering)**：Is a bigger queue better?
→ It cannot increase long-run service rate. Sustained overload adds waiting and cost; reject or degrade explicitly.

**L3 (verification)**：How to load test?
→ Representative lengths and arrivals; measure wait, rejection, actual tokens, root duration, cost and full task success for steady and burst regimes.

## Common pitfalls

- Counting tasks rather than model calls.
- Labeling mean in-flight as peak capacity.
- Unlimited queues or layered retries.

## Evidence and sources

- [OpenAI — Rate limits](https://developers.openai.com/api/docs/guides/rate-limits) — Multiple quota dimensions.
- [vLLM — Online serving](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) — Self-hosted server interface.
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — Resource estimates and constraints; examples here are hypothetical.

## Pass criteria

- [ ] Compute RPM/TPM and 300 mean in-flight.
- [ ] Compute one-minute backlog with supply 10/s.
- [ ] Design load tests and admission controls.
