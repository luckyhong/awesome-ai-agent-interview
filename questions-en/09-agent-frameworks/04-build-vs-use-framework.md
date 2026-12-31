<!-- question-metadata
---
id: FRM-004
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
lab: labs/frm-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：LangGraph、LangChain 用不用，40 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/09-agent-frameworks/04-build-vs-use-framework.md
---
-->

# Q4. When should you write your own agent loop?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/04-build-vs-use-framework.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> A small task with a few tools and clear flow may be easiest to understand and test with a custom loop. Complex state graphs, durable recovery, approval, parallelism or observability may justify a framework. Even a minimal loop needs termination, validation, authorization and explicit failure states.

## Principle

The loop consumes model intent, validates schema and permission, invokes a tool, correlates its output, updates state and checks termination. A turn limit alone does not ensure success; report failure or verified partial output on exhaustion.

| Requirement | Custom loop responsibility |
|---|---|
| Retries | Error classification, shared deadline, idempotency |
| Context | Budget, independent authority, compression boundaries |
| Recovery | Checkpoint, reconcile external state |
| Observability | Task ID, state, evidence and redaction |
| Termination | Turn/time/cost budget and explicit terminal state |

Even with a framework, verify each is configured. Separate business tools from model adapters, establish regressions first and replace orchestration when useful. Do not reimplement mature authentication protocols merely to build a custom business loop.

## Runnable Lab

[Local mechanism exercise](../../labs/frm-004/lab.py)

```bash
python3 labs/frm-004/lab.py
(cd labs/frm-004 && python3 test_lab.py)
```

Standard-library model-event simulation; no LLM. Check step count, explicit error status and actual invocation count.

## Follow-ups

**L1 (concept)**：Does any loop make an agent?
→ No. Fixed programs loop too; model involvement in decision and next-step selection matters.

**L2 (engineering)**：What about repeated identical calls?
→ Bound budget and detect lack of progress; cache only safely repeatable reads. Prompts alone cannot enforce termination.

**L3 (verification)**：How do we verify migration?
→ Use the same fixed inputs, tool stubs, injected failures and real outcome checks; compare success, cost, denial and recovery.

## Common pitfalls

- Omitting authorization or deadlines in custom code.
- Treating framework installation as implementation success.
- Retrying unknown writes as though no effect happened.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Orchestration patterns and simplicity; numerical examples here are illustrative.
- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — Graph runtime and explicit control flow.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Implement minimal loop state transitions.
- [ ] Test limit, direct completion, unknown action and tool failure.
- [ ] Explain when a stateful runtime becomes worthwhile.
