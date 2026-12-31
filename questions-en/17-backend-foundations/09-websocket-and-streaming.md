<!-- question-metadata
---
id: BKE-009
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-009/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：26 位作者 / 31 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/17-backend-foundations/09-websocket-and-streaming.md
---
-->

# Q9. SSE or WebSocket for streaming AI outputs?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/09-websocket-and-streaming.md)

China interview survey: medium · See sample scope in the source notes.

## 30-second answer

> For one-way task progress evaluate SSE first: HTTP event streams carry IDs and can resume via a cursor, provided the server retains history. WebSocket suits continuous bidirectional interaction such as voice or collaboration. Never execute partial streamed JSON; require complete input, authorization and operation receipts.

## Principle

SSE uses text/event-stream, blank-line-delimited events with id, event and data fields. EventSource reconnect carries Last-Event-ID. If retained history is gone, report expired cursor and recover from an authorized snapshot. Native browser EventSource cannot set arbitrary custom headers; use an appropriate cookie design or fetch streaming. Test proxy buffering, heartbeats and timeouts.

| Path | Concern |
|---|---|
| SSE | One-way, ordered replay, buffering, separate task lifecycle |
| WebSocket | Duplex, heartbeat, backpressure, auth and reconnect |
| Ordinary GET | Short requests or polling; not every operation needs streaming |

Tool deltas may interleave. Buffer by invocation/call ID, deduplicate by event ID, parse type and required fields after completion, then authorize and execute idempotently. A replayed event is not a new call. Disconnect does not guarantee cancellation or undo.

## Runnable Lab

[Local exercise](../../labs/bke-009/lab.py)

```bash
python3 labs/bke-009/lab.py
(cd labs/bke-009 && python3 test_lab.py)
```

Standard-library assembly by call ID and event deduplication; no actual SSE transport or tool side effect.

The lab rejects duplicate JSON keys, extra fields and malformed event envelopes. Successful assembly means ready for authorization, not tool execution.

## Follow-ups

**L1 (concept)**：Does SSE guarantee replay?
→ It provides reconnect and cursor semantics; server must retain and authorize history.

**L2 (engineering)**：How handle interleaved calls?
→ Separate per-call buffers; event ID identifies chunks, not invocation.

**L3 (verification)**：What to test?
→ Disconnect, reconnect, duplicate/interleaved deltas, invalid JSON, expired cursor, cross-tenant reads and replay after done.

## Common pitfalls

- Executing partial JSON.
- One global buffer for multiple calls.
- Equating disconnect with cancellation.

## Evidence and sources

- [WHATWG — Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html) — SSE format, reconnection and Last-Event-ID.
- [RFC 6455 — WebSocket](https://www.rfc-editor.org/rfc/rfc6455.html) — Bidirectional frame protocol.
- [NGINX — proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) — Proxy buffering configuration.
- [China interview survey notes](../../interviews/china-hot/SOURCES.md); not real reports submitted here.

## Pass criteria

- [ ] Compare SSE, WebSocket and polling.
- [ ] Run interleaving and duplicate fixtures.
- [ ] Design cursor retention and expiry policy.
