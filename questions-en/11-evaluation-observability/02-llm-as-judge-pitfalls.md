<!-- question-metadata
---
id: EVL-002
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-002/lab.py
asked_in_interviews: 0
source: questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md
---
-->

# Q2. What can go wrong with LLM-as-Judge evaluation?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md](../../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md)

## 30-second answer

> An LLM judge is a measurement instrument, not ground truth. It may favor a position, verbosity or certain styles, and may fail on tasks beyond its competence. Use an explicit rubric, verifiable outcomes and blinded order swaps; calibrate against independent human labels and escalate disagreements. Prefer deterministic checks for permissions and real state.

## Principle

Answer A briefly says that required lessons and an exam are both needed. Answer B is long but omits the exam. A rubric should separately check evidence, required facts and unsupported claims, not reward length alone.

| Failure | Check |
|---|---|
| Position | Blind AB/BA swaps and record agreement |
| Verbosity/style | Compare paraphrases and short-correct vs long-wrong |
| Self/family preference | Hide model identity; cross-check with humans and other judges |
| Limited competence | Deterministic criteria where possible; human review of hard disagreements |

Agreement after a swap is consistency on that case, not correctness. A stable judge can be wrong. Define ties or escalate rather than forcing the first option. Compare with held-out human labels: accuracy, confusion and disagreement. Correlation, correctness and calibration differ.

Freeze judge version, rubric, order and settings. Recalibrate with fresh failures; a set optimized against the same judge is not independent evaluation.

## Runnable Lab

[Mechanism exercise: labs/evl-002](../../labs/evl-002/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/evl-002/lab.py
(cd labs/evl-002 && python3 test_lab.py)
```

Scripted judges, not LLMs. First-position bias flips under swap; score-based judging agrees; always choosing the wrong item is also consistent. Ties abstain.

## Follow-ups

**L1 (concept)**: Does swap consistency prove quality?
→ No; independent reference labels are still needed.

**L2 (engineering)**: What if judges disagree?
→ Check deterministic facts; escalate uncertain cases, not blindly majority vote.

**L3 (verification)**: How qualify a judge for release gates?
→ Use independent gold labels and report agreement, missed critical failures and uncertainty.

## Common pitfalls

- Measuring judge consistency without correctness.
- Calibrating on already optimized tasks.
- Offsetting unauthorized effects with subjective scores.

## Evidence and sources

- [Judging LLM-as-a-Judge (Zheng et al., 2023)](https://arxiv.org/abs/2306.05685) — Study of judge biases; its model-specific results are not universal.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Tasks, trials, graders, outcomes and human calibration.

## Pass criteria

- [ ] Explain consistency versus correctness.
- [ ] Run a stable-wrong judge fixture.
- [ ] Design human calibration and a critical-failure gate.
