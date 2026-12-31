<!-- question-metadata
---
id: MCP-005
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-005/lab.py
asked_in_interviews: 0
source: questions/08-mcp-protocol/05-build-mcp-server.md
---
-->

# Q5. How would you build an MCP server?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/08-mcp-protocol/05-build-mcp-server.md)

## 30-second answer

> Start with a narrow business tool. Design inputs, outputs and errors; register it with an SDK targeting the desired protocol revision, choose stdio or Streamable HTTP, then verify discovery and invocation in a real host. Add authorization, deadlines, observability and version compatibility.

## Principle

Consider a fictional read-only `get_course(course_id)`. The ID is nonempty and length bounded; a missing course yields a business not-found result, not an invented course. Return ID, name and version. Do not expose unrestricted database access.

| Acceptance layer | Check |
|---|---|
| Business function | Valid input, type error, missing record, unauthorized caller |
| Protocol | SDK version, discovery, list, call and error mapping |
| Deployment | stdio stdout reserved for protocol, stderr for logs; HTTP auth |
| Host | Listing, invocation, result correlation and bounded timeout |
| Release | Rate limit, version lock, audit, rollback |

In 2026-07-28 Streamable HTTP sends each request via POST and replies with JSON or request-scoped SSE; stdio uses newline-delimited JSON-RPC. Use versioned SDK examples rather than copying old initialization requirements. HTTP authorization follows protocol and business policies; local process permissions rely on environment and OS controls. The lab covers the business boundary, not protocol compliance.

## Runnable Lab

[Local mechanism exercise](../../labs/mcp-005/lab.py)

```bash
python3 labs/mcp-005/lab.py
(cd labs/mcp-005 && python3 test_lab.py)
```

Standard-library business contract: valid ID, empty ID, absent record, wrong type and denied identity; no SDK or network.

## Follow-ups

**L1 (concept)**：Must a server expose resources and prompts?
→ No. Advertise only implemented capabilities.

**L2 (engineering)**：How should tool errors be represented?
→ Separate protocol or transport failure from execution failure, map business errors through the SDK and record correlation IDs without sensitive stack traces.

**L3 (verification)**：How do we establish real compatibility?
→ Record locked SDK and host versions, protocol revision, actual redacted request/results, invalid input and denial paths. A stub cannot establish interoperability.

## Common pitfalls

- Logging to the stdio protocol stream.
- Testing only a successful lookup.
- Calling a local function test an MCP integration test.

## Evidence and sources

- [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) — Versioned protocol, primitives and transports.
- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Discovery, invocation, arguments and errors.
- [MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) — Two standard transport bindings.
- [Build a server](https://modelcontextprotocol.io/docs/develop/build-server) — SDK and host development entry point.

## Pass criteria

- [ ] Design a read-only tool contract and three failures.
- [ ] Run the local exercise; optionally connect an official SDK and real host.
- [ ] Record which checks cover business logic versus protocol.
