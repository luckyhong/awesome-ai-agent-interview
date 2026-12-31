<!-- question-metadata
---
id: CTX-001
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
asked_in_interviews: 0
source: questions/10-context-engineering/01-context-vs-prompt-engineering.md
---
-->

# Q1. What is Context Engineering, and how is it different from Prompt Engineering?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/10-context-engineering/01-context-vs-prompt-engineering.md](../../questions/10-context-engineering/01-context-vs-prompt-engineering.md)

## 30-second answer

> Prompt Engineering focuses on "how to write a good one-off instruction or set of examples". It optimizes a static piece of text. Context Engineering covers a larger scope: **how to manage all the information fed to the model across the whole life of an Agent's multi-turn run**. The system prompt, conversation history, tool-call records, retrieval results, and memory snippets: when each should go into the context, when it should be compressed or removed, and in what format it should be organized. This is a dynamic engineering problem that keeps changing as the task moves forward, not a static text optimization that is done once it is written.

## Principle

**Why a new concept is needed.** In single-turn question answering, Prompt Engineering (how to word things, whether to give examples, whether to guide with CoT) basically covers what needs optimizing. But in an Agent, the context **keeps accumulating as the steps go on**. The Observation from every round of tool calls is added to the history. After dozens of steps, the context may have grown to tens of thousands of tokens, most of them outdated or no longer relevant intermediate results. At that point the question is no longer "how can this sentence be written better". It is "of all this information, what should stay in the context, what should be compressed, and what should be dropped entirely". This is a dynamic **information management** problem, and the concept of Context Engineering describes this kind of problem and the engineering methods for it.

**The specific problems Context Engineering covers:**

1. **Context composition.** The system prompt, few-shot examples, conversation history, tool definitions, retrieved external knowledge, and long-term memory snippets: how to organize and arrange information from these different sources, and how to set priorities among them.
2. **Context compression.** How to summarize or trim once there are many history steps, controlling token use and latency without losing the key information that later steps really need (see [context window management](../../questions/10-context-engineering/02-context-window-management.md)).
3. **On-demand retrieval vs. loading ahead of time.** Whether to put all the information that might be needed into the context ahead of time, or let the model retrieve what it needs through tool calls when it needs it (each approach has tradeoffs; see [just-in-time context](../../questions/10-context-engineering/03-just-in-time-context.md)).
4. **Defending against context pollution.** Outside retrieval results and tool outputs may contain malicious instructions (prompt injection). How to isolate and defend against them at the context level (see [context-level injection defense](../../questions/10-context-engineering/04-context-level-injection-defense.md)).

**The relationship in one sentence.** Prompt Engineering is a subset, or special case, of Context Engineering. In a single-turn, static setting, Context Engineering reduces to Prompt Engineering. In an Agent's multi-turn setting, where the context evolves dynamically, you need the more systematic, dynamic management of Context Engineering.

**Where things stand in 2026.** The concept has gone from a new term to common ground. I use Anthropic's definition directly: context engineering is curating and maintaining the optimal set of tokens at inference time. The hard constraint behind it is called context rot: the longer the context, the worse the model gets at recalling information accurately. It is not that the window is not big enough. Attention is spread thin. So the goal is not to fill the window, but "the smallest set of high-signal tokens". Being able to explain this clearly in an interview is more useful than memorizing ten techniques.

## Follow-ups

**L1 (concept):** Give an example where the prompt is well written, but the context engineering is not, and the Agent still fails.
→ The wording of the system prompt is fine, but the Agent has run 30 steps, the early constraints are buried under intermediate tool results, and later it starts breaking the original rules. The wording was not the problem. Nobody was managing the context.

**L2 (engineering):** Are there general approaches to context engineering?
→ There are four kinds of action: write (move state out to files or memory), select (retrieve on demand), compress (compress the history), and isolate (sub-agents keep their context separate). The specific thresholds and timing are measured per task. There is no one-size-fits-all recipe. If someone tells you there is, ask about their eval set first.

**L3 (verification):** How many steps does your Agent run on average? At how many tokens of context do problems start? How did you measure it?
→ Have these ready: the average number of steps, the distribution of context tokens, the turning point where quality starts to drop, and how you measured it. If you can only explain the concept and cannot give the token figures of your own system, this question stops at a passing grade.

## Common pitfalls

- Thinking a long task will not fail because the system prompt is well written. After dozens of steps, the early constraints get buried under intermediate results.
- Reducing context engineering to "write the prompt clearly".
- Being able to name the four kinds of action, but unable to give the step count and token turning point of your own system.

## Evidence and sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — official: the definition of the concept, context rot, and the attention budget all come from this post
- Evidence note: the definition and the mechanism are from the official source. The grouping into four kinds of action is my summary of official practice, labeled as inference.

## Pass criteria

- [ ] Explain, with the book closed, which part prompt engineering and context engineering each handle
- [ ] Give an example where the prompt was fine, but the context was unmanaged and the task failed
- [ ] Answer the L3 follow-up with the average number of steps and the token point where quality starts to drop
