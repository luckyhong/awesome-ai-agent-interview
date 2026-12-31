<!-- question-metadata
---
id: FRM-001
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
lab: labs/frm-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：40 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/09-agent-frameworks/01-langgraph-core-concepts.md
---
-->

# Q1. What is LangGraph and how does it relate to LangChain?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/01-langgraph-core-concepts.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> LangGraph is a stateful graph orchestration runtime. Nodes perform work, edges route execution and state holds workflow data; conditional edges support branches and loops. LangChain’s high-level agent interface is built on LangGraph. Checkpoints recover state, but external effects still require idempotency.

## Principle

For a course report:

- State: objective, evidence references, lookup status and operation ID.
- Nodes: retrieve, assess coverage, fetch missing evidence, draft and verify.
- Edges: fetch more when needed, fail at budget, enter an authorized write node only after confirmation.
- Checkpointer: thread-level execution state; store: cross-thread application data. In-memory checkpoints do not survive process restart.

Parallel nodes require explicit reducers (merge rules), not last-writer-wins. Recovery may reexecute unfinished nodes or replay actions after a checkpoint. Persist operation identity before writing; reconcile through business idempotency or actual status. Frameworks cannot make arbitrary external APIs exactly-once.

Explain your own state machine before choosing an abstraction. Use the actual pinned version for code.

## Runnable Lab

[Local mechanism exercise](../../labs/frm-001/lab.py)

```bash
python3 labs/frm-001/lab.py
(cd labs/frm-001 && python3 test_lab.py)
```

Offline minimal graph and replay model, not LangGraph itself. Real deployments need persistent storage, concurrency and restart tests.

## Follow-ups

**L1 (concept)**：Is state just a messages list?
→ No. Messages are one field. Task state, evidence, authorization references and budget can be separate.

**L2 (engineering)**：Checkpoint versus store?
→ The first preserves graph snapshots; the second stores application-defined cross-thread data. Both require tenant isolation.

**L3 (verification)**：Crash after saving a report?
→ Resume by reconciling the same operation ID or safe replay, not merely checking a graph flag.

## Common pitfalls

- Assuming node replay has no side effects.
- One global state dictionary for all tenants.
- Expecting in-memory checkpoints to survive restart.

## Evidence and sources

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — Graph runtime and explicit control flow.
- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — Checkpoints, threads and cross-thread stores.
- [LangGraph — Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) — Checkpoint/replay behavior; idempotency is application design.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Draw a graph with loop, success and failure exits.
- [ ] Explain checkpoint and external operation durability boundaries.
- [ ] Run normal and recovery lab cases.
