<!-- question-metadata
---
id: MAS-002
volume: Role track
chapter: Multi-agent systems
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mas-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：50 位作者 / 63 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/06-multi-agent-systems/02-when-to-use-multi-agent.md
---
-->

# Q2. When should you use multiple agents rather than one agent with tools?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> Split only for measurable benefit: distinct expertise or context, independent subtasks, or meaningful permission isolation. Fixed concurrent queries usually need one agent plus tools. Splitting tightly coupled tasks adds cost, latency and handoff errors.

## Principle

Suppose independent lookups take 2s and 3s, with 1s aggregation. Serial is 6s; parallel is about 4s. A further 2s delegation cost removes the benefit. If B requires A’s result, parallelism also fails. This is a modeled critical path, not a benchmark.

Compare the same model, inputs, permissions and acceptance criteria:

- One agent with serial tools; one with parallel tools; supervisor plus specialists.
- Score complete task success, P50/P95 and total tokens; missing deliverables fail.
- Compare cost per success, timeout, duplicate effects and escalation. If one design costs 10 units for 100 runs with 80 successes, it costs 0.125 per success. Another costs 20 for 90 successes, about 0.222. Business value and critical failures decide.

Do not generalize a published internal gain to all workloads. [Anthropic’s research system](https://www.anthropic.com/research/multi-agent-research-system) illustrates a specific task, cost and context split.

## Runnable Lab

[Local mechanism exercise](../../labs/mas-002/lab.py)

```bash
python3 labs/mas-002/lab.py
(cd labs/mas-002 && python3 test_lab.py)
```

Offline critical-path model and simulated lost update, without actual sleeps. Check missing output and merge independent artifacts.

## Follow-ups

**L1 (concept)**：Is parallel tool calling multi-agent?
→ No. Here multi-agent means multiple model-driven decision loops; one application can schedule I/O concurrently.

**L2 (engineering)**：How should tightly coupled changes be split?
→ Prefer one writer with reviewers making proposals; merge shared state explicitly.

**L3 (verification)**：How do we report comparison results?
→ State sample, controls, success definition, unit cost and critical failures, not the best run.

## Common pitfalls

- Ignoring handoff time, coordination tokens or failed-run denominator.
- Concurrent writes without conflict handling.
- Unlimited per-worker budgets.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Orchestration patterns and simplicity; numerical examples here are illustrative.
- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — Orchestration patterns and application-controlled flow.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Calculate the break-even coordination cost.
- [ ] Design three baselines and a common evaluation set.
- [ ] Run the lab and explain why it is not a framework benchmark.
