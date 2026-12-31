<!-- question-metadata
---
id: SEC-005
volume: Differentiators
chapter: Agent safety and security
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/15-safety-security/05-data-privacy.md
---
-->

# Q5. How do you protect personal data in LLM applications?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/15-safety-security/05-data-privacy.md](../../questions/15-safety-security/05-data-privacy.md)

## 30-second answer

> Map the data lifecycle: input, model request, retrieval/cache, tools, logs, training and deletion. Minimize by purpose, verify authenticated identity and tenant/resource access, restrict external recipients and disclosable fields, and define retention/deletion. External processing, training and cross-border transfers are distinct; verify actual configuration and applicable obligations.

## Principle

A course assistant needs current learner progress, not full identity numbers, phone numbers or every historical message. Authenticate the user, query only authorized scope, and send necessary progress/provenance fields to the model.

| Location | Check |
|---|---|
| Input/retrieval | Minimum fields; filter tenant/resource first |
| Tools/external services | Allowed recipients, purpose, data region and retention terms |
| Cache/memory | Scope, permission, version; no cross-user reads |
| Traces/evaluation | Redacted metadata by default; access, retention, export controls |
| Training/derivatives | Appropriate basis/permission, separate usage and deletion policy |

Redaction lowers risk but does not automatically establish anonymity. Removing an index item does not prove cached, backed-up or derived copies are gone. Verify logical access and cleanup status. Additional legal requirements depend on actual processing and jurisdiction.

Use separate fictional users and harmless canaries: identical queries retrieve only their respective records; apply equivalent isolation to caches and history; ensure a deleted version cannot reappear.

## Follow-ups

**L1 (concept)**: Does external API use imply training?
→ No; inspect actual configuration, contract, purpose and retention.

**L2 (engineering)**: Cross-user result leakage: where investigate?
→ Check session identity, retrieval filters, cache keys, memory scope and outputs.

**L3 (verification)**: How verify deletion?
→ Check active reads, caches, indexes and derivatives; don't equate logical exclusion with physical purge.

## Common pitfalls

- Assuming third-party API implies compliance.
- Using only query text as cache key.
- Retaining full traces indefinitely.

## Evidence and sources

- [OWASP — LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/) — Sensitive disclosure risks; prompt restrictions are not access control.
- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — Excessive functionality, permissions, autonomy and least privilege.

## Pass criteria

- [ ] Map a course record's data lifecycle.
- [ ] Design two fictional-user retrieval/cache isolation cases.
- [ ] Explain redaction, authorization and anonymity.
