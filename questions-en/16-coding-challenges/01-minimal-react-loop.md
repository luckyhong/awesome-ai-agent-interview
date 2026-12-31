<!-- question-metadata
---
id: COD-001
volume: Foundations
chapter: Coding challenges
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-001/lab.py
asked_in_interviews: 0
source: questions/16-coding-challenges/01-minimal-react-loop.md
---
-->

# Q1. Implement a minimal ReAct agent loop

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/16-coding-challenges/01-minimal-react-loop.md)

## 30-second answer

> The model proposes an action; the application executes it. Inject a model adapter and a read-only tool registry, record the request before its observation, and bound the number of model calls. Exhaustion is not success. Production execution also needs authorization, call IDs, deadlines and side-effect controls.

## Principle

Before opening the reference, implement run_agent_loop(user_input, tools, call_llm, max_steps=6). The adapter returns final_answer or tool_call independent of a vendor wire format. For 2+3, the stub requests add(2,3), the tool returns 5, and the next model call reads the observation and answers. Unknown tools and non-object arguments go down an error branch; return sanitized execution errors.

The message format is a teaching protocol, not a provider API. A real adapter associates assistant calls and results by call ID. A final string does not prove completion; for writes, verify durable state.

## Runnable Lab

Implement first without looking at the reference; then compare against the local code and tests.

[Reference implementation](../../labs/cod-001/lab.py)

```bash
python3 labs/cod-001/lab.py
(cd labs/cod-001 && python3 test_lab.py)
```

Stub model and read-only tool; success, unknown tool and bounded exit; no API.

## Follow-ups

**L1 (concept)**：Why not execute inside the model?
→ The host controls authority and effects.

**L2 (engineering)**：A tool times out?
→ Classify first; bound retries for reads, reconcile ambiguous writes.

**L3 (verification)**：Two steps end with another tool request?
→ Report exhaustion; verify no more than two model calls.

## Common pitfalls

- Treating a model-selected name as permission
- losing the assistant call record
- leaking raw exception text.

## Evidence and sources

- [ReAct paper](https://arxiv.org/abs/2210.03629v1)
- [Anthropic tool-use contract](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)

## Pass criteria

Implement success, unknown tool, bad arguments and exhaustion independently. Add a failing tool and check that the observation does not leak exception details. Explain why this is not a payment executor.
