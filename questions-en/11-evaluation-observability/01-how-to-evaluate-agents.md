<!-- question-metadata
---
id: EVL-001
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/evl-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/11-evaluation-observability/01-how-to-evaluate-agents.md
---
-->

# Q1. How do you evaluate an Agent system?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application / FDE / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/01-how-to-evaluate-agents.md](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)

Frequently asked in China: high · Common wording in China: How do you evaluate an Agent? How do you build an eval set? The model used for evaluation can be wrong too. What then?

## 30-second answer

> Define real task success first, then measure outcome, process and efficiency. Verify that the environment reached the intended state, trace tool choices, arguments, retrieval and permissions, and record latency, steps and cost. Compare versions on a fixed offline evaluation set and monitor production failures and human intervention. Critical safety failures need their own gate; a high average cannot excuse them.

## Principle

![Agent evaluation: outcome, process and efficiency](../../assets/diagrams/en/evl-001-three-layers.png)

Editable source: [evl-001-three-layers.excalidraw](../../assets/diagrams/en/evl-001-three-layers.excalidraw).

A ticket agent says, “Submitted.” Was a ticket actually created with the correct fields? Grading only its final sentence may give credit for a task that never happened. Check the database or simulated service for real state, then examine the path and resources used.

| Layer | Example metrics | Purpose |
|---|---|---|
| Outcome | Task completion, repeated success, correct abstention | Did the goal happen? |
| Process | Tool and argument correctness, evidence coverage, blocked violations | Where did it fail? |
| Efficiency | Tokens and cost per task, P95 latency, steps | Was the change worth it? |

P95 latency is a value at or below which 95% of observed latencies fall. Specify the measurement boundary: model call, tool call, or full task. Where multiple routes can validly complete a task, do not require one exact trace. Do validate permission and other hard constraints.

### Choose trustworthy graders

- Prefer deterministic checks where success is objectively verifiable: data shape, balances, actual environment state, calculations, call records.
- Use an LLM judge for open-ended quality, such as tone or completeness, where a rule is difficult. Calibrate it against independent human labels; report precision, recall, accuracy, label distribution and error costs.
- Review human disagreement and sample judge decisions over time. Literal citation overlap is not proof that a claim is supported.

Consider 100 examples, 70 of which should pass. An always-pass judge gets 70% accuracy yet accepts all 30 bad cases. Taking pass as positive, its precision is 70%, recall is 100%, and true-negative rate is 0. Accuracy is useful only in conjunction with the distribution and kinds of errors.

### Build an evaluation set

Include typical successes, real or explicitly synthetic failures, edge cases and adversarial examples. Each task needs inputs, accepted outcomes, prohibited behavior, scoring rules and provenance. Keep development cases separate from a held-out set; compare versions, tools and operating environments consistently. Repeat trials where necessary. Production monitoring helps find new failures but cannot replace controlled comparisons.

```mermaid
flowchart TB
    D[Tasks outcomes prohibited behavior] --> R[Run baseline and candidate in same environment]
    R --> O[Outcome checks]
    R --> T[Process and safety checks]
    R --> C[Efficiency and cost]
    O --> G{Meets gate; no critical failures?}
    T --> G
    C --> G
    G -->|Yes| P[Eligible for release review]
    G -->|No| F[Diagnose and add regression]
```

Continuous integration (CI) runs checks during changes. Set aggregate tolerances before testing, and give critical violations a veto. Passing an evaluation gate is not in itself permission to deploy; apply the relevant engineering and human reviews.

## Runnable Lab

[Probability and gate exercise labs/evl-001](../../labs/evl-001/lab.py) uses fixed examples, no model API.

```bash
python3 labs/evl-001/lab.py
cd labs/evl-001 && python3 test_lab.py
```

Assume independent trials with equal single-trial success probability p = 0.8:

- pass@5, at least one success: 1 − (1 − 0.8)⁵ ≈ 99.97%.
- pass^5, all five successful: 0.8⁵ ≈ 32.77%.

Safe retries where a correct result can be selected, and consistent first-class reliability, are different goals. Real agents have different task difficulties and potentially correlated failures. Do not plug a global average into these formulas and call it a production measurement. Collect defined tasks and repeated trials to estimate the corresponding metrics.

Predict this example: a candidate scores 1, 1, 1, 1, 0 on five cases. Its mean equals the baseline (0.8), but the failure is an unauthorized action. The Lab returns False because a critical failure has veto power. An empty score set also cannot pass; a confusion matrix with no samples raises an explicit error.

## Follow-ups

**L1 (concept):** Offline evals versus online monitoring?
→ Offline evals compare versions under controlled conditions. Online observations reveal actual failures, corrections and intervention; traffic or business changes can confound attribution. Replay new online failures in an offline regression set.

**L2 (engineering):** How can an LLM judge be trusted if it can hallucinate?
→ Move objective checks outside the judge. Use explicit rubrics, reference material and independent human labels for open-ended cases. Measure false passes and false rejections by task type, review the confusion matrix, sample decisions over time, and record human disagreement. A single score is not truth.

**L2 (engineering):** Average completion rose, but one high-risk case failed. Should we release?
→ Set separate gates for non-negotiable safety constraints. Reproduce the failure and identify the permission or execution-check gap. Ordinary performance can use a tolerance range, with sample size, randomness and uncertainty stated.

**L3 (verification):** The résumé says accuracy improved 15%. How do you verify it?
→ Which baseline? Is that 15 percentage points or a 15% relative improvement? Show task count, labels, trials, failed cases, cost and latency, preferably with reproducible before-and-after results. Without independent measurements, label the assumptions and scope of the simulation.

## Common pitfalls

- Grading final text but not the actual outcome.
- Confusing pass@k with pass^k or treating independent equal-probability assumptions as measurements.
- Letting aggregate accuracy or scores hide error distributions and critical safety failures.
- Tuning and evaluating on the same tasks, leaving no held-out comparison.

## Evidence and sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents): tasks, trials, graders, trajectories and actual outcomes; pass@k and pass^k.
- [OpenAI Evals](https://github.com/openai/evals): reference evaluation implementations.
- The probability, confusion matrix and CI gate examples are synthetic. Thresholds are illustrative, not universal deployment standards. The formulas apply under the stated assumptions.

## Pass criteria

- [ ] Explain the three evaluation layers and give an example of a claimed success that failed in the environment.
- [ ] Run the Lab; derive pass@5 and pass^5 and state the probability assumptions.
- [ ] Design at least six varied tests for a small agent, including abstention and unauthorized actions, with outcomes and prohibited behavior.
- [ ] Explain judge calibration, empty samples, and critical failures. Walk through one measured or explicitly synthetic optimization with its evidence.
