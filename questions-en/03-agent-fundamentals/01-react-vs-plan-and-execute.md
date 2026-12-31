<!-- question-metadata
---
id: AGT-001
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 32 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md
---
-->

# Q1. How do ReAct and Plan-and-Execute differ?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md](../../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)

Frequently asked in China: medium · Common wording in China: What are the drawbacks of ReAct? Which scenarios suit ReAct, and which suit planning first and executing after?

## 30-second answer

> ReAct thinks and acts in a loop: each step alternates reasoning and acting, and the next step is chosen after the tool returns. Plan-and-Execute plans first: it writes a full step list, then runs the steps in order or in parallel. It usually does not replan unless you add a re-planning step. ReAct is flexible and fits exploratory tasks. Plan-and-Execute is easier to control, and fits tasks whose steps are clear and whose cost you want to estimate up front.

## Principle

**ReAct (Reasoning + Acting)** comes from the paper *ReAct: Synergizing Reasoning and Acting in Language Models* (2022). The loop is:

```
Thought → Action → Observation → Thought → Action → Observation → ... → Final Answer
```

After each Action, the model sees the real Observation (the tool result) and reasons again about the next step. The gain is that **it can change course from what actually happened**. If the first search found nothing useful, it can retry with another keyword. The cost is **one model call per step**. Long tasks get slower and more expensive, and the model can guess the next step when it does not yet have enough information.

**Plan-and-Execute** works like this:

```
Write the full plan [step1, step2, step3, ...] → run the steps → combine the results
```

Planning decides the steps once. Execution can use a lighter model or plain code, and independent steps can run in parallel. **Re-plan** only when a step fails or the result is far from what the plan assumed. The gain is that **planning and execution are split**. You can show the plan to a person before a risky action, and execution is easier to parallelize and to budget. The cost is that **the planner starts with limited information**. If a later result makes the original plan wrong, you need re-planning. Without it, the system keeps executing a plan that no longer fits.

**How to choose.** If later steps depend on earlier results, and the task is exploratory ("research a question whose answer is not known"), ReAct fits better. If the steps are predictable before you start, and cost or risk needs to stay bounded ("convert these 10 files"), Plan-and-Execute fits better. In practice the two are often mixed: Plan-and-Execute for the top-level split, ReAct inside each subtask where the path is uncertain.

## Diagram

Walk the whiteboard first. Left: ReAct — think, act, look, think again. Right: Plan-and-Execute — write the plan, then run it, and start over if the result does not match.

![ReAct vs Plan-and-Execute](../../assets/diagrams/agt-001-react-vs-plan.png)

Source: [agt-001-react-vs-plan.excalidraw](../../assets/diagrams/agt-001-react-vs-plan.excalidraw). The figure text is in Chinese, matching the original question. The structure is the same.

```mermaid
flowchart TB
    subgraph ReAct["ReAct: think and act"]
        direction LR
        T1[Thought] --> A1[Action] --> O1[Observation] --> T2[Thought] --> A2[Action] --> O2[Observation] --> R1[Final Answer]
    end

    subgraph PlanExec["Plan-and-Execute: plan, then run"]
        direction TB
        P[Planner writes the plan] --> S1[Step 1]
        P --> S2[Step 2]
        P --> S3[Step 3]
        S1 --> Check{Result matches the plan?}
        S2 --> Check
        S3 --> Check
        Check -->|no| RP[Re-plan]
        RP --> P
        Check -->|yes| R2[Combine results]
    end
```

## Follow-ups

**L1 (concept):** Reasoning models already think at length. Does ReAct still need an explicit Thought?
→ The form changed. The loop did not. Current models often keep the reasoning internal, so the Thought you see may be only a summary. The skeleton is still act, observe, decide again. Saying that in an interview is more useful than reciting the three words Thought / Action / Observation.

**L2 (engineering):** When does Plan-and-Execute re-plan? How do you know the plan is already wrong?
→ Two kinds of signal. Hard signals: the tool errors, returns empty, or fails parameter checks. Soft signals need an extra check call: did this step meet the sub-goal? My own habit is to re-plan automatically on hard signals, and only log soft signals until there are enough samples to justify the extra check. That check also costs time and money.

**L3 (verification):** You said the project used Plan-and-Execute. How many steps on average? What was the re-plan rate? How many calls did it save versus plain ReAct?
→ If you cannot give step count and trigger rate, you probably did not run it. Prepare three numbers: average steps, re-plan rate, average model calls per task. Then one sentence on why this task was worth planning first.

## Common pitfalls

- Describing the Plan-and-Solve prompting paper as if it were the Plan-and-Execute architecture itself.
- Saying Plan-and-Execute never replans. When the plan goes off track, there has to be a re-plan, or the system keeps executing a plan that is already wrong.
- Not being able to give the average step count and the re-plan rate, which suggests you never actually ran it.

## Evidence and sources

- [ReAct paper (Yao et al., 2022)](https://arxiv.org/abs/2210.03629) — official: the original ReAct loop
- [LangChain — Plan-and-Execute Agents (2023-05)](https://www.langchain.com/blog/plan-and-execute-agents) — the engineering pattern: plan first, then execute step by step; the post says it was inspired by Plan-and-Solve and BabyAGI
- [Plan-and-Solve paper (Wang et al., ACL 2023)](https://arxiv.org/abs/2305.04091) — a zero-shot chain-of-thought prompting method, not a tool-using Agent architecture. Do not treat it as the same thing as Plan-and-Execute
- Evidence note: the ReAct definition is from the paper. Plan-and-Execute is described from engineering practice and LangChain's public design. Mixing top-level planning with ReAct inside subtasks is my own engineering judgment.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Draw both loops, and say what failure looks like for each
- [ ] Answer the L3 follow-up with numbers from your own project
