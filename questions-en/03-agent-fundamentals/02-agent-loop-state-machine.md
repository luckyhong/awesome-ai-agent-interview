<!-- question-metadata
---
id: AGT-002
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/agt-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：43 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/02-agent-loop-state-machine.md
---
-->

# Q2. How is an Agent's core execution loop designed?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/02-agent-loop-state-machine.md](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)

Frequently asked in China: high · Common wording in China: How do you understand a Harness? What do the Harness, the Agent Loop, and the Runtime each handle?

## 30-second answer

> An agent loop reads state and asks the model for a final answer or a tool request. A final answer can end the loop. A tool request must pass application-side validation, authorization and approval before execution. Results feed back into state. In production, bound steps, time and cost, and support stopping or resuming after a failure or human decision.

## Principle

![Agent Loop: decision, authorization, execution, and exit](../../assets/diagrams/en/agt-002-agent-loop.png)

Editable source: [agt-002-agent-loop.excalidraw](../../assets/diagrams/en/agt-002-agent-loop.excalidraw).

Continue the course-assistant example. The model needs to know what it has already checked and what is missing. The application needs to know how much budget remains and whether a proposed action is authorized. Together they form runtime state; not all of that state belongs in the model's message history.

| Stage | What the application stores or checks |
|---|---|
| Read state | Goal, constraints, tool history, remaining budget |
| Model decision | Final answer, one or more tool requests, or malformed response |
| Pre-execution gate | Tool existence, argument validity, permissions, approval |
| Execute and record | Call IDs, actual results or errors, execution state |
| Continue or exit | Completion, exhausted budget, human input, unrecoverable error |

**Human approval comes before a side effect.** Save the pending action's arguments and ID while waiting. Denial, expiry, or changed arguments are not approval of the original request. With a write, consider the case where execution succeeded but its reply was lost; resuming must not blindly repeat the action.

```mermaid
flowchart TB
    S[Read state and budget] --> B{Budget remains and not canceled?}
    B -->|No| X[Stop or hand off]
    B -->|Yes| M[Model decides]
    M -->|Final answer| F[Deliver answer]
    M -->|Tool request| G{Validate and authorize}
    G -->|Denied| R[Record denial]
    G -->|Approval needed| H[Pause; save exact request]
    H -->|Approved; recheck| E[Application executes]
    H -->|Denied or expired| X
    G -->|Allowed| E
    E --> R
    R --> S
```

A model saying a task is done does not prove the real-world outcome. If it says it submitted a ticket, verify the actual submission. See the outcome layer in [Agent evaluation](../11-evaluation-observability/01-how-to-evaluate-agents.md).

### Loop, harness, and runtime

Terminology overlaps across products. One useful decomposition is:

| Term | Responsibility |
|---|---|
| Agent loop | Model decisions, dispatch, feedback, exit conditions |
| Harness | Tool registration, context assembly, budgets, approval and validation |
| Runtime | Task/session lifecycle, persistence, cancellation, recovery, versioning and execution isolation |

When context grows, first consider trimming irrelevant tool output. Then decide whether to keep originals externally, summarize older material, or discard expired history. Do not arbitrarily remove system instructions, task constraints or unfinished tool call/result pairs. See [context window management](../10-context-engineering/02-context-window-management.md).

## Runnable Lab

[Principle exercise labs/agt-002](../../labs/agt-002/lab.py) uses a deterministic model stub and in-memory state. No network or real writes.

```bash
python3 labs/agt-002/lab.py
cd labs/agt-002 && python3 test_lab.py
```

Predict the write count before and after approval. The first run returns `paused` with zero writes. Approval of the same pending request resumes the run, returning `done` with one write. The tests also cover denial, duplicates, unknown tools and exhausted budget. Here `done` means the loop ended, not that every task succeeded.

**Limit:** the budget counts model decisions only, not total duration or spend. State and receipts are in memory. A real service needs persistence and tests for crashes, concurrent retries and changing permissions. In-process deduplication is not an exactly-once guarantee for external operations. See the [COD-001 coding exercise (Chinese)](../../questions/16-coding-challenges/01-minimal-react-loop.md) for a timed implementation drill.

Approval is trusted application state. A truthy string such as "false" is not a boolean approval. The lab rejects it before consuming the pending request.

## Follow-ups

**L1 (concept):** How is an agent loop different from an ordinary API loop?
→ Not the while statement but who chooses the next step. The model can propose runtime actions; the application still owns authorization and termination.

**L2 (engineering):** A write succeeds but the process crashes before saving its result. What now?
→ Persist the operation intent and idempotency key first. On recovery, query external state or use a supported idempotent interface to reconcile it. If the result is unknown, preserve that fact and follow a recovery or human policy. Idempotency means repeats should not produce additional intended effects.

**L2 (engineering):** How do you prevent repeated calls?
→ Trace recent calls and inputs, look for repeated failures or no progress, and set step, time and cost budgets. At the limit, return verified partial results or hand off. Repetition alone is not always wrong: paging and polling may need it.

**L3 (verification):** How would you diagnose budget exhaustion in production and handle in-flight tasks across deployments?
→ Record task ID, steps, latency, exit reason, versions and pending calls. Measure limit hits and user outcomes by task type. Decide whether old tasks finish on their current version or resume after compatibility checks. For a Lab-only project, say what you still need to measure.

## Common pitfalls

- Executing the proposed write before approval.
- Limiting steps but not tool duration or overall budget.
- Resuming without reconciling whether the side effect already happened.
- Treating final model text as proof that an action succeeded.

## Evidence and sources

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents): feedback-driven tool loops and stopping conditions.
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf): run loops, exit conditions and safety controls.
- The component decomposition, budgets and recovery design above are engineering recommendations; actual execution semantics depend on the implementation.

## Pass criteria

- [ ] Draw the direct-answer, execute, deny, and approval branches without looking.
- [ ] Run the Lab and verify zero writes before approval or after denial; explain budget exhaustion.
- [ ] Explain the roles of loop, harness and runtime, including where they overlap.
- [ ] Design a test for successful execution with a lost reply, including how to avoid repeating a write.
