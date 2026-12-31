<!-- question-metadata
---
id: VER-003
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/ver-003/lab.py
asked_in_interviews: 0
source: questions/19-verification/03-metrics-verification.md
---
-->

# Q3. How to verify a metric: denominator, baseline and labels

`Interview verification` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/19-verification/03-metrics-verification.md)

## 30-second answer

> A metric is first a reproducible definition, not a flattering number. State units, denominator, sampling, grading, baseline and failures; aggregate stochastic repetitions by task. Averages cannot hide high-risk errors.

## Principle

Synthetic example: baseline succeeds on 16/20, new version on 18/20; 80%→90%, +10 percentage points. If the new version excludes two failures and reports 18/18, the comparison is invalid. Use the same cases and success definition; retain paired changes, including regressions.

Twenty cases cannot establish production stability. Binomial intervals need suitable sampling/independence assumptions; correlated tasks and repeated attempts are not independent users. Track model-judge/human disagreements separately; never average away safety failures.

![How to verify a metric: denominator, baseline and labels](../../assets/diagrams/en/ver-003-metrics.png)

[Editable source](../../assets/diagrams/en/ver-003-metrics.excalidraw)

## Runnable Lab

Actual matched-task counts: 16 to 18 successes of 20 with one critical regression; dropping a case is rejected.

[Reference implementation](../../labs/ver-003/lab.py)

```bash
python3 labs/ver-003/lab.py
(cd labs/ver-003 && python3 test_lab.py)
```

## Follow-ups

**L1 (concept)**：Percentage points vs relative improvement?
→ 80→90 is +10pp or +12.5% relative.

**L2 (engineering)**：Compare stochastic agents?
→ Repeated matched cases, pinned versions, distinguish pass@k/pass^k and task groups.

**L3 (verification)**：Safety failure?
→ Report separately and use a release gate.

## Common pitfalls

- Changing denominators silently
- cherry-picking best run
- tuning on a claimed holdout.

## Evidence and sources

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [NIST confidence intervals](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Recompute two metrics from per-case CSV or JSONL, including one regression and one critical failure, and state uncertainty. See the [prompt evaluation lab](../../labs/prm-006/lab.py).
