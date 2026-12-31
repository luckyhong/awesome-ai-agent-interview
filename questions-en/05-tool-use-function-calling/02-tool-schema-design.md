<!-- question-metadata
---
id: TOL-002
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/05-tool-use-function-calling/02-tool-schema-design.md
---
-->


# Q2. How do you design tool schemas to reduce selection and argument errors?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/05-tool-use-function-calling/02-tool-schema-design.md](../../questions/05-tool-use-function-calling/02-tool-schema-design.md)

## 30-second answer

> Treat a tool as an API for the model: name and description specify the operation and boundaries, arguments have clear types, required fields and enums, and results contain what the next decision needs. Separate read and write permissions. Schema validity is only the first gate; business rules, object existence, access and approval remain application checks.

## Principle

![TOL-002 — principle diagram](../../assets/diagrams/en/tol-002-schema.png)

Editable source: [tol-002-schema.excalidraw](../../assets/diagrams/en/tol-002-schema.excalidraw).

For a course service, separate read-only `get_course_progress` from `save_study_plan`. A universal `manage_course(action, ...)` interface mixes different risk and permission boundaries.

Example input schema for the read tool (the full tool definition also supplies a name and description):

```json
{
  "type": "object",
  "properties": {
    "course_id": {"type": "string", "description": "Current catalog course ID"},
    "detail": {"type": "string", "enum": ["summary", "lessons"]}
  },
  "required": ["course_id", "detail"],
  "additionalProperties": false
}
```

| Layer | Check |
|---|---|
| Schema | `detail="all"` and a missing course ID are invalid |
| Business rules | `course_id="C999"` is structurally valid but may not exist |
| Access | C101 exists, but the caller may lack access |
| Output | Return progress, relevant fields or a clear error, not the full user record |

Derive identity from an authenticated session, not an arbitrary model-supplied user ID. Treat edits as a separate operation, recording intent and version and showing parameters before required approval. Strict mode constrains the provider-supported schema subset; optional fields and restrictions vary. Validate in the application.

To improve descriptions, label real redacted wrong calls, compare wrong/missed selections, invalid arguments and actual completion before and after the change. Better schema conformance alone does not prove better business outcomes.

## Follow-ups

**L1 (concept):** Can a valid schema be executed immediately?
→ No. Validate business rules and session access; writes follow approval policy.

**L2 (engineering):** Two tools are often confused. What changes first?
→ Inspect real requests and responsibilities. Merge only if semantics and permissions align; otherwise keep them separate and describe the boundary.

**L3 (verification):** How do you evaluate description changes?
→ Hold the model, candidates and labeled requests constant; compare selection, valid arguments and completion, distinguishing access denials from wrong choices.

## Common pitfalls

- Treating schema as access control.
- Letting a model choose user/tenant identity.
- Returning private fields from raw API responses.

## Evidence and sources

- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling) — Tool definitions, schemas, strict mode and application execution.
- [Anthropic — Advanced tool use](https://www.anthropic.com/research/advanced-tool-use) — Case studies of deferred tool loading and usage examples.

## Pass criteria

- [ ] Design read and write tools and draw their permission boundaries.
- [ ] Explain why C999 is valid syntax but not a successful read.
- [ ] Design an evaluation with negative cases.
