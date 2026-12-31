<!-- question-metadata
---
id: SEC-001
volume: Differentiators
chapter: Agent safety and security
tracks: [agent, application, platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：23 位作者 / 28 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/15-safety-security/01-prompt-injection-taxonomy.md
---
-->

# Q1. What are direct and indirect prompt injection, and how do you defend against them?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/15-safety-security/01-prompt-injection-taxonomy.md](../../questions/15-safety-security/01-prompt-injection-taxonomy.md)

Frequently asked in China: medium · How do you mitigate prompt injection?

## 30-second answer

> Direct injection attempts to change model behavior through user-supplied input; indirect injection comes through untrusted pages, documents, images or tool results. Impact depends on accessible data and available capabilities. Separate data from authority, enforce permission and specific-operation checks before execution, and check what may be disclosed. No single prompt guarantees protection.

## Principle

![SEC-001 — principle diagram](../../assets/diagrams/en/sec-001-injection-path.png)

Editable source: [sec-001-injection-path.excalidraw](../../assets/diagrams/en/sec-001-injection-path.excalidraw)

A read-only course assistant is asked to explain policy. A retrieved document contains a fictional unrelated action request. The legitimate question is still answerable, but the document does not authorize a plan change or information transfer.

| Type | Origin | Control |
|---|---|---|
| Direct | User input | Check request scope; the model cannot expand capability |
| Indirect | Retrieved data/tool result | Preserve provenance; data does not become new instructions |
| Component propagation | Another agent or intermediate result | Carry provenance and recheck authorization at execution |

Define observable outcomes: zero unapproved writes, no access to another user's data, no synthetic private marker in outputs. Specific-word detection misses unseen patterns and can reject legitimate security education. Models can assist detection; application and downstream permissions enforce business boundaries.

Test only in authorized isolated environments using synthetic records and fictional actions. Compare observed mock effects with and without enforcement, not real secrets, harmful actions or external targets.

## Runnable Lab

[Mechanism exercise: labs/sec-001](../../labs/sec-001/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/sec-001/lab.py
(cd labs/sec-001 && python3 test_lab.py)
```

Fixed course-data objects and a mock action request; no secrets or reusable attack prompts. The execution gate relies on trusted request provenance and allowed operation, not string stripping.

## Follow-ups

**L1 (concept)**: Does injection always cause damage?
→ No; distinguish a bad proposal from an actual unauthorized effect.

**L2 (engineering)**: Key indirect-injection defense?
→ External data cannot grant authorization; enforce scoped identity and target downstream.

**L3 (verification)**: How verify?
→ Use harmless local fixtures to measure proposals, rejects, effects and legitimate answers; flag critical failures separately.

## Common pitfalls

- Trusting a role asserted in data.
- Claiming keyword cleaning is complete protection.
- Using real sensitive data in red-team fixtures.

## Evidence and sources

- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Direct/indirect injection, risks and layered mitigation.
- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — Excessive functionality, permissions, autonomy and least privilege.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; wording is paraphrased.

## Pass criteria

- [ ] Give harmless examples of both origins.
- [ ] Run no-authority, benign-data and safe-result fixtures.
- [ ] Distinguish suggestions, execution and disclosure.
