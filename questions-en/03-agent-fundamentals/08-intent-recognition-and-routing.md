<!-- question-metadata
---
id: AGT-008
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/agt-008/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：26 位作者 / 29 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/08-intent-recognition-and-routing.md
---
-->


# Q7. How do intent recognition and routing work, and what happens outside the supported intents?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/08-intent-recognition-and-routing.md](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md)

Frequently asked in China: medium · What if one request includes two intents or an unsupported intent?

## 30-second answer

> Intent recognition identifies what the user wants; routing chooses the appropriate handler. Use reliable rules for simple cases and a classifier for ambiguous language. Restrict outputs to supported labels plus uncertainty. Split or clarify multiple intents, and abstain on unsupported requests. Routing is not authorization.

## Principle

![AGT-008 — principle diagram](../../assets/diagrams/en/agt-008-intent-routing.png)

Editable source: [agt-008-intent-routing.excalidraw](../../assets/diagrams/en/agt-008-intent-routing.excalidraw).

A support system can route shipping checks, refund requests and other requests. Refund handling still validates the order and obtains required confirmation. Rules help with cost and debugging, not universal accuracy.

| Input | Intended label |
|---|---|
| I want a refund | refund |
| Where is the package? | shipping |
| Refund first, then check shipping | clarify / split |
| Do not refund; show me the course catalog | other / clarify |
| Who is your boss? | human / other |

Keyword matches are not intent ground truth: negation, contrast and quoted speech can trigger false matches. Keep negative examples.

Require supported labels, multiple labels or abstention from the classifier. Business code selects the handler. Self-reported model confidence is not calibrated probability; calibrate thresholds with labeled data. Track confusion between supported labels, inappropriate automation of unknown requests, clarification and multi-intent coverage.

See [AGT-004](04-agent-vs-workflow.md): predefined handling after classification is a workflow; open-ended next-action selection introduces an agent.

## Runnable Lab

[Mechanism exercise: labs/agt-008](../../labs/agt-008/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/agt-008/lab.py
(cd labs/agt-008 && python3 test_lab.py)
```

This fixture uses Chinese keywords, not an LLM. The multi-intent example routes to clarify; the original rule falsely labels the negation example refund. A small guarded version routes that case to clarify, but is not a general semantic classifier. Neither version performs refunds.

## Follow-ups

**L1 (concept):** Is a large model required?
→ No. Clear entry points may use rules; complex language can use a classifier.

**L2 (engineering):** How do you recover from a wrong route?
→ Confirm before side effects and permit label correction. Record input, prediction, correction and execution status.

**L3 (verification):** What does 95% accuracy tell you?
→ Ask about denominator, label distribution and unknown requests. Report high-risk misroutes separately.

## Common pitfalls

- Equating keyword hits with intent.
- Treating a route label as refund authorization.
- Reporting only overall accuracy.

## Evidence and sources

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Distinguishes predefined orchestration from model-directed execution and discusses feedback and stopping.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Label negation, multi-intent and unknown requests.
- [ ] Run the keyword counterexample and explain why it must not trigger a real action.
- [ ] Design an evaluation set with unknowns and multiple labels.
