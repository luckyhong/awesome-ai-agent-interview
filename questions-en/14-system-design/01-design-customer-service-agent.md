<!-- question-metadata
---
id: SYS-001
volume: Distinction
chapter: System design
tracks: [agent, application, fde, platform, on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：从零设计 Agent 11 位作者 / 11 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/14-system-design/01-design-customer-service-agent.md
---
-->

# Q1. Design an enterprise customer-service agent

`Distinction` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/01-design-customer-service-agent.md)

China interview survey: low · See sample scope in the source notes.

## 30-second answer

> Clarify traffic, request mix, authority and service targets first. Route repeated questions through predictable workflows, policy questions through trusted retrieval, and business actions through application-side identity, authorization and approval. Escalate unsupported cases. Success means resolved cases, not generated responses.

## Principle

Consider after-sales support: 20,000 daily sessions, four messages each, 80% within ten hours, peak factor three. Peak is approximately `80000×0.8/36000×3=5.33` messages/s. Also ask about refund policy, permitted actions and staffing/wait goals.

| Route | Handling and boundary |
|---|---|
| Fixed FAQ | Versioned templates, never invent policy |
| Policy | Hybrid retrieval, ACL, complete evidence and citations; abstain without it |
| Order lookup | Server binds authenticated user and order ownership |
| Address change/refund | Verify even reversible actions; bind risky approvals and use idempotent operation ID |
| Human transfer | Minimum context, verified evidence and unresolved effects; do not repeat an unknown write |

Cost: 500 routing input tokens/message yields 40M/day; 30% enter main path at 4,000 input tokens, 96M/day. Add output, cache reads/writes, retries and tools. If 20% of sessions escalate and an agent handles 80 daily, that's about 50 daily workloads, not simultaneous seats. A five-point reduction saves 1,000 sessions/day, or 12.5 workloads, only if resolution quality holds.

Release cases cover misrouting, stale policy, account isolation, changed approved arguments, timeouts after effects and human transfer. Measure full-session resolution, citation validity, critical unauthorized effects, P95, cost per successful session and human wait. Keep denominators explicit.

![Diagram](../../assets/diagrams/en/sys-001-service-routing.png)

[Editable source](../../assets/diagrams/en/sys-001-service-routing.excalidraw)

## Follow-ups

**L1 (concept)**：Why not use one powerful model for everything?
→ Cheap deterministic paths handle repeated requests; escalate complex ones. Clarify or safely route uncertainty.

**L2 (engineering)**：What if traffic grows tenfold?
→ Calculate RPM/TPM, human capacity and queue waits; prioritize authorized reads and policy answers, limit long-tail work, never weaken approvals.

**L3 (verification)**：How can a candidate without production experience respond?
→ Present explicit capacity assumptions, evaluation fixtures and failures. Separate measured, simulated and unknown results.

## Common pitfalls

- Treating reversible actions as automatically authorized.
- Using response count as resolution rate.
- Scaling only the API while ignoring model and staffing constraints.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Workflow and agent orchestration patterns.
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — Resource estimates and constraints; examples here are hypothetical.
- [China interview survey notes](../../interviews/china-hot/SOURCES.md); not real reports submitted here.

## Pass criteria

- [ ] Draw the architecture and three trust boundaries in 15 minutes.
- [ ] Compute 5.33 messages/s and workloads; explain assumptions.
- [ ] Specify five critical failures and business success checks.
