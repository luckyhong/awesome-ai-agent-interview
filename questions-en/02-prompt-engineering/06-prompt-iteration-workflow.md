<!-- question-metadata
---
id: PRM-006
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/prm-006/lab.py
asked_in_interviews: 0
source: questions/02-prompt-engineering/06-prompt-iteration-workflow.md
---
-->

# Q6. How to improve prompts systematically?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/06-prompt-iteration-workflow.md)

## 30-second answer

> Treat prompts as versioned engineering artifacts. Define business success and critical failures, split development and held-out data by groups, freeze baseline, classify errors, test a clear hypothesis, evaluate regressions/cost/safety, release only at the gate. Repeatedly tuning on a test set turns it into development data.

## Principle

A course classifier gets 85/100. Candidate gets 90 but performs one unauthorized action. Overall accuracy rises five percentage points, yet the critical gate rejects release. Diagnose missing knowledge, evidence, routing, schema, authorization and model limits instead of attributing everything to prompts.

| Dataset | Role |
|---|---|
| Training/examples | Create prompts, train or adjust |
| Development | Compare candidate versions and diagnose |
| Held-out | Independent acceptance after freezing |
| Production monitoring | Observe drift; redact failures for next development cycle |

Record model, prompt hash, schema/tools version, sampling, dataset revision and cost. Fixed seeds and environment reduce variables but do not guarantee full determinism. Small samples fluctuate; report denominators, error types and repeated runs. Critical failures have their own gate.

![How to improve prompts systematically?](../../assets/diagrams/en/prm-006-evaluation.png)

[Editable source](../../assets/diagrams/en/prm-006-evaluation.excalidraw)

## Runnable Lab

[Local exercise](../../labs/prm-006/lab.py)

```bash
python3 labs/prm-006/lab.py
(cd labs/prm-006 && python3 test_lab.py)
```

Fictional fixed candidate outputs, grouped dev/holdout and independently labeled gate; no real model evaluation.

## Follow-ups

**L1 (concept)**：Must we change one character at a time?
→ No. Test one interpretable hypothesis, possibly across coherent lines; control variables and version changes.

**L2 (engineering)**：Accuracy improves but a new critical failure appears?
→ Block release, diagnose and regress it. Aggregate scores do not offset unsafe effects.

**L3 (verification)**：When update tests?
→ Create next development/holdout sets from new failures without duplicates or leakage; freeze promised acceptance sets.

## Common pitfalls

- Hand-testing two attractive examples.
- Repeatedly selecting on held-out tests.
- Calling every failure a prompt problem.

## Evidence and sources

- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — Prompting practice; verify on target model.
- [OpenAI — Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) — Reasoning-model prompting; avoid relying on explicit chain-of-thought.

## Pass criteria

- [ ] Write baseline/candidate/gate table.
- [ ] Explain five-point gain that still fails release.
- [ ] Run fixture eval and distinguish it from real-model evaluation.
