<!-- question-metadata
---
id: MCP-001
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-29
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

# Q1. What is MCP (Model Context Protocol), and what problem does it solve?

`Role track` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/08-mcp-protocol/01-what-is-mcp.md](../../questions/08-mcp-protocol/01-what-is-mcp.md)

Frequently asked in China: medium · Common wording in China: What does MCP run over underneath? How do a local process and a remote service differ?

## 30-second answer

> MCP is an open protocol Anthropic introduced in November 2024 and donated in December 2025 to the Agentic AI Foundation under the Linux Foundation. It standardizes **how an AI application connects to outside data and tools**. Before MCP, every new data source (a database, a filesystem, a third-party API) needed custom integration code for every AI app. M apps times N data sources meant M×N integrations. MCP changes that to: a data source implements an MCP Server once, and any MCP-capable app can connect. Integration cost drops from M×N to M+N. It is often compared to USB-C for AI apps: one connector shape, so you do not re-adapt every device.

## Principle

**The problem before MCP.** Five AI apps (IDE plugins, chat clients) want ten data sources (GitHub, Slack, a local filesystem, a database). If every app writes custom code for every source, that is 50 integrations. A change on either side can break every pairing. That is the M×N integration problem.

**What MCP does.** It defines a standard protocol, based on JSON-RPC: how a data source or tool provider describes what it can do and how it answers a call, and how an AI app discovers and calls those capabilities. The data source implements one MCP Server. Any AI app that speaks MCP (a Client) can connect, without a custom adapter per app. Cost drops from M×N to M+N.

**The three capability types** (details in [MCP architecture](../../questions/08-mcp-protocol/02-mcp-architecture.md)):

- **Tools**: functions the model can call to take an action (similar to Function Calling, but standardized across apps)
- **Resources**: structured data or context the app can read (file contents, database rows)
- **Prompts**: reusable prompt templates

**Why this matters for Agents.** An Agent's ceiling depends a lot on how many good data sources and tools it can reach. Without a standard, every framework rewrites the same connectors. With MCP, the community can share Server implementations, and any app that follows the protocol can reuse them. The [A2A protocol](../../questions/06-multi-agent-systems/05-a2a-protocol.md) shows up for a similar reason: the industry is moving from private integrations toward standard interop.

## Runnable Lab

`labs/mcp-001/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check.

This is a toy, not the MCP protocol. With 3 apps and 2 tools, writing each pair separately takes 6 integrations. A shared contract takes 5. The model only names the tool. The tool side is what actually runs.

## Follow-ups

**L1 (concept):** How is MCP different from a REST API? Why not just use REST?
→ REST answers "how does one machine call another". Each API has its own docs, auth, and parameter conventions, so a model integration still has to be adapted one by one. MCP adds conventions meant for a model to consume: how capabilities are discovered, how they are described, how results come back. REST is the interface. MCP is a standard shape for the instructions a model can read.

**L2 (engineering):** Does MCP only run locally? How do you connect a remote service?
→ Two standard transports: stdio for a local subprocess, Streamable HTTP for a remote service. The remote path changed in 2026. The current spec is the 2026-07-28 version. The protocol layer is stateless: no initialize handshake, no session ID. Each request carries the protocol version and client capabilities. Servers must implement `server/discover`. A client may call it first, or send another request directly; making that call is optional. A remote Server can then scale like an ordinary HTTP service, on stateless infrastructure, without session affinity. Older versions (2025-11-25, 2025-06-18) still have many clients, so servers often have to support both.

**L3 (verification):** You said you integrated MCP. Which Server? Which protocol version? What broke?
→ Name the Server, the transport, and a version-compatibility problem (for example a client still on the old handshake). Reciting "M×N becomes M+N" is not enough. The next question is usually version and transport.

## Common pitfalls

- Calling MCP a replacement for Function Calling. The model still proposes the call through Function Calling.
- Describing the 2025 initialize handshake as if the current spec still used it.
- Only reciting that M×N becomes M+N, without naming a Server you integrated, the transport, and the version.

## Evidence and sources

- [Model Context Protocol docs](https://modelcontextprotocol.io/) — official: the spec and the design motive
- [Anthropic — Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — November 2024 announcement; the original M×N write-up
- [Anthropic — Donating the Model Context Protocol and establishing the Agentic AI Foundation](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) — December 2025: MCP was donated to the Agentic AI Foundation under the Linux Foundation, so it is no longer one company's private protocol. The announcement gave ecosystem numbers at that time: more than 10,000 public Servers, and more than 97 million monthly downloads of the Python and TypeScript SDKs combined
- [MCP blog — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — official note on the current spec and the stateless core
- Evidence note: protocol definition, version, and governance are from official sources. The USB-C comparison is the wording from the original announcement. The ecosystem numbers are a December 2025 snapshot. Do not quote them as today's numbers.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, including M×N to M+N
- [ ] Name the current spec version and its largest change (stateless)
- [ ] Answer the L3 follow-up with a Server you actually integrated
