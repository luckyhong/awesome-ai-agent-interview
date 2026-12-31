<!-- question-metadata
---
id: MCP-001
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/08-mcp-protocol/01-what-is-mcp.md
---
-->

# Q1. What does MCP solve?

`Role track` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/08-mcp-protocol/01-what-is-mcp.md)

China interview survey: medium · See the source notes for sampling scope.

## 30-second answer

> MCP is an open protocol between AI applications and external capabilities. Applications discover, read and invoke server capabilities through a shared contract, reducing duplicated integration. MCP does not decide for the model or grant permission: the model proposes, the application governs execution.

## Principle

Take three course assistants that need a catalog and progress service. Pairwise adapters may total six; a shared protocol ideally needs three application adapters plus two server adapters, or five. This counts interfaces, not engineering effort or performance. One application and one tool may be simpler with a direct integration; identity, business schemas and failure semantics still need design.

| Primitive | Example | Purpose |
|---|---|---|
| Tool | Look up course status | Query or act |
| Resource | Course documentation | Addressable content |
| Prompt | Learning summary template | Reusable interaction template |

The 2026-07-28 revision carries protocol metadata per request rather than requiring the old initialization handshake or protocol session. Business state may still be durable.

## Runnable Lab

[Local mechanism exercise](../../labs/mcp-001/lab.py)

```bash
python3 labs/mcp-001/lab.py
(cd labs/mcp-001 && python3 test_lab.py)
```

Standard-library simulation of adapter counts and dispatch. Predict 6 versus 5, then 1 versus 2 with one application and tool. No network or SDK test.

## Follow-ups

**L1 (concept)**：Is MCP a model API?
→ No. It connects the application to capabilities; the model API connects the application to a model.

**L2 (engineering)**：Must all three primitives be implemented?
→ Expose only supported capabilities. Authentication, validation and output handling remain separate concerns.

**L3 (verification)**：How can we measure integration value?
→ Measure changes to add an application or service, contract failures and maintenance effort, including gateway and authorization costs; counts do not imply speed.

## Common pitfalls

- Replacing the call path with a USB-C analogy.
- Treating discovery as permission.
- Mixing old handshake and new request semantics.

## Evidence and sources

- [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) — Versioned protocol, primitives and transports.
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — Stateless core, MRTR and compatibility changes.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Draw model, application and server; identify the executor.
- [ ] Compute adapter counts for 1×1 and 3×2 and state assumptions.
- [ ] Distinguish tools, resources and templates.
