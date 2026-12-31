<!-- question-metadata
---
id: MAS-005
volume: Role track
chapter: Multi-agent systems
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/06-multi-agent-systems/05-a2a-protocol.md
---
-->

# Q5. What does the Agent2Agent (A2A) protocol solve?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/06-multi-agent-systems/05-a2a-protocol.md)

## 30-second answer

> A2A standardizes interaction with independent agent services: discover remote capabilities, send requests, track tasks and retrieve artifacts without knowing the remote implementation. MCP primarily exposes tools and data; A2A covers agent interaction and task lifecycle. Neither automatically establishes trust.

## Principle

Use A2A v1.0.1 concepts, rather than treating release candidates or every SDK as identical. A course assistant delegates a report:

1. Obtain an Agent Card from a configured trusted service to learn capabilities, endpoint and authentication requirements.
2. Authenticate and define delegation scope; send a Message composed of Parts.
3. A simple request may yield a Message directly; longer work may yield a Task whose ID tracks progress.
4. Supply requested input under the protocol; an Artifact is a deliverable rather than a chat message. Validate its identity, version and content.
5. Cancellation or timeout does not guarantee reversal of external effects; reconcile remote and business state.

A card describes capability, not identity proof. Verify bindings, versions, extensions and auth rather than relying on names. Cross-organization disclosure needs separate authorization.

![What does the Agent2Agent (A2A) protocol solve?](../../assets/diagrams/en/mas-005-a2a-vs-mcp.png)

[Editable source](../../assets/diagrams/en/mas-005-a2a-vs-mcp.excalidraw)

## Follow-ups

**L1 (concept)**：Can A2A and MCP coexist?
→ Yes. A remote agent may use MCP tools internally to access course data.

**L2 (engineering)**：What if a remote task times out?
→ Keep the task ID and query or cancel as supported. Distinguish unknown outcome from failure; avoid duplicate task creation.

**L3 (verification)**：How should interoperability be tested?
→ Verify version, auth denial, direct messages, long tasks, input requests, completed tasks without artifacts and cancellation; record actual versions.

## Common pitfalls

- Assuming every request returns a Task.
- Treating a card as permission.
- Equating terminal status with a valid result.

## Evidence and sources

- [A2A v1.0.1 — Core concepts](https://a2a-protocol.org/v1.0.1/topics/key-concepts/) — Versioned card, message, task and artifact concepts.
- [A2A — Life of a Task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — Task and artifact lifecycle.
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host, client and server responsibilities.

## Pass criteria

- [ ] Draw discovery through result validation.
- [ ] Distinguish Message, Task and Artifact.
- [ ] Explain why a timeout should not trigger blind resubmission.
