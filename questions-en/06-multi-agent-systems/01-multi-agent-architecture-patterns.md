<!-- question-metadata
---
id: MAS-001
volume: Role track
chapter: Multi-agent systems
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：多 Agent 50 位作者 / 63 场，常接着问怎么拆"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/06-multi-agent-systems/01-multi-agent-architecture-patterns.md
---
-->

# Q1. What are common multi-agent architectures?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/06-multi-agent-systems/01-multi-agent-architecture-patterns.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> Start with ownership of control flow and state. Use a fixed workflow for predictable tasks, a supervisor to delegate and aggregate specialist work, handoffs when a specialist must take over the conversation, and parallel execution for independent subtasks. Multiple agents are not the default.

## Principle

Compare one course inquiry: retrieve catalog, check progress, write study advice.

| Pattern | Control owner | Main tradeoff |
|---|---|---|
| Fixed pipeline | Application sequence | Rigid next-step selection |
| Supervisor / workers | Manager owns goal and aggregation | Misrouting and context transfer |
| Handoff | Active specialist owns conversation | Lost constraints, return paths and loops |
| Fan-out/fan-in | Scheduler dispatches and joins | Conflicts, stragglers, budget |

These dimensions can combine. A supervisor may parallelize fixed queries or call specialists as tools. Route writes through one authorized executor; other agents propose changes or supply evidence. Define output contracts, owners, depth and shared budget first. Aggregation validates required outputs.

![What are common multi-agent architectures?](../../assets/diagrams/en/mas-001-supervisor.png)

[Editable source](../../assets/diagrams/en/mas-001-supervisor.excalidraw)

## Follow-ups

**L1 (concept)**：Supervisor versus handoff?
→ A supervisor retains final control; handoff changes the active conversation owner.

**L2 (engineering)**：Two specialists can write the same result. What now?
→ Assign disjoint artifacts or one writer to merge them; reject conflicts rather than overwriting.

**L3 (verification)**：How do we choose?
→ Compare fixed, dynamic and parallel alternatives on the same evaluation set: success, P95, cost and duplicate effects.

## Common pitfalls

- Measuring value by role count.
- Unlimited peer conversation.
- Treating the manager model as a permission system.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Orchestration patterns and simplicity; numerical examples here are illustrative.
- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — Orchestration patterns and application-controlled flow.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Draw supervisor and handoff variants, naming the final owner.
- [ ] Explain why two independent APIs need not require two agents.
- [ ] Specify behavior when the budget expires.
