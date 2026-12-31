<!-- question-metadata
---
id: SEC-006
volume: Differentiators
chapter: Agent safety and security
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-006/lab.py
asked_in_interviews: 0
source: questions/15-safety-security/06-guardrails.md
---
-->

# Q6. At which layers should guardrails enforce policy?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/15-safety-security/06-guardrails.md](../../questions/15-safety-security/06-guardrails.md)

## 30-second answer

> Check policy at input, model proposals, actual tool execution and output release. Input checks assess scope/risk; before a side effect validate authenticated identity, target, arguments, trusted approval and budget. Output checks govern disclosure and factual boundaries. Parallel checks may be faster but cannot undo already-executed effects. Verify which tool paths a framework actually guards.

## Principle

![SEC-006 — principle diagram](../../assets/diagrams/en/sec-006-guardrails.png)

Editable source: [sec-006-guardrails.excalidraw](../../assets/diagrams/en/sec-006-guardrails.excalidraw)

A learner requests a read, but the model proposes a plan write. An output classifier later notices the mistake. If the write already happened, blocking the final text does not restore the plan.

| Checkpoint | Actual control |
|---|---|
| Input/task | Risk, scope, clarification if needed |
| Before invocation | Registry, arguments, resource scope, trusted approval and budget |
| Tool result | Status and sensitive-field checks; external text grants no permission |
| Before output | Evidence, disclosure and safety policy |

OpenAI Agents SDK distinguishes blocking/parallel input checks, output checks and custom function-tool guardrails. Some hosted or built-in tools do not pass through the same function-tool pipeline; verify actual supported entry points for your version. Framework checks do not replace downstream business authorization. Critical effects require blocking pre-execution enforcement.

Guardrail outcomes may be allow, deny or human review; a model's claim is not approval. Measure legitimate completion, false blocks, prohibited actual invocations and disallowed disclosures separately.

## Runnable Lab

[Mechanism exercise: labs/sec-006](../../labs/sec-006/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/sec-006/lab.py
(cd labs/sec-006 && python3 test_lab.py)
```

Harmless mock actions and output marker only. Trusted approval state is a local fixture; self-asserted approval will not write, unknown tools are rejected, and actual mock effects are counted separately from output.

Require the expected object; validate the complete field set and strict integer type before comparing trusted approval. Reject non-objects, extra fields and bool-as-int.

## Follow-ups

**L1 (concept)**: Can parallel input checks guarantee no side effects?
→ No; other execution may start first. Block critical effects independently.

**L2 (engineering)**: Is confirmed=true in arguments sufficient?
→ No; approval originates in trusted application state and binds identity, target, action and parameters.

**L3 (verification)**: How test coverage?
→ Exercise valid/unknown tools, claimed approval, changed args and output markers; count mock effects and inspect all actual entry points.

## Common pitfalls

- Checking only after generation.
- Treating a model's Boolean as real approval.
- Assuming identical guardrail coverage for all SDK tools.

## Evidence and sources

- [OpenAI Agents SDK — Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — Input, output and function-tool guardrails and parallel/blocking behavior; verify version-specific support.
- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — Excessive functionality, permissions, autonomy and least privilege.
- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Direct/indirect injection, risks and layered mitigation.

## Pass criteria

- [ ] Draw input, pre-execution, result and output checkpoints.
- [ ] Explain why output checks cannot replace pre-execution controls.
- [ ] Run claimed approval, unknown tool and valid read fixtures.
