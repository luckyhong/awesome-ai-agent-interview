<!-- question-metadata
---
id: TRN-002
volume: Career transition
chapter: Career transition
tracks: [application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/02-frontend-to-ai.md
---
-->

# Q2. Moving from frontend to AI application engineering

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/02-frontend-to-ai.md)

## 30-second answer

> Frontend work is more than a chat box: make uncertain, multi-step execution understandable, cancelable and recoverable. Add backend authorization, durable state and evaluation; demonstrate that the UI reflects actual system state.

## Principle

Build a document Q&A page. Number server events monotonically and replay by task and last acknowledged sequence after interruption. Deduplicate events; bind approval to an action ID and parameter digest; late output must not revive cancellation. WHATWG SSE supports Last-Event-ID, but durable, authorized replay is application logic.

A minimal backend includes session, identity, task status and a fixed dataset. Separate time to first token from end-to-end completion and retrieval hits from answer quality. Smooth animation does not prove faster inference.

## Follow-ups

**L1 (concept)**：Why not just render tokens?
→ State and evidence matter beyond text.

**L2 (engineering)**：Does reconnect guarantee replay?
→ Only with durable and authorized server replay.

**L3 (verification)**：How verify?
→ Inject disconnect, duplicates, reordering and another task ID; compare UI and server state.

## Common pitfalls

- Treating UI buttons as authorization
- optimistic UI as tool completion
- showing only a happy-path recording.

## Evidence and sources

- [WHATWG Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [MDN Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Complete the [streaming](../17-backend-foundations/09-websocket-and-streaming.md) and [evaluation](../../docs/RELIABILITY.en.md) exercises, then implement three disconnect tests independently.
