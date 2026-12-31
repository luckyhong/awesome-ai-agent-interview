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

# Q1. How do you evaluate an Agent system?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application / FDE / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/01-how-to-evaluate-agents.md](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)

Frequently asked in China: high · Common wording in China: How do you evaluate an Agent? How do you build an eval set? The model used for evaluation can be wrong too. What then?

## 30-second answer

> Do not only ask whether the final answer was right. Use three layers: **task completion** (did it reach the goal end to end), **process quality** (right tool, right arguments, where it started to drift), and **efficiency** (steps, latency, cost). Offline, run a golden set (a test set whose right and wrong answers are marked in advance) to compare versions, and put a CI gate on the result: if the score falls below a threshold set in advance, the change is not allowed to merge. Online, keep watching indirect signals from real traffic. Without a fixed test set, you cannot tell whether this change made things better or worse.

## Principle

Look at the three layers first: outcome, process, efficiency. If you only ask whether the last sentence was right, a failure does not tell you where it died.

![Three layers of evaluation](../../assets/diagrams/evl-001-three-layers.png)

Source: [evl-001-three-layers.excalidraw](../../assets/diagrams/evl-001-three-layers.excalidraw). The figure text is in Chinese.

Why is the final result not enough? An Agent is a multi-step process. A black-box metric can fail without telling you which step failed:

```mermaid
flowchart LR
    U[User goal] --> P[Plan] --> T[Tool call] --> O[Observe / retrieve] --> A[Answer]
    P -.-> E1[Process metric<br/>plan quality]
    T -.-> E2[Process metric<br/>tool choice / argument accuracy]
    O -.-> E3[Process metric<br/>retrieval quality]
    A -.-> E4[Outcome metric<br/>task completion]
    E1 & E2 & E3 & E4 --> G{CI gate<br/>block merge below baseline}
```

Each layer answers one question:

| Layer | Question | Typical metrics |
|---|---|---|
| Outcome | Did the user goal get done? | Task completion, pass^k (all k runs succeed) |
| Process | Where did it die? | Tool-choice accuracy, argument accuracy, retrieval recall, step-count distribution |
| Efficiency | Was the cost worth it? | Tokens / cost per task, P95 latency, average steps |

**Three ways to score** (pick the wrong one, and the eval itself is not trustworthy):

1. **Rule checks** — use these when there is a clear right and wrong (unit tests, JSON schema, amount reconciliation). Most reliable. Prefer them.
2. **LLM-as-Judge** — use this for open-ended quality (tone, completeness). Calibrate on a human-labeled set first. Report precision / recall, not accuracy. The Lab shows a Judge that always passes still scoring 0.70 accuracy.
3. **Human labels** — the gold standard, expensive and slow. Use them to calibrate the first two, and for spot checks.

In interviews in China, a common follow-up is: if you use another Agent to evaluate the result, that evaluating Agent can hallucinate too. What do you do? Does checking whether a conclusion rests on facts always have to go through another model?

If a check can be done with rules, do not hand it to a second model. Reconciling amounts, checking whether a field came from the retrieved source text, checking whether a tool really returned success, checking whether a cited clause number is in the document: code can check these. A model judge handles only open-ended quality that rules cannot pin down, and it is calibrated on human labels first. A judge saying "pass" does not mean the fact holds. A high-risk conclusion has to point back to the source text or a tool result. If it cannot, mark it unverified. The pitfalls of judges themselves are in [EVL-002](../../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md).

**How to build the test set.** Typical paths, plus past failures (so they do not come back), plus adversarial cases (vague instructions, privilege requests, injection). Keep adding. One production failure, one new case.

## Runnable Lab

`labs/evl-001/lab.py` has no third-party dependencies. Run it and look at three numbers that come up in interviews:

```
Agent with single-run success p=0.80:
  k=5   pass@5=0.9997   pass^5=0.3277
To make 10 consecutive successes 90% likely, single-run success needs to be at least 0.9895
```

- **pass@k** (at least one success in k tries) fits a retryable setting. **pass^k** (all k succeed) is production reliability. Distinguishing the two in an interview is a signal.
- The Lab also has a minimal Judge confusion matrix and a CI gate. `labs/evl-001/test_lab.py` is the self-check CI runs.

**Guess, then run.** An Agent that succeeds 80% of the time: what is the chance that 5 runs in a row all succeed? Guess, then run. The gap is the lesson.

## Follow-ups

**L1 (concept):** How do offline eval and online monitoring differ?
→ Offline is a version comparison on a fixed test set. It answers "did this change get better or worse". Online is indirect signals from real traffic (re-ask rate, human takeover rate, user correction rate). It answers "does it still work in the real world". You need both. Offline only, and you overfit the test set. Online only, and you cannot attribute the change.

**L2 (engineering):** The Agent doing the evaluation can hallucinate too. How do you avoid "one model that makes things up grading another model that makes things up"?
→ First take out the checks that can be written as rules: whether a citation falls inside the retrieved passages, whether a number matches what the tool returned, whether required fields are present. Only the remaining open-ended cases go to the judge, and the judge should see the reference answer or the source text, not only the candidate answer. Cases where the judge and human labels disagree go back to a person. Do not use the judge's score directly as the release gate.

**L2 (engineering):** How do you calibrate LLM-as-Judge? What systematic biases does it have?
→ Label 100–200 gold items by hand, compute the Judge's precision / recall, and ship only if it clears the bar. Biases include position bias (preferring the earlier answer), length bias (preferring the longer answer), and self-preference (preferring output from the same model family). Counters: score twice with the order swapped, normalize length, use a Judge from another family, and periodically re-check by hand.

**L3 (verification):** Your resume says "accuracy up 15%". What is the denominator? How large was the test set? What was the baseline? Who labeled it?
→ This is the three-part verification. If you can answer (sample size, labeling method, baseline version, confidence interval), you probably did the work. If you cannot, the concept points before this do not count. The Labs and the numbers on each question are ammunition for this layer.

## Common pitfalls

- Looking only at whether the final answer is right. When it fails, you do not know which step it died on.
- Reporting pass@k and pass^k as if they were the same number.
- Taking the judge's score as the conclusion before the judge has been checked against human labels.
- Handing fact checks to another model too. If something can be reconciled or checked against the source text, check it with code first.

## Evidence and sources

- [Anthropic Engineering — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — official: the three grader types, and the source of pass@k / pass^k
- [OpenAI Evals](https://github.com/openai/evals) — official reference implementation of an eval framework
- Evidence note: the method on this page is from official sources. Judgments such as "this is a distinguishing signal" are the author's inference, from 2025–2026 interview reports and job descriptions.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Run the Lab and explain why pass@5 and pass^5 differ so much
- [ ] Write a one-page eval plan for a system you built: test-set mix, scoring method, gate threshold
- [ ] Answer the L3 follow-up with numbers from your own project
