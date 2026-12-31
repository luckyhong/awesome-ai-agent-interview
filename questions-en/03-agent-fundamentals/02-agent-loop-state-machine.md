---
id: AGT-002
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
source: questions/03-agent-fundamentals/02-agent-loop-state-machine.md
---

# Q2. How is an Agent's core execution loop designed?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/03-agent-fundamentals/02-agent-loop-state-machine.md](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md)

## 30-second answer

> An Agent is a loop: read the current state (user input + history + tool results) → let the model decide the next action (call a tool, or answer) → run that action → write the result back into state → check whether to stop (task done / step limit / human needed) → if not done, go back to the first step. In code this is a while loop with a stop condition, plus a state object that keeps growing, usually a message list.

## Principle

The figure has five steps. Follow those five. Do not memorize a separate list of "four components".

1. **Read the state.** Usually a message list: the system prompt, the fixed instruction placed before the conversation, plus the conversation and the tool records. It can also be a structured object; in LangGraph that is an explicit State. State is the Agent's only memory. The model does not remember the last turn. You feed the state back in every time.
2. **The model decides.** Give the model the current state. It either writes a natural-language answer, or asks for one or more tool calls.
3. **Your code runs it.** The model does not execute the tool. Your code queries the database, sends HTTP, or runs code, and gets an Observation.
4. **Write the result back.** Put the Observation into state, ready for the next turn.
5. **The brake.** Stop when the model gives a final answer, the step limit is hit, or the next action is risky and needs a person. If none of those happened, go back to step 1.

A common mistake is to treat the Agent Loop as a smarter if-else. The loop itself is ordinary. What changed is who decides the next step: it moved from branches written in code to the model at runtime. That is also the line between an Agent and a Workflow. See [Q4](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md).

A minimal loop you can run is in [hand-written ReAct loop](../../questions/16-coding-challenges/01-minimal-react-loop.md). The code is [labs/cod-001/lab.py](../../labs/cod-001/lab.py).

## Diagram

Follow the numbers: read state, the model decides, code runs, write the result back. If the brake did not fire, go back to step 1.

![Agent Loop, five steps](../../assets/diagrams/agt-002-agent-loop.png)

Source: [agt-002-agent-loop.excalidraw](../../assets/diagrams/agt-002-agent-loop.excalidraw). The figure text is in Chinese.

```mermaid
stateDiagram-v2
    [*] --> ReadState
    ReadState --> ModelDecides: state = history + latest observation
    ModelDecides --> CheckType
    CheckType --> RunTool: output is a tool call
    CheckType --> Stop: output is the final answer
    RunTool --> WriteBack: got an observation
    WriteBack --> CheckStop
    CheckStop --> ReadState: not done
    CheckStop --> Stop: step limit / human needed
    Stop --> [*]
```

## Follow-ups

**L1 (concept):** How is an Agent Loop different from an ordinary while loop that calls an API?
→ The loop is not the difference. The difference is who decides the next step. An ordinary loop has the branches written in code. An Agent Loop gives that decision to the model. The code only runs the action and holds the safety net. If you cannot say that line, the rest stays fuzzy.

**L2 (engineering):** State keeps growing and the context will overflow. What do you do?
→ Three moves, in this order: slim the tool result down to the fields the next decision needs; summarize older messages; if that is still not enough, park history in external storage and leave a pointer in context. Do not start with summarization. Summaries drop details. Slimming the tool result is often enough.

**L3 (verification):** What is your Agent's max step count? How many steps does it run on average in production? How often does it hit the cap? What does the user see when it does?
→ If you cannot give those four numbers, the loop was copied, not tuned. You should also be able to say what happens at the cap: return a partial result, or hand off to a person.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — official: the definition of an Agent as a model using tools in a loop
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — official: the run loop and exit conditions (final output / no tool call / error / max turns)
- Evidence note: the loop structure has official support. The order for slimming state is my own habit.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Recite the five steps from the figure, and say what the system does after each stop condition
- [ ] Answer the L3 follow-up with numbers from your own project
