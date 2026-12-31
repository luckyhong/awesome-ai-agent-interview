<!-- question-metadata
---
id: AGT-007
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：20 位作者 / 23 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/07-what-is-an-agent.md
---
-->

# Q7. What is an AI Agent, really? How is it different from a chatbot or RPA?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/07-what-is-an-agent.md](../../questions/03-agent-fundamentals/07-what-is-an-agent.md)

Frequently asked in China: medium · Common wording in China: How do you understand an Agent? How is it different from one ordinary model call?

## 30-second answer

> An agent is a system working toward a goal. The model chooses the next step from the current state, the application carries out permitted actions, and the results feed back into the model. It can change course, stop, or ask for help. In a workflow, code largely determines the route; an agent delegates some of those decisions to the model. Tool use or external writes alone do not settle the distinction.

## Principle

Suppose a learner asks, “Where did I stop, and what does the next lesson require?”

- A chat model can reply but may not know the learner's progress.
- A fixed flow checks progress, retrieves course requirements, and assembles an answer. This is a workflow with a model.
- If the model can decide from those results whether to look up the requirements, clarify the course name, or ask a person, the system is more agentic.

The key is **who determines the next step**. A large language model (LLM) can propose an action based on context. Tools provided by the system perform database reads, network requests, or writes. An application programming interface (API) connects them. A read-only research agent can be an agent without changing any external state.

| System | Who controls the route? | Good fit |
|---|---|---|
| Single model call / ordinary chat | Input → response | Explanation or rewriting |
| Workflow | Code defines steps and branches, optionally with model calls | Routine order verification |
| RPA (robotic process automation) | Rules, scripts, or UI actions | Repetitive data entry and reconciliation |
| Agent | Model chooses among bounded actions based on feedback | Research or troubleshooting with an uncertain path |

These categories are not mutually exclusive. A chatbot interface may contain an agent, RPA can be an agent's tool, and an agent can be a step in a larger workflow. The interface or product name is not the deciding factor.

```mermaid
flowchart TB
    Q[User goal] --> P{Decision path}
    P -->|Predetermined| W[Workflow or rules]
    P -->|Model chooses from feedback| M[Model proposes next step]
    W --> O[Deliver result]
    M --> G{Permission and budget}
    G -->|Allowed| T[Tool or data]
    T -->|Feed back result| M
    M -->|Complete| O
    G -->|Approval or limit| H[Pause or stop]
```

An agent costs something: more calls can increase latency and cost, and decisions are less predictable. Keep deterministic flows when they suffice. Introduce agentic choices where runtime judgment adds value. Production systems need permission checks and stopping conditions; see [Agent Loop](02-agent-loop-state-machine.md).

## Classify these examples

Try before looking.

1. Always look up an order and then use the model to summarize it.
2. Research public material, choosing whether to search again or summarize. No writes.
3. A model proposes a refund, and the system checks identity, amount, and approval before acting.

<details>
<summary>Suggested reasoning</summary>

1 is a workflow. 2 can be an agent, even though it is read-only. 3 depends on whether the model can choose and adapt the task route; having a refund tool alone does not prove it. Refund authorization belongs to the application in either case.

</details>

## Follow-ups

**L1 (concept):** Can a system that chooses only one tool once be an agent?
→ Describe its scope of autonomy rather than arguing over the label. A dynamic choice is a degree of agency; adapting repeatedly to feedback requires a loop, state, and conditions for stopping. Frameworks use the word differently.

**L2 (engineering):** Would you put an entire customer-support flow in an agent?
→ No. Keep identity, permissions, accounting and refund approvals in deterministic application rules. Use the model for ambiguous intent, retrieval, and adapting plans. Compare completion, cost and human intervention on equivalent tasks before choosing.

**L3 (verification):** How would you prove your agent is more suitable than a fixed flow?
→ Use the same clear and ambiguous tasks for both. Record the paths, completion conditions, latency and failures. Show a case where adaptation helped and one where it failed. If you have no measured data, explain how you would obtain it instead of presenting a demo as production evidence.

## Common pitfalls

- Assuming any LLM or function call makes an agent. Identify who controls the route.
- Treating an external write as necessary. Read-only agents can make decisions too.
- Replacing reliable business rules with probabilistic choices for no measurable benefit.
- Confusing autonomy with authorization.

## Evidence and sources

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents): predefined workflows versus model-directed agents, and the case for simple solutions.
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf): core building blocks, tools, and execution control.
- The course scenario and classification drills are instructional examples; the comparison exercise is an engineering recommendation, not a universal interview rubric.

## Pass criteria

- [ ] Explain the control-flow distinction in 30 seconds without looking.
- [ ] Classify all three examples and explain why a read-only agent qualifies.
- [ ] Draw how the model, application, tools and state relate, including the permission check.
- [ ] Design a fair comparison with a fixed workflow and give a reason not to use an agent.
