<!-- question-metadata
---
id: MCP-002
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：MCP 原理和传输 25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/08-mcp-protocol/02-mcp-architecture.md
---
-->

# Q2. How do the MCP host, client and server fit together?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/08-mcp-protocol/02-mcp-architecture.md)

China interview survey: medium · See the source notes for sampling scope.

## 30-second answer

> The host is the user-facing application that governs models and permissions. A client implements the protocol for a particular server; a server exposes capabilities and returns results. Discovery, selection, authorization and execution happen along the call path, rather than letting a server take control of the model.

## Principle

A course assistant may connect to catalog and progress servers. The host manages separate clients, credentials, names and deadlines. Two servers offering search need distinct identities.

| Stage | Responsibility |
|---|---|
| Discovery | In 2026-07-28 the client may call `server/discover`; the server must implement it |
| Listing | Fetch contracts with `tools/list`, handle pagination |
| Invocation | Host validates principal, arguments and risk; client sends `tools/call` |
| Result | Server returns content or errors; host decides what the model sees |

The new revision puts protocol version in request metadata and also an HTTP version header. Handle unsupported versions explicitly. Revisions through 2025-11-25 used `initialize`. Compatibility is not a license to blindly replay writes; both eras need business-level verification.

Tools, resources and prompts suggest model-, application- and user-led interactions respectively, but these are interaction conventions, not permission enforcement.

![How do the MCP host, client and server fit together?](../../assets/diagrams/en/mcp-002-architecture.png)

[Editable source](../../assets/diagrams/en/mcp-002-architecture.excalidraw)

## Follow-ups

**L1 (concept)**：Can a host connect to multiple servers?
→ Yes. Manage client instances, credentials and names per source.

**L2 (engineering)**：How do we support both protocol eras?
→ Pin SDK and protocol versions, use defined compatibility probes, record versions and test unsupported-version errors. Do not bypass authentication when upgrades fail.

**L3 (verification)**：Catalog is down while progress works. What now?
→ Deliver verified partial data, identify missing results and inspect correlation IDs, latency and errors. Do not label stale cache as live.

## Common pitfalls

- Confusing client and LLM.
- Equating connection and business success.
- Mixing same-name tools or credentials.

## Evidence and sources

- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host, client and server responsibilities.
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — Stateless core, MRTR and compatibility changes.
- [MCP versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) — Versioning and dual-era compatibility.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Draw the complete query path and separate model from executor.
- [ ] Explain old versus new initialization behavior.
- [ ] Design a regression for name collision or unsupported version.
