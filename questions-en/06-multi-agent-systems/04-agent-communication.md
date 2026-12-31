<!-- question-metadata
---
id: MAS-004
volume: Role track
chapter: Multi-agent systems
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mas-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：多 Agent 50 位作者 / 63 场，常接着问怎么通信"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/06-multi-agent-systems/04-agent-communication.md
---
-->

# Q4. Message passing or shared state: how should agents communicate?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/06-multi-agent-systems/04-agent-communication.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> Message passing makes handoffs explicit and supports isolation between services. Shared state coordinates one workflow but needs field ownership and conflict rules. A common combination sends tasks as messages, persists progress and references artifacts by ID.

## Principle

Two specialists read report version 3 and modify it independently. Blind writes lose an update. Use disjoint patches or compare-and-set (CAS) with a version; return conflicts to the owner for deliberate merge.

| Mechanism | Minimum contract |
|---|---|
| Message | Task ID, objective, input references, output schema, deadline |
| State | Version, field owner, merge rule, checkpoint |
| Artifact | ID, version, provenance, integrity, access scope |

Messages may duplicate, arrive late or out of order; shared state may race. Define persistence, acknowledgments, completion and conflict behavior. Do not merely copy chat history. Use authorized references rather than entire customer profiles across services. LangGraph checkpoints and cross-thread stores are distinct abstractions.

## Runnable Lab

[Local mechanism exercise](../../labs/mas-004/lab.py)

```bash
python3 labs/mas-004/lab.py
(cd labs/mas-004 && python3 test_lab.py)
```

Standard-library versioned update and result deduplication; not a message broker or database.

## Follow-ups

**L1 (concept)**：Does sharing state guarantee consistency?
→ No. Concurrent writes need version checks or deterministic reducers; durability does not guarantee correct business merging.

**L2 (engineering)**：What about duplicate completion events?
→ Deduplicate by task and artifact version; conflicting content under the same ID is a conflict, not a duplicate.

**L3 (verification)**：How do we diagnose ordering failures?
→ Correlate parent task, message IDs, artifact versions, timestamps and transitions; replay duplicates and late events to verify no state regression.

## Common pitfalls

- Replicating all conversation history.
- Assuming exactly-once delivery.
- Allowing stale versions to overwrite current state.

## Evidence and sources

- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — Checkpoints, threads and cross-thread stores.
- [A2A v1.0.1 — Core concepts](https://a2a-protocol.org/v1.0.1/topics/key-concepts/) — Versioned card, message, task and artifact concepts.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Design a task envelope and artifact reference.
- [ ] Explain CAS versus deduplication.
- [ ] Run conflict, duplicate and isolation fixtures.
