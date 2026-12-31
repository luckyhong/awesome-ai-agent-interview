<!-- question-metadata
---
id: SYS-004
volume: Distinction
chapter: System design
tracks: [agent, application, fde, platform, on-device]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sys-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：Token 成本 30 位作者 / 33 场；流式与延迟 26 位作者 / 31 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/14-system-design/04-cost-and-latency-optimization.md
---
-->

# Q4. How do you optimize LLM cost and latency?

`Distinction` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/04-cost-and-latency-optimization.md)

China interview survey: medium · See sample scope in the source notes.

## 30-second answer

> Start with traces and task success baselines. Separate input, output, cache, retry, tool and human costs. Cheap routing, context reduction, caches, parallelism and batches have distinct conditions. Streaming may improve time to first output, not necessarily completion. Do not lower quality or authority gates to save money.

## Principle

Assume 100k daily requests, 2,000 input and 500 output tokens each. Hypothetical prices per million: large 10/30 units, small 1/3. All-large input 2,000 and output 1,500 = 3,500/day. If 70% use small with the same lengths, input 740, output 555 = 1,295. If 60% of input is a cache hit billed at 0.1, input becomes 340.4; output remains 555, total 895.4, excluding write premiums. Batch discounts may not stack; use the actual joint distribution by model, cache and batch rather than assuming independence.

| Lever | Measure first |
|---|---|
| Routing | Same evaluation set, critical failures and escalation rate |
| Context/cache | Evidence retention, hit scope and input pricing |
| Parallelism | Critical path, coordination overhead and stragglers |
| Streaming | TTFT, UI display time and complete task latency |
| Offline batch | Wait SLA and actual provider billing |

Measure cost per success: 90 successes for 90 units = 1; 80 for 72 = 0.9, but added critical failures prohibit release. Include failed, canceled and retried runs in spend.

## Runnable Lab

[Local exercise](../../labs/sys-004/lab.py)

```bash
python3 labs/sys-004/lab.py
(cd labs/sys-004 && python3 test_lab.py)
```

Offline cohort pricing model; not provider quotes or measured latency.

## Follow-ups

**L1 (concept)**：Is a cache hit free?
→ Providers differ. Uncached suffixes and output still incur charges.

**L2 (engineering)**：How to reduce P95?
→ Inspect root spans and critical paths by request class; reduce sequential dependencies and bound queueing.

**L3 (verification)**：How to establish no quality regression?
→ Use fixed inputs, evaluation, model contracts and permission bounds; report full success/failure, unit cost and P95.

## Common pitfalls

- Omitting output cost.
- Multiplying correlated routing/cache/batch discounts.
- Treating first output as task completion.

## Evidence and sources

- [OpenAI — Prompt Caching](https://developers.openai.com/cookbook/examples/prompt_caching_201) — Exact-prefix caching and cost mechanism.
- [Anthropic — Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — Cache pricing depends on actual provider rules.
- [China interview survey notes](../../interviews/china-hot/SOURCES.md); not real reports submitted here.

## Pass criteria

- [ ] Compute 3500, 1295 and 895.4.
- [ ] Run cohort billing and explain the correlation counterexample.
- [ ] Name a non-degradable business gate.
