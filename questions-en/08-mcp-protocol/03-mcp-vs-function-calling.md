<!-- question-metadata
---
id: MCP-003
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：Skill、MCP、Function Calling 边界 47 位作者 / 59 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/08-mcp-protocol/03-mcp-vs-function-calling.md
---
-->

# Q3. Does MCP replace Function Calling?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> No. Function calling lets a model propose a structured invocation; MCP connects an application to external capabilities. A host may translate MCP tool descriptions into model schemas and translate model outputs back into MCP requests. Skills supply procedures, not authorization.

## Principle

| Layer | Input and output |
|---|---|
| Model interface | Tool descriptions → name, arguments, call ID |
| Application | Validate arguments, permission, approval, routing and correlation |
| MCP | Tool listing, invocation request, service result |
| Business service | Database query or business action |

For `course_progress(course_id)`, the model proposes intent. The application derives identity from the authenticated user, never from a model-provided identity field. It may invoke a local function or connect to a course server via MCP. Results return as tool messages. A client need not use an LLM, and model tools need not use MCP.

Start with a direct internal read function. Evaluate MCP when independent maintenance and reuse across hosts justify integration overhead. A provider-managed connection may hide adapters but does not eliminate permission boundaries.

![Does MCP replace Function Calling?](../../assets/diagrams/en/mcp-003-vs-function-calling.png)

[Editable source](../../assets/diagrams/en/mcp-003-vs-function-calling.excalidraw)

## Follow-ups

**L1 (concept)**：How are skills different?
→ Skills package task-specific procedures and resources; MCP standardizes capability interfaces. They can coexist.

**L2 (engineering)**：Model and service schemas disagree. What now?
→ Convert and reject unsupported arguments in the adapter. Respect the executor’s contract; never ask a model to invent permissions.

**L3 (verification)**：What should be tested when changing models?
→ Fixed tool selection, argument and denial fixtures, timeout and correlation paths. Measure business success, not merely valid JSON.

## Common pitfalls

- Claiming MCP replaces function calling.
- Passing model-supplied identities directly.
- Treating conversion success as business success.

## Evidence and sources

- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Discovery, invocation, arguments and errors.
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host, client and server responsibilities.
- [OpenAI Agents SDK — Tools](https://openai.github.io/openai-agents-python/tools/) — Application tool and nested agent interfaces.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Draw local and MCP paths for the same query.
- [ ] Distinguish skills, model tool calling and MCP.
- [ ] Name three contract and security tests for a model change.
