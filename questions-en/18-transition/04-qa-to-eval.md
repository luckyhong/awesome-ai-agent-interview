<!-- question-metadata
---
id: TRN-004
volume: Career transition
chapter: Career transition
tracks: [agent, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/04-qa-to-eval.md
---
-->

# Q4. Moving from QA to agent evaluation

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/04-qa-to-eval.md)

## 30-second answer

> QA transfers scenario design, reproduction and regression skills. Evaluation adds statistics, grading generated output and implementation. Express task success and safety as executable checks; use human and calibrated model judgments for subjective quality rather than relying on means.

## Principle

Start with 20 synthetic support tasks covering normal, missing evidence, unauthorized access and tool failure. Check grounding for normal tasks and refusal without side effects for forbidden ones. Freeze labels and versions; aggregate repeated runs by task rather than counting them as independent users.

pass@k concerns at least one success in k runs; pass^k concerns all k succeeding (state the estimator and independence assumptions). Calibrate subjective graders using human double annotation; report disagreements and critical errors. If new to coding, start with Python dictionaries, assertions and JSONL.

## Follow-ups

**L1 (concept)**：Why not rely on a model judge?
→ It can have position/length bias and miss actual state.

**L2 (engineering)**：How regress?
→ Pin versions, use the same cases and retain per-case differences.

**L3 (verification)**：Verify the grader?
→ Insert a polished but unauthorized answer; critical checks must fail.

## Common pitfalls

- Treating one judge as ground truth
- happy-path-only tests
- averaging away critical failures.

## Evidence and sources

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [LLM-as-a-Judge paper](https://arxiv.org/abs/2306.05685)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Start with [agent evaluation](../11-evaluation-observability/01-how-to-evaluate-agents.md), implement a repeatable grader, and report denominators, slices and two grading mistakes.
