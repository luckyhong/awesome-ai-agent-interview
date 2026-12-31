<!-- question-metadata
---
id: FRM-003
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
source: questions/09-agent-frameworks/03-openai-agents-sdk.md
---
-->

# Q3. What distinguishes the OpenAI Agents SDK?

`Role track` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/03-openai-agents-sdk.md)

## 30-second answer

> The Agents SDK provides higher-level runtime abstractions for model calls, tools, handoffs, sessions and tracing. An Agent is configuration; the Runner drives execution. A handoff transfers active control, whereas an agent-as-tool performs a delegated subtask. Application code still governs permissions, durable state and actual success.

## Principle

For course support, a triage agent may call a specialist to return evidence or hand over the conversation. The distinction is who controls the next turn and final response.

| Abstraction | Design decision |
|---|---|
| Agent / Runner | Instructions, model, tools and budget |
| Tools / handoffs | Delegate work or transfer active control |
| Sessions | History retention, not business transactions |
| Guardrails | Input/output/tool coverage and when to block |
| Tracing | Correlate steps and errors; minimize sensitive data |

Guardrail coverage depends on the execution interface and configuration. An output check cannot undo an action. Approval and business authorization must occur before execution. Pin the SDK and verify model compatibility; provider adapters do not guarantee identical behavior. The distinction from LangGraph is abstraction and control, not inherent performance.

## Follow-ups

**L1 (concept)**：When should we use agent-as-tool?
→ When the original agent retains ownership and consumes a verifiable specialist result.

**L2 (engineering)**：Why separate session and business state?
→ History can be compressed or cleared. Approval, task state and orders need independent trusted storage.

**L3 (verification)**：How should SDK integration be verified?
→ Run fixed traces for invalid tool calls, handoff loops, unapproved writes, failure recovery and trace redaction; record the SDK version.

## Common pitfalls

- Assuming authority transfers with a handoff.
- Treating sessions as transaction databases.
- Using output filtering as pre-action approval.

## Evidence and sources

- [OpenAI Agents SDK — orchestration](https://openai.github.io/openai-agents-python/multi_agent/) — Orchestration patterns and application-controlled flow.
- [OpenAI Agents SDK — Agents](https://openai.github.io/openai-agents-python/agents/) — Agent and Runner abstractions.
- [Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — Guardrail coverage and execution configuration.

## Pass criteria

- [ ] Draw agent-as-tool and handoff flows.
- [ ] Distinguish responsibilities of runner, application and service.
- [ ] Propose guardrail tests for two execution interfaces.
