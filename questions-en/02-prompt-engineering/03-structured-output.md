<!-- question-metadata
---
id: PRM-003
volume: Foundations
chapter: Prompt engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/prm-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：18 位作者 / 18 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/02-prompt-engineering/03-structured-output.md
---
-->

# Q3. How can you enforce structured model output?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/02-prompt-engineering/03-structured-output.md)

China interview survey: low · See sample scope in source notes.

## 30-second answer

> Prompts request JSON but do not guarantee it. JSON mode when available constrains syntax; Structured Outputs constrain supported schemas for complete, non-refusal output. Applications still handle refusal, truncation, errors, business meaning and permission. Valid JSON is not authority.

## Principle

A course preview requires course_id and days. Schema can specify types, required fields, enums and ranges within the interface's supported subset. A valid course_id may belong to another user or days exceed its actual duration. Check trusted service state and authorization, not model-provided confirmation.

| Layer | Failure example |
|---|---|
| API outcome | Refusal, incomplete or API error → no execution |
| JSON parse | Nonobject, invalid syntax, duplicate keys |
| Schema | Missing, incorrect type, unknown field |
| Business | Missing course, wrong owner, duration exceeded |
| Execute | Trusted approval, idempotency, verified receipt |

Wait for completed streamed invocation/content, never execute fragments. Bound repair attempts for correctable format errors; do not retry denials/refusals to bypass them. Production uses a real schema library; the lab has small explicit checks.

![How can you enforce structured model output?](../../assets/diagrams/en/prm-003-validation.png)

[Editable source](../../assets/diagrams/en/prm-003-validation.excalidraw)

## Runnable Lab

[Local exercise](../../labs/prm-003/lab.py)

```bash
python3 labs/prm-003/lab.py
(cd labs/prm-003 && python3 test_lab.py)
```

Fixed responses and explicit checks, not constrained decoding; returns only a preview, no write.

## Follow-ups

**L1 (concept)**：JSON mode versus Structured Outputs?
→ Syntax versus supported schema constraints; verify actual version semantics.

**L2 (engineering)**：Schema says days≥1. Why business checks?
→ Dynamic authorization, actual duration and external state require trusted checks beyond static shape.

**L3 (verification)**：How test?
→ Refusal, truncation, array, missing field, Boolean-as-int, unknown course, other owner and valid preview. Verify denied paths.

## Common pitfalls

- Calling tools on parseable JSON alone.
- Ignoring refusal or incomplete.
- Unlimited retry of format failures and authorization denials together.

## Evidence and sources

- [OpenAI — Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — Completed non-refusal outputs and exceptions.
- [China interview survey](../../interviews/china-hot/SOURCES.md); not reports submitted here.

## Pass criteria

- [ ] Draw outcome, parser, schema and business gates.
- [ ] Run invalid fixtures and valid preview.
- [ ] Explain streamed fragments.
