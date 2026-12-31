<!-- question-metadata
---
id: AGT-006
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/agt-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：11 位作者 / 12 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md
---
-->


# Q6. How do you prevent agent loops and hallucinated tools?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md](../../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)

Frequently asked in China: low · What if an agent repeats itself before reaching its step limit?

## 30-second answer

> Enforce step, time and cost limits, then detect repeated actions that make no progress. Validate tool registration, arguments and permissions before execution; return structured errors with bounded recovery. Identical requests are not inherently loops: polling may be legitimate. Progress matters more than string equality.

## Principle

![AGT-006 — principle diagram](../../assets/diagrams/en/agt-006-loop-guards.png)

Editable source: [agt-006-loop-guards.excalidraw](../../assets/diagrams/en/agt-006-loop-guards.excalidraw).

Two calls to `get_job(job_id="42")` are not necessarily a loop. A change from queued to running is progress. Repeated unchanged states beyond the polling policy may justify waiting, stopping or handing off.

| Guard | Purpose |
|---|---|
| Total budget | Charge decisions and tools; do not reset on replanning |
| Registry and schema | Unknown names or malformed arguments never execute |
| Access and approval | Valid structure is not permission |
| Progress checks | Throttle or stop repeated failures/no-progress actions |
| Observable outcomes | Distinguish completed, exhausted, pending and unrecoverable |

Group logs by stable tool name, canonical arguments and task scope. Do not deduplicate writes by arguments alone: two distinct operations may have identical parameters; retries reuse the operation's idempotency key. See [TOL-004](../05-tool-use-function-calling/04-error-retry-fallback.md).

Strict tool modes can constrain supported structure. They do not establish correct tool choice, object existence or permission. Tool-returned text is data and cannot grant additional authority.

## Runnable Lab

[Mechanism exercise: labs/agt-006](../../labs/agt-006/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/agt-006/lab.py
(cd labs/agt-006 && python3 test_lab.py)
```

Predict whether identical requests with changing status stop. Fixed status traces and thresholds demonstrate rejection of unknown tools, no-progress exits and budget exhaustion, not general semantic-loop detection.

## Follow-ups

**L1 (concept):** What happens to an unknown tool?
→ Reject before execution; return valid choices or explicit failure; permit bounded correction.

**L2 (engineering):** How do you avoid false positives on polling?
→ Define intervals and terminal states. Use observed status transitions; request count is not business progress.

**L3 (verification):** How do you measure the guards?
→ Label no-progress and legitimate polling traces; report detection and false-stop rates, exit reasons and budget exhaustion.

## Common pitfalls

- Treating every repeated call as a loop.
- Executing a strict result without authorization.
- Unbounded recovery from structured errors.

## Evidence and sources

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Distinguishes predefined orchestration from model-directed execution and discusses feedback and stopping.
- [Claude — Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) — Constrained decoding and structure; authorization and progress checks belong to the application.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Write traces for unknown tools, productive polling and stalled polling.
- [ ] Run the lab and explain why queued → running is allowed.
- [ ] Explain budget and idempotency interaction.
