<!-- question-metadata
---
id: MCP-002
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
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

# Q2. What is MCP's architecture? What do Host, Client, and Server each do?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/08-mcp-protocol/02-mcp-architecture.md](../../questions/08-mcp-protocol/02-mcp-architecture.md)

Frequently asked in China: medium · Common wording in China: How do the MCP client and server split the work? How does one call run from start to finish?

## 30-second answer

> Three roles. The **Host** is the AI app the user actually opens, such as an IDE or a chat client. It owns the interaction and the permissions. The **Client** lives inside the Host. Each Client keeps a one-to-one connection to one Server and handles protocol messages. The **Server** is the side that provides the capability, wrapping a data source or a tool. It exposes Tools (actions), Resources (readable data), and Prompts (templates). One Host can connect to many Servers through many Client instances, and combine what they offer.

## Principle

**Host.** The application the end user runs: Claude Code, an MCP-capable IDE plugin, a chat client. The Host owns the user interaction, permission decisions (which Servers may connect, which actions need confirmation), and the job of gathering capabilities from several Servers for the model.

**Client.** Lives inside the Host. Each Client instance keeps a one-to-one connection to **one** Server and sends and receives messages. The current spec has no protocol session. A connection is not the old initialize session. If a Host wants GitHub and a local filesystem at the same time, it keeps two Client instances.

**Server.** The side that provides the capability. It can be a local process or a remote service. It exposes three kinds of capability:

- **Tools**: functions the model can call to take an action, similar to Function Calling, for example "create a GitHub issue"
- **Resources**: structured context the app can read, such as a file or a database row. Closer to background material than to an action
- **Prompts**: parameterized prompt templates, so a user or app can reuse a standard interaction the Server provides

**Connect and discover.** The Host decides which Servers to connect, and creates one Client per Server. The current spec (2026-07-28) dropped the initialize handshake and the protocol session. Each request carries the protocol version and client capabilities. The Server must implement `server/discover`, which returns supported versions, capabilities, and identity. The client may call it first, or send another request directly. Older tutorials that start with a handshake are describing the 2025 spec. Naming the version in an interview shows you have kept up. When a capability is needed, the Host calls through the matching Client, and the Server returns the result.

## Diagram

Look at the roles first. The Host is the app the user opens. Inside it, each Client talks to only one Server. If one Server dies, it should not take the whole Host down.

![MCP Host, Client, and Server](../../assets/diagrams/mcp-002-architecture.png)

Source: [mcp-002-architecture.excalidraw](../../assets/diagrams/mcp-002-architecture.excalidraw). The figure text is in Chinese.

```mermaid
flowchart TB
    subgraph Host["Host (Claude Code / IDE plugin)"]
        LLM[Model decides]
        C1[Client 1]
        C2[Client 2]
    end

    S1[("MCP Server A<br/>e.g. GitHub")]
    S2[("MCP Server B<br/>e.g. local files")]

    LLM --> C1
    LLM --> C2
    C1 <-->|Tools/Resources/Prompts| S1
    C2 <-->|Tools/Resources/Prompts| S2
```

## Follow-ups

**L1 (concept):** The line between Resources and Tools is sometimes fuzzy. Is "query the database" one or the other?
→ Look at who decides. If the model decides whether to query and what to query, it is a Tool. If the app loads the material into context and the model only reads it, it is a Resource. The same data can be modeled either way. The difference is control: Tools are model-driven, Resources are application-driven, Prompts are user-driven. Those three "who drives it" lines are in the spec. Saying them in an interview is a plus.

**L2 (engineering):** If one Server is slow or down, does it take the Host with it?
→ At the connection layer, no. Each Client talks to one Server, so failure is isolated. A lazy Host can still stall: wait for every Server's tool list before starting the conversation, and one slow Server blocks everyone. My habit is a timeout per Server, load tool lists asynchronously, and if one Server fails, degrade only that Server's capabilities and mark it in the UI. Do not let the user think the tool is still there.

**L3 (verification):** In a Host or Client you built, how many Servers did you connect? How many tools in total? Did you measure how often the model picked the wrong tool?
→ Name the Server count, the tool count, and either a wrong-tool rate or one real wrong-tool case. Once there are many tools, selection accuracy drops. That is the first wall after connecting MCP. Talking only about the architecture diagram usually means it never shipped.

## Common pitfalls

- Calling the Client the app the user opens. The user opens the Host. The Client is inside the Host.
- Still describing protocol sessions from the old spec. Current requests are stateless.
- Letting one slow Server hold up the whole Host, and calling that a problem with the protocol itself.

## Evidence and sources

- [MCP docs — Architecture](https://modelcontextprotocol.io/docs/learn/architecture) — official: Host / Client / Server
- [MCP blog — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — official: the current spec dropped the initialize handshake and protocol session; discovery goes through `server/discover`. The handshake in older tutorials is out of date
- Evidence note: the three roles and who drives each primitive are from official sources. Timeouts and degradation are my own engineering habit, labeled as inference.

## Pass criteria

- [ ] Draw Host—Client—Server with the book closed, and mark the one-to-one connection
- [ ] Say who drives Tools, Resources, and Prompts
- [ ] Answer the L3 follow-up with the Server count and tool count from your own system
