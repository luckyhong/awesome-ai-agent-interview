<!-- question-metadata
---
id: MEM-003
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mem-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：记忆设计 48 位作者 / 56 场，常接着问遗忘和过期"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/04-agent-memory/03-memory-forgetting-compression.md
---
-->

# Q3. How should an agent forget or compress accumulating memory?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/04-agent-memory/03-memory-forgetting-compression.md](../../questions/04-agent-memory/03-memory-forgetting-compression.md)

Frequently asked in China: high · How does memory expire or get forgotten?

## 30-second answer

> Separate expiration, deduplication, conflict updates, user deletion and context compaction. They solve different problems. Determine readable records by source, scope and lifetime; merge duplicates while retaining evidence, and update superseded facts under explicit rules. Summaries are lossy: preserve essential constraints and operation state independently.

## Principle

![MEM-003 — principle diagram](../../assets/diagrams/en/mem-003-lifecycle.png)

Editable source: [mem-003-lifecycle.excalidraw](../../assets/diagrams/en/mem-003-lifecycle.excalidraw).

Last week a learner said “20 minutes each day this week,” then on Monday said “40 minutes each evening going forward.” Treat temporary arrangements and persistent preferences separately instead of overwriting every historical record with the newest sentence.

| Mechanism | Use |
|---|---|
| TTL | Temporary constraints stop affecting future retrieval after expiry |
| Deduplication / summary | Reduce repetition while retaining evidence links |
| Supersession | Replace confirmed facts of the same scope; clarify ambiguous conflicts |
| Deletion / revocation | Block reads, then clean indexes, caches and storage according to policy |

Generative Agents combines recency, importance and relevance for retrieval. Ranking signals are not deletion authority. An infrequently used explicit constraint may still matter.

Distinguish logical invisibility from physical purge. Deletion must prevent retrieval and address late updates, derived summaries and cleanup. Real retention obligations depend on the product; immediate physical deletion of every copy is not assumed.

## Runnable Lab

[Mechanism exercise: labs/mem-003](../../labs/mem-003/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/mem-003/lab.py
(cd labs/mem-003 && python3 test_lab.py)
```

A version/expiry fixture with explicit time. Expired arrangements are unreadable; stale writes after deletion are rejected; another user's record is unaffected. It does not implement distributed purging.

## Follow-ups

**L1 (concept):** Can low-importance records always be deleted?
→ No. Explicit constraints, temporary needs and casual history have different retention rules.

**L2 (engineering):** How prevent deleted records from returning?
→ Versioned tombstones, stale-write rejection, derived-index/cache invalidation and read-time state checks.

**L3 (verification):** How validate compaction?
→ Test preserved required facts and stale counterexamples; measure coverage, expiry misuse, deletion leaks and tokens.

## Common pitfalls

- Treating summaries as lossless backups.
- Overwriting facts of different scope blindly.
- Deleting embeddings but leaving caches and summaries.

## Evidence and sources

- [Generative Agents (Park et al., 2023)](https://arxiv.org/abs/2304.03442) — Research on memory retrieval, reflection and planning; not a personal-data deletion policy.
- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — Thread state, cross-thread memory and write/read patterns.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Distinguish expiry, supersession, deletion and summarization.
- [ ] Run expiry, late-write and scope fixtures.
- [ ] Design regression for protected constraints.
