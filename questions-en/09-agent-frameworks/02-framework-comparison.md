<!-- question-metadata
---
id: FRM-002
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
source: questions/09-agent-frameworks/02-framework-comparison.md
---
-->

# Q2. How should you choose among LangGraph, AutoGen and CrewAI?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/02-framework-comparison.md)

## 30-second answer

> Choose by control flow, durability, team language and deployment constraints, not a ranking. Evaluate LangGraph for explicit stateful graphs, CrewAI for role/task abstractions, and Microsoft Agent Framework as a migration path for AutoGen projects. Prototype the same task.

## Principle

| Candidate | First thing to test |
|---|---|
| LangGraph | Explicit state, conditional edges, interrupt recovery and reducers |
| CrewAI | Flows for structured control and Crews for delegation; test state and termination |
| Microsoft Agent Framework | Typed workflows, .NET/Python fit, migration differences |
| Existing AutoGen | Version pin, maintenance, migration and actual security support |
| Custom loop | Minimal abstraction; own termination, tools, authorization and recovery |

Do not rewrite an existing project simply because a framework is old. Microsoft documents migration differences; check repository maintenance and security updates for new projects, and test actual pinned dependencies. Flow and Crew can coexist.

Use a fixed task with API failure, an approval wait and restart recovery. Implement a small prototype in each candidate and compare readability, debugging effort, model support, failure states, deployment and license. A custom loop may still win.

## Follow-ups

**L1 (concept)**：What should selection start with?
→ Non-negotiable business requirements: recovery, authorization, residency and maintenance, then development cost.

**L2 (engineering)**：How do we migrate without rewriting?
→ Preserve business tool contracts and evaluation sets; adapt orchestration; shadow read-only paths first and version state with rollback.

**L3 (verification)**：How can marketing bias be reduced?
→ Use identical cases, models, tools and acceptance rules; record dependencies, licensing, pinned versions and gaps.

## Common pitfalls

- Equating stars with production readiness.
- Inferring performance from a brand.
- Ignoring existing migration cost.

## Evidence and sources

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — Graph runtime and explicit control flow.
- [CrewAI — Introduction](https://docs.crewai.com/en/introduction) — Flow and crew responsibilities.
- [Microsoft — AutoGen migration](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/) — Control flow and interface migration differences.
- [AutoGen repository](https://github.com/microsoft/autogen) — Upstream repository maintenance status.

## Pass criteria

- [ ] Define hard rejection conditions for three candidates.
- [ ] Propose recovery, approval and cancellation PoCs.
- [ ] Explain the choice using evidence rather than brand.
