<!-- question-metadata
---
id: AGT-004
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：17 位作者 / 23 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/04-agent-vs-workflow.md
---
-->


# Q4. Where is the boundary between a Workflow and an Agent? When is an Agent unnecessary?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/04-agent-vs-workflow.md](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md)

Frequently asked in China: low · Why is a fixed Workflow better for this case?

## 30-second answer

> Look at who controls the execution path. In a workflow, code prescribes the paths; a model may classify or generate content. An agent chooses some actions and when to finish at runtime. Prefer a workflow when known paths suffice; add an agent for genuine exploration. The application still owns access, approvals, budgets and verification.

## Principle

![AGT-004 — principle diagram](../../assets/diagrams/en/agt-004-workflow-boundary.png)

Editable source: [agt-004-workflow-boundary.excalidraw](../../assets/diagrams/en/agt-004-workflow-boundary.excalidraw).

Compare three course-service requirements:

| Requirement | Starting design | Why |
|---|---|---|
| Read learning progress | Workflow | Authenticate, read progress, display it; finite branches |
| Diagnose playback failure | Hybrid | Fixed access checks; evidence determines further read-only queries |
| Send a makeup-class notice | Workflow approval step | Draft with a model; verify recipients and text before sending |

Predefined control flow does not guarantee deterministic outputs. A model-based classifier can be unstable; workflows may branch, loop and run in parallel. Agents can also run inside one graph node. The useful distinction is model-directed action selection, not the framework's branding.

Start with a fixed-path baseline. Inspect historical requests for cases that need new paths or further evidence. Add agent autonomy only there, with allowed tools and stop conditions. External writes retain code-defined approval and execution paths.

**Exercise:** of 90 hypothetical labeled requests, 80 fit three fixed paths and 10 need exploration. That is coverage, not evidence of cost savings. Compare task success, latency, cost and safety failures on the same cases.

## Follow-ups

**L1 (concept):** Is it still a workflow if every node calls an LLM?
→ Possibly. The model handles content while code defines allowed branches. Distinguish classification from open-ended action selection.

**L2 (engineering):** Which decisions should not depend on the model?
→ Tenant access, authorization, quotas and final-state verification. An exploratory component must return control when a limit is reached.

**L3 (verification):** How would you decide to remove an agent?
→ Compare coverage, completion, P95, cost and safety failures on comparable requests. Give denominators and uncovered cases. If not deployed, describe the reproducible prototype.

## Common pitfalls

- Classifying by model presence instead of control flow.
- Replacing a workflow merely because it branches.
- Delegating permission and execution decisions to the model.

## Evidence and sources

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Distinguishes predefined orchestration from model-directed execution and discusses feedback and stopping.
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — Guidance on suitability and safeguards; the course examples are teaching fixtures.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Choose designs for three new requirements with reasons.
- [ ] Draw access and exit boundaries for a hybrid flow.
- [ ] Explain 80/90 and the missing evaluation data.
