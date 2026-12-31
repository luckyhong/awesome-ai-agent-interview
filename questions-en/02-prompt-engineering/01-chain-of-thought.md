<!-- question-metadata
---
id: PRM-001
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/02-prompt-engineering/01-chain-of-thought.md
---
-->

# Q1. What is chain-of-thought prompting and when is explicit reasoning useful?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/01-chain-of-thought.md)

## 30-second answer

> Chain-of-thought prompting is a research technique that uses intermediate text to assist multistep reasoning. It improves some tasks/models but adds generation and may produce plausible false explanations. Modern reasoning models may reason internally; applications need concise verifiable calculations, evidence and results, not private internal chains.

## Principle

For course A completed 4/6 and B 5/5, an unweighted mean of percentages is wrong for combined completion. Ask for the checkable formula (4+5)/(6+5)=9/11≈81.8%, rather than lengthy hidden reasoning. Application code can calculate/verify while the model extracts conditions and explains.

| Scenario | Approach |
|---|---|
| Simple transformation/retrieval | concise task, reliable source and schema |
| Multistep computation/logic | subtask decomposition, calculator, verifiable intermediate artifacts |
| Reasoning model | follow model guidance; clear goal, limits and acceptance, not hidden chain extraction |
| Risky action | independent authority and real state checks, never authorize based on explanation length |

The original study's results concern specific models and datasets. Measure answer correctness, verifiable evidence, cost and critical failures, not fluent explanations.

## Follow-ups

**L1 (concept)**：Is longer reasoning always better?
→ No. Errors propagate; verify computations and evidence.

**L2 (engineering)**：Must an application obtain all private reasoning?
→ No. Request concise calculations, citations, assumptions and independently checkable outputs.

**L3 (verification)**：How measure prompting benefit?
→ Same model and tasks, compare concise, explicit decomposition or supported reasoning settings; repeat and report accuracy, latency, tokens and failures.

## Common pitfalls

- Requesting lengthy reasoning for every model.
- Treating eloquence as proof.
- Adding pointless steps to simple tasks.

## Evidence and sources

- [Wei et al. — Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) — Original work and model/task scope.
- [OpenAI — Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) — Reasoning-model prompting; avoid relying on explicit chain-of-thought.

## Pass criteria

- [ ] Calculate 9/11 and explain the unweighted-average error.
- [ ] Describe where deterministic tools should calculate instead of guessing.
- [ ] Design a controlled comparison on the same model.
