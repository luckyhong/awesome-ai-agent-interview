<!-- question-metadata
---
id: AGT-001
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 32 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md
---
-->


# Q1. How do ReAct and Plan-and-Execute differ?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)

Frequently asked in China: medium · When would you use each approach?

## 30-second answer

> ReAct decides its next action from the latest observation. Plan-and-Execute separates higher-level planning from execution. ReAct fits exploration; planning helps expose dependencies, divide work and budget. A plan is not a commitment: revise it when evidence invalidates it. Both need outcome checks and stopping conditions.

## Principle

![AGT-001 — principle diagram](../../assets/diagrams/en/agt-001-react-vs-plan.png)

Editable source: [agt-001-react-vs-plan.excalidraw](../../assets/diagrams/en/agt-001-react-vs-plan.excalidraw).

Suppose a learner asks why completing Course A did not unlock a certificate. The answer depends on the certificate policy, learning progress and possibly an exam.

| Approach | Execution |
|---|---|
| ReAct | Check the policy; discover an exam is required; retrieve the result; answer |
| Plan-and-Execute | Plan the policy, progress and exam checks; run independent reads concurrently; verify the conditions |

The ReAct paper alternates reasoning and actions with observations from the environment. A modern service need not expose private reasoning. Record observable actions, inputs, results and decision state.

A planner makes dependencies explicit. The exam lookup may require the course ID. If the policy says no exam exists, revise the plan rather than executing a stale step.

Define allowed tools, permissions and resource limits first; then choose where to reconsider the plan. Neither approach guarantees fewer model calls or tokens. Context size, model choice, dependency structure and replanning matter.

**Whiteboard exercise:** independent reads take 2 and 5 seconds. Ignoring overhead, serial execution takes 7 seconds, concurrent execution 5. With a dependency the minimum is 7. These are hypothetical durations, not measured model performance.

## Follow-ups

**L1 (concept):** Must ReAct expose a Thought string?
→ No. Explain how observations influence the next action. Visible reasoning is not evidence of successful execution.

**L2 (engineering):** Step two cannot find the course. How do you recover?
→ Distinguish missing data, denied access and an unreachable goal. Replan only when new evidence supports it, preserve confirmed effects, and do not reset the budget.

**L3 (verification):** How would you show planning is preferable?
→ Compare completion, tool calls, latency quantiles and replanning on the same tasks, model and budget. Inspect failures. A whiteboard exercise is not measured performance.

## Common pitfalls

- Confusing Plan-and-Solve prompting with a tool-planning architecture.
- Silently expanding an approved plan.
- Parallelizing dependent actions.

## Evidence and sources

- [ReAct (Yao et al., 2022)](https://arxiv.org/abs/2210.03629) — Original interleaved reasoning and acting design.
- [LangChain — Plan-and-Execute Agents](https://www.langchain.com/blog/plan-and-execute-agents) — Public design separating planning and execution.
- [Plan-and-Solve (Wang et al., 2023)](https://arxiv.org/abs/2305.04091) — A prompting technique, not a tool architecture.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Draw both flows and state replanning triggers.
- [ ] Mark data dependencies and calculate the example latency.
- [ ] Design a comparison at equal budgets.
