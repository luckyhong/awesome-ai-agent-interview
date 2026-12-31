<!-- question-metadata
---
id: COD-002
volume: Foundations
chapter: Coding challenges
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-002/lab.py
asked_in_interviews: 0
source: questions/16-coding-challenges/02-tool-call-validator.md
---
-->

# Q2. Implement a tool-call argument validator

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/16-coding-challenges/02-tool-call-validator.md)

## 30-second answer

> Validate object shape, required fields, types, enums and unknown keys, then apply business rules and authorization. A hand-written validator covers an explicit subset; unsupported schema rules must fail closed.

## Principle

The exercise accepts flat objects with string, boolean, integer, number, null and enum; it does not implement nested objects, arrays, references or unions. Reject days=true even though Python bool subclasses int; 1.0 can satisfy JSON Schema integer. Enum equality distinguishes true from 1, and non-finite floats are invalid.

Schema validity is not business validity. days=-1 may be an integer but outside a forecast range. Production should use a standards-compatible validator, enforce business constraints and authorize the current principal before execution.

## Runnable Lab

Implement first without looking at the reference; then compare against the local code and tests.

[Reference implementation](../../labs/cod-002/lab.py)

```bash
python3 labs/cod-002/lab.py
(cd labs/cod-002 && python3 test_lab.py)
```

Actual Python validation assertions for a flat schema subset; not a full standards validator.

## Follow-ups

**L1 (concept)**：Why accept 1.0?
→ JSON Schema defines integer by mathematical value.

**L2 (engineering)**：Validate strict generation too?
→ Yes: business checks, permission, refusal and truncation still matter.

**L3 (verification)**：What if minimum is added but unsupported?
→ Reject the schema; add support and a negative-value test.

## Common pitfalls

- Accepting bool through isinstance(True,int)
- Python membership equality for enums
- silently accepting unsupported keywords.

## Evidence and sources

- [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)
- [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Pydantic models](https://pydantic.dev/docs/validation/2.10/concepts/models/)
- [JSON Schema numeric types](https://json-schema.org/understanding-json-schema/reference/numeric)
- [JSON Schema Boolean](https://json-schema.org/understanding-json-schema/reference/boolean)

## Pass criteria

Implement from scratch and test missing fields, bool-as-int, extras, multiple errors, unsupported schemas and non-finite numbers. Explain which business constraints must not depend on prompting.
