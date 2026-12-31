<!-- question-metadata
---
id: TRN-005
volume: Career transition
chapter: Career transition
tracks: [platform]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/05-sre-to-ai-platform.md
---
-->

# Q5. Moving from SRE to AI platform engineering

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` platform · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/05-sre-to-ai-platform.md)

## 30-second answer

> SRE brings capacity planning, SLOs, incident response and cost control. AI platforms add token-shaped workload, inference scheduling and quality constraints. Begin with an observable gateway, not just HTTP latency.

## Principle

Simulate two tenants and two deployments. Record queueing, first-token latency, inter-token latency, end-to-end quantiles, input/output tokens, failures and cost. Limit every tenant's concurrency and budget; test whether one tenant's long tasks delay another.

Fallback must preserve tool capability, context and data-region constraints, not only availability; cheaper is valid only above the quality gate. Use vLLM metrics when studying serving. Without a GPU, build a discrete-event simulation and label it as such, not measured throughput.

## Follow-ups

**L1 (concept)**：How define SLOs?
→ Use task quality and latency quantiles with defined denominators.

**L2 (engineering)**：How fail over?
→ Filter capability and policy before health; log the reason.

**L3 (verification)**：Prove fairness?
→ Mix long and short jobs and compare queue wait and rejection rate by tenant.

## Common pitfalls

- Reporting means only
- presenting simulation as a GPU benchmark
- fallback bypassing tenant restrictions.

## Evidence and sources

- [vLLM Production Metrics](https://docs.vllm.ai/en/latest/design/metrics/)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Use the [gateway track](../20-role-tracks/05-model-gateway.md) to design quotas, a cost ledger and alerts; reproduce overload and compare before/after metrics.
