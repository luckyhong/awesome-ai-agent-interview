<!-- question-metadata
---
id: AGT-003
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/agt-003/lab.py
asked_in_interviews: 0
source: questions/03-agent-fundamentals/03-reflexion-self-critique.md
---
-->


# Q3. How does Reflexion work, and when does it help?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/03-reflexion-self-critique.md](../../questions/03-agent-fundamentals/03-reflexion-self-critique.md)

## 30-second answer

> Reflexion turns feedback from an attempt into textual experience for the next attempt. An actor acts, an evaluator checks the outcome, and a reflection step extracts actionable lessons. The next attempt receives them as context, without updating model weights. Its value depends on feedback quality, relevance and retry budget.

## Principle

![AGT-003 — principle diagram](../../assets/diagrams/en/agt-003-reflexion.png)

Editable source: [agt-003-reflexion.excalidraw](../../assets/diagrams/en/agt-003-reflexion.excalidraw).

The paper keeps textual lessons from feedback in an episodic memory buffer. This differs from resending the same request.

Example: a function checks whether progress meets 80%. The first attempt uses `progress > 80`; a test shows that 80 should pass but does not. A useful reflection is “include the boundary: use >=,” not “be more careful.”

| Stage | Input and output |
|---|---|
| Act | Task, constraints, relevant experience → candidate |
| Evaluate | Tests, business state or independent grading → checkable feedback |
| Reflect | Suggest a cause and change; record scope |
| Retry | Apply relevant experience, then verify again within budget |

A model judge can share the actor's blind spots. Prefer checkable feedback; calibrate subjective judging with independent examples. Keep only relevant experience, not permanent rules inferred from one failure.

Transient network errors may need backoff rather than reflection. A failing boundary test can guide a revision. Denied permissions or uncertain side effects require reconciliation, not repeated execution.

## Runnable Lab

[Mechanism exercise: labs/agt-003](../../labs/agt-003/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/agt-003/lab.py
(cd labs/agt-003 && python3 test_lab.py)
```

Predict both outcomes under two attempts: repeating the same candidate versus applying feedback. The repair is scripted, not model-generated; an independent test rejects a misleading-feedback case.

## Follow-ups

**L1 (concept):** How does this differ from fine-tuning?
→ Experience enters later context; weights do not change.

**L2 (engineering):** What if the evaluator is wrong?
→ Preserve raw evidence, limit attempts and cross-check with independent tests. Stop when the signal is unreliable.

**L3 (verification):** How much better is it than retrying?
→ Hold tasks and attempt budget constant. Report successes/total, additional calls, grading errors and failure types. Scripted feedback does not prove an LLM can self-correct.

## Common pitfalls

- Treating self-grading as ground truth.
- Reflecting on all errors, including denied access.
- Accumulating reflection text indefinitely.

## Evidence and sources

- [Reflexion (Shinn et al., 2023)](https://arxiv.org/abs/2303.11366) — Original textual-feedback approach; stopping policies here are engineering recommendations.

## Pass criteria

- [ ] Give a reflection case, a retry case and a must-stop case.
- [ ] Run the lab and explain why misleading feedback is not improvement evidence.
- [ ] Design a fair comparison.
