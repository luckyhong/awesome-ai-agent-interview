<!-- question-metadata
---
id: TOL-005
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/tol-005/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-10-19 至 12-20 统计：19 位作者 / 23 场。这段样本不和 8 月到 10 月的排名混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/05-tool-use-function-calling/05-async-long-running-tools.md
---
-->


# Q5. How should an agent handle long-running tool calls?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/05-tool-use-function-calling/05-async-long-running-tools.md](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md)

Frequently asked in China: low · How do you recover after a long-running task is interrupted?

## 30-second answer

> Separate submission, status lookup and completion notification for long tasks. Submission returns a task ID; a worker runs asynchronously and the UI shows observed progress. The agent can persist state and wait without repeated model calls. After restart, reconcile effects using the same task and operation identity. Resuming is not restarting.

## Principle

![TOL-005 — principle diagram](../../assets/diagrams/en/tol-005-durable-job.png)

Editable source: [tol-005-durable-job.excalidraw](../../assets/diagrams/en/tol-005-durable-job.excalidraw).

A course-report job takes minutes. The request returns an ID; a worker handles the job; the learner can close the page and look it up later.

| State | Contract |
|---|---|
| queued / running | Queryable; poll sparingly; show observed progress or stage |
| waiting_approval | Persist exact operation and parameters; recheck after approval |
| succeeded | Persist result or reference for later reads |
| failed / canceled | Give a failure or cancellation reason; never claim success |
| unknown | An external effect is uncertain; reconcile first |

Persist task ID, tenant, version, next stage, operation intent, idempotency key and observed receipts. Progress messages may be lost, duplicated or reordered; durable state is authoritative. After a disconnect, look up the task rather than relying on an old progress bar.

A graph framework can retain session state. LangGraph checkpointers persist thread-scoped graph state for recovery and interrupts; replay can repeat external effects unless operations support safe replay or reconciliation. A checkpoint is not end-to-end exactly-once. Short read operations can remain synchronous.

Cancellation is also a business state. Submitted external work may not be reversible; report cancellation only after observing confirmation.

## Runnable Lab

[Mechanism exercise: labs/tol-005](../../labs/tol-005/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/tol-005/lab.py
(cd labs/tol-005 && python3 test_lab.py)
```

A temporary SQLite file models jobs and an effect table with unique operation identity. Predict what happens if an exception occurs after committing the effect but before recording success: reopening finds the job running, reconciles the effect and records success; the effect count is one. The model does not prove external exactly-once behavior, queue concurrency or cancellation.

## Follow-ups

**L1 (concept):** Are asynchronous and streaming equivalent?
→ No. Async separates request and job lifetimes; streaming conveys progress. They can be combined.

**L2 (engineering):** Report storage succeeded, but the worker crashed before marking success. What next?
→ Reconcile by operation ID and recover the result; do not repeat the write. If reconciliation and idempotency are unavailable, mark unknown.

**L3 (verification):** How do you prove recovery?
→ Inject crashes before submission, after an effect but before receipt, and after receipt. Compare IDs, actual effect counts, recovered outcomes and unknown rates; test duplicate completion notices.

## Common pitfalls

- Using a long HTTP timeout as a job system.
- Treating progress messages as transactional state.
- Replaying writes without checking effects.
- Claiming cancellation before confirmation.

## Evidence and sources

- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — Thread-scoped checkpoint and recovery responsibilities.
- [LangGraph — Interrupts](https://docs.langchain.com/oss/javascript/langgraph/interrupts) — Interrupt and node replay semantics.
- [AWS — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) — Request identifiers, duplicate intents and late arrivals.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Draw job states including unknown.
- [ ] Run the lab and explain why reopening keeps one effect.
- [ ] Explain how local SQLite differs from distributed execution.
