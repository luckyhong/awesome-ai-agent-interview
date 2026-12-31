<!-- question-metadata
---
id: TRN-003
volume: Career transition
chapter: Career transition
tracks: [agent, platform]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/03-backend-to-agent.md
---
-->

# Q3. Moving from backend to agent and platform engineering

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` agent / platform · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/03-backend-to-agent.md)

## 30-second answer

> Transactions, queues, idempotency and observability transfer directly. New challenges are nondeterministic model decisions, unreliable retrieved content and empirical quality measurement. Build agents over a controlled execution layer rather than treating generated output as trusted commands.

## Principle

Build an order lookup and simulated support-ticket system. Start with a deterministic workflow; add model decisions for ambiguous requests. Scope lookups to the current identity, gate ticket writes with approval and an idempotency key, and track model, retrieval and tool latency, budgets and retries separately.

Compare two versions on the same scenarios and authorization: successes, refusals, cost and failures. Java, Go or Python can work. Framework selection is not proof of engineering; add complexity only for unmet branching or recovery needs.

## Follow-ups

**L1 (concept)**：What backend skill helps most?
→ Recoverable writes and isolation.

**L2 (engineering)**：How release a variable model?
→ Slice evaluation, fallback and caps, then limited validation.

**L3 (verification)**：Prove safe retry?
→ Simulate disconnect after commit; replay creates one receipt.

## Common pitfalls

- Treating generated decisions as deterministic rules
- testing only HTTP 200
- hiding side effects behind frameworks.

## Evidence and sources

- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Spring AI reference](https://docs.spring.io/spring-ai/reference/)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Run the [durable-task Lab](../../labs/bke-012/lab.py), reimplement a recovery test in your language, and compare deterministic and model-driven routing.
