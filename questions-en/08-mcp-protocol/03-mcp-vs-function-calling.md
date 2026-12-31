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

# Q3. How does MCP differ from traditional Function Calling? Does one replace the other?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/08-mcp-protocol/03-mcp-vs-function-calling.md](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md)

Frequently asked in China: high · Common wording in China: What is the difference between MCP and Function Calling? If we have MCP, why do we still need Skills?

## 30-second answer

> One does not replace the other. They are concepts at different levels. Function Calling is a capability **between the model and the application code**: the model can generate a structured "call request". Almost every mainstream large model has this basic capability. MCP is a standardized protocol **between the application and outside data sources or tool services**. It defines how tools and data are discovered, described, and called. Put another way: Function Calling answers "can the model generate a tool-call request?", and MCP answers "where do these tools come from, and how are they connected to the application in a standard way?". The Tools exposed by an MCP Server are still called through the model's Function Calling capability.

## Principle

Separate the two levels first. Function Calling is between the model and the code. MCP is an agreement between the application and outside tools. After MCP is connected, the model still only proposes the call.

![MCP and Function Calling do not replace each other](../../assets/diagrams/mcp-003-vs-function-calling.png)

Source: [mcp-003-vs-function-calling.excalidraw](../../assets/diagrams/mcp-003-vs-function-calling.excalidraw). The figure text is in Chinese.

**They sit at different levels:**

- **Function Calling**: a feature at the level of model capability. Give the model a schema description of a tool, and the model can understand it and, when needed, generate a structured call request that matches the schema. This capability has nothing to do with how the tool is connected to the application, whether it is a function hard-coded in the code or fetched dynamically through an MCP Server. The model does not care where the tool description comes from, as long as the format matches the schema it knows.
- **MCP**: a protocol at the level of application architecture. It defines "how an application fetches, in a standard way, the descriptions of a set of tools or data from an outside Server, and how it sends a call request to the matching Server for execution in a standard way". The Tools exposed by an MCP Server are still "seen" and called by the model through the Function Calling mechanism. MCP solves **where these Tool descriptions come from and how they are managed in one consistent way**. It does not reinvent how the model calls tools.

**How tools were connected before MCP.** Developers had to hard-code the implementation and schema of every tool in the application code. To connect GitHub, you wrote your own code to call the GitHub API and wrote the schema by hand. To also connect Slack, you wrote it all again. The tool implementation was tightly coupled to the application code. Switch to another application framework, and this integration code mostly had to be rewritten.

**With MCP.** The tool implementation moves out into a separate MCP Server. The GitHub team can officially maintain a GitHub MCP Server, and any application that supports MCP can connect to it directly. The application code does not need to implement the tool logic itself. It only needs the general logic of "how to connect to the Server as an MCP Client, and how to pass the descriptions of the Tools the Server provides to the model for Function Calling". **In short, MCP gives Function Calling a plug-and-play supply chain of tools.** It does not replace Function Calling itself.

## Follow-ups

**L1 (concept):** If we have MCP, why do we still need Skills? And where do Workflows and SubAgents fit?
→ MCP handles connecting. A Skill handles how this kind of work is done. A Workflow handles whether the steps can be fixed in advance. A SubAgent handles whether to start a separate executor. All four can be stacked in one project. Do not answer as if they replace each other. How Skills are loaded is in [FRM-006](../../questions/09-agent-frameworks/06-agent-skills.md).

**L1 (concept):** What is wrong with skipping MCP and writing tool schemas and Function Calling by hand?
→ At a small scale, nothing. I write them by hand myself when building a single application. The problem is reuse. A hand-written integration is tied to that one application. Switch frameworks and you rewrite it, and you cannot use the existing ecosystem of Servers. The more general and the more numerous the data sources you connect, the better the case for MCP. With only one internal tool, writing it by hand is simpler.

**L2 (engineering):** If an MCP Server's tool descriptions are badly written, does that affect call accuracy?
→ Yes, and MCP does not help at all. The protocol only guarantees that the description reaches the model unchanged. If the description itself is vague, or the argument explanations are missing, the model still picks the wrong tool or fills in wrong arguments. The craft of tool design (see [tool schema design](../../questions/05-tool-use-function-calling/02-tool-schema-design.md)) applies in full to whoever implements the Server. There is also a newer pitfall: when there are too many tools, the descriptions themselves eat context. The current approach is progressive discovery on demand, instead of handing all of them to the model at once.

**L3 (verification):** Are the tools in your system written by hand or connected through MCP? Why did you choose that? What is the tool-call success rate?
→ If you can explain the tradeoff (how many tools, whether they need to be reused across applications, who maintains them) and give a success-rate number, you have really made the choice. If you say "MCP is the future, so we use MCP for everything", the interviewer will ask about the number of tools and the latency, and if you cannot answer, you are on the back foot.

## Common pitfalls

- Saying MCP replaced Function Calling. What the model sees is still the tool schema. MCP handles where these descriptions come from.
- Forcing MCP on a system with only one internal tool, where connecting costs more than writing it by hand.
- Writing vague tool descriptions on the Server, but expecting the protocol itself to raise call accuracy.

## Evidence and sources

- [Model Context Protocol docs](https://modelcontextprotocol.io/) — the layered relationship between MCP and the model's underlying capability (Function Calling)
- [MCP blog — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — the current spec version; progressive tool discovery is a direction being advanced in the official roadmap
- Evidence note: the layered relationship is from official sources. The tradeoff between writing by hand and using MCP is my own experience, and is the author's inference.

## Pass criteria

- [ ] Say in one sentence that the two are not at the same level
- [ ] Give one scenario where writing by hand fits better, and one where MCP fits better
- [ ] Answer the L3 follow-up with the tool count and call success rate of your own system
