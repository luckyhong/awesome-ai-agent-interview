<!-- question-metadata
---
id: AGT-004
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：17 位作者 / 23 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/04-agent-vs-workflow.md
---
-->

# Q4. Where is the line between an Agent and a Workflow? When should you not use an Agent?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/03-agent-fundamentals/04-agent-vs-workflow.md](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md)

Frequently asked in China: low · Common wording in China: What is the difference between an Agent and a Workflow? Why does this scenario suit a Workflow?

## 30-second answer

> First look at who decides the next step. If the path is written in code and the model only fills in content, it is a Workflow. If the model decides on the spot which tool to call next and whether to go again, it is an Agent. If the steps can all be listed, if latency and cost must be stable, or if a mistake cannot be undone, do not use an Agent. The question that used to cover "when not to use an Agent" on its own has been merged into this one.

## Principle

Ask one question first: who decides the next step? If code decides, it is a Workflow. If the model decides on the spot, it is an Agent.

![The boundary between a Workflow and an Agent](../../assets/diagrams/agt-004-workflow-boundary.png)

Source: [agt-004-workflow-boundary.excalidraw](../../assets/diagrams/agt-004-workflow-boundary.excalidraw). The figure text is in Chinese.

In *Building Effective Agents*, Anthropic gives a widely cited distinction:

- **Workflow**: LLMs and tools are orchestrated along **code paths written in advance**, for example "classify the intent first → route by the classification result to the matching fixed processing chain → generate the final reply". Even if every step calls an LLM, the overall **control flow is deterministic**. The developer knows which step is running and what comes next.
- **Agent**: the LLM **decides the control flow on its own at runtime**. Whether to call a tool, which one, with which arguments, whether to call again, and when the task is done: these decisions are left to the model. They are not branch logic written in advance.

**Why prefer a Workflow.** The benefits of determinism are real. Unit tests are easy to write. When something fails, it is easy to locate the exact node. Cost and latency can be estimated. Behavior is predictable, which matters especially in settings that demand stability, such as customer service and finance. Many needs that "look like they need an Agent" turn out, once broken down, to be a few fixed steps with an LLM generating content or making a judgment at each step. A Workflow covers them, and there is no need to take on the complexity and unpredictability of an Agent.

**When an Agent is really needed.** When the number and order of steps **cannot be listed in advance**. For example, "research an open-ended question for me and give a conclusion": how many searches are needed, which keywords to search, and whether to follow up all depend on intermediate results. A Workflow's fixed DAG structure cannot cover this kind of openness. Only then is it worth bringing in an Agent's ability to decide on its own, along with the uncertainty and debugging cost that come with it.

My rule of thumb: **start with a Workflow, and bring in an Agent submodule locally only when you clearly hit "an explosion of branches that a fixed path cannot cover"**, instead of starting with one big Agent that covers the whole system.

**Do not use an Agent at all in these cases:**

1. The steps can be drawn as a complete flowchart. A fixed path is easier to test and cheaper.
2. Latency or cost must be stable. You do not know in advance how many rounds an Agent will run, and in the worst case it runs up to the step limit.
3. A mistake cannot be undone. For transfers, deleting data, or sending messages to outside parties, let the model make a suggestion, and ask a person before executing. The confirmation screen should state clearly what will be done, what the parameters are, and which information it is based on.
4. A regular expression or a few rules can solve it. Wrapping it in an Agent only adds uncertainty.

Not using an Agent does not mean not using a model. Every step in a Workflow can call a model. What is ruled out is deciding the path on its own, not the model itself.

## Diagram

```mermaid
flowchart TB
    subgraph WF["Workflow: fixed path"]
        direction LR
        W1[Intent classification] --> W2{Route}
        W2 -->|type A| W3[Fixed chain A]
        W2 -->|type B| W4[Fixed chain B]
        W3 --> W5[Generate reply]
        W4 --> W5
    end

    subgraph AG["Agent: path decided by the model"]
        direction LR
        A1[LLM decides] -.chooses dynamically.-> A2[Tool 1]
        A1 -.chooses dynamically.-> A3[Tool 2]
        A1 -.chooses dynamically.-> A4[Answer directly]
        A2 --> A1
        A3 --> A1
    end
```

## Follow-ups

**L1 (concept):** Is a system that uses an LLM called an Agent?
→ No. Look at who owns the control flow. If the path is fixed in code and the LLM only fills in content, it is a Workflow. If the model decides at runtime what to do next, it is an Agent. The name does not matter. The boundary has to be clear.

**L2 (engineering):** How do you mix a Workflow and an Agent? Where do you draw the boundary?
→ A top-level Workflow orchestrates the business stages. The step with high uncertainty is wrapped as an Agent submodule, which looks like a single node from outside. Draw the boundary at "can the path of this step be listed in advance". What can be listed belongs to code. What cannot belongs to the model. Give the submodule a step limit and a timeout, so it cannot stall the whole flow.

**L3 (verification):** Give an example where you removed an Agent and went back to a Workflow. Why did you remove it? How did the metrics change afterward?
→ This question tests judgment, not technique. Being able to say "we planned to use an Agent, but after breaking it down there were only three fixed branches, and after going back to a Workflow latency and cost dropped by this much" scores more than describing ten Agent architectures. When judging whether "the uncertainty is high enough", it is best to let historical logs speak: how many different paths people took for this kind of task, and what share the most common few paths covered.

## Common pitfalls

- Calling a system an Agent because it uses an LLM. If the path is written in code, it is a Workflow.
- Forcing an Agent on a task whose steps can all be listed in advance. Latency and cost become harder to control.
- In a mixed architecture, an Agent submodule with no step limit and no timeout, which stalls the whole flow.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — official: the distinction between Workflow and Agent, and the five Workflow patterns (Prompt Chaining / Routing / Parallelization / Orchestrator-Workers / Evaluator-Optimizer), all come from this post
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — official: three criteria for when building an Agent is worth it
- Evidence note: the definition and the criteria have official sources. "Start with a Workflow and bring in an Agent locally" is the direction both official sources agree on, and I follow it.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Given a requirement, decide within two minutes whether it needs a Workflow or an Agent, and explain why
- [ ] Answer the L3 follow-up with numbers from your own project
