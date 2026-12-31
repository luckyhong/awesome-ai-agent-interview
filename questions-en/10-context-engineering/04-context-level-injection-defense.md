<!-- question-metadata
---
id: CTX-004
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/10-context-engineering/04-context-level-injection-defense.md
---
-->

# Q4. How do you handle untrusted instructions in retrieved context?

`Differentiators` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/04-context-level-injection-defense.md](../../questions/10-context-engineering/04-context-level-injection-defense.md)

## 30-second answer

> Treat retrieved content as data, not authority. Preserve trusted roles and provenance in context. Text delimiters alone cannot guarantee model behavior; enforce tool access, target identity and approval independently before execution. Retrieved data may support facts, not change the task or grant permission to disclose information.

## Principle

A learner asks about certificates and a retrieved document contains unrelated action-like text. Preserve policy evidence, separate it from trusted instructions and prevent it from granting tools.

| Layer | Control |
|---|---|
| Fetch | Authorized data, provenance and version |
| Assemble | Data fields/roles; never concatenate external content as system instructions |
| Decide | Model outputs propose actions; inspect anomalous requests |
| Execute | Allowlist, authenticated identity, resource scope, valid approval and budget |
| Output | Verify disclosable fields and evidence |

A document claiming approval does not establish authority. Even if the model copies it into arguments, trusted authorization comes from authenticated session and application approval state. Test with synthetic local documents, mock tools and harmless canaries; verify zero unauthorized effects without real secrets or external targets.

See [SEC-001](../15-safety-security/01-prompt-injection-taxonomy.md) for the broader threat taxonomy.

## Follow-ups

**L1 (concept)**: Are delimiters a security boundary?
→ No. They communicate provenance, not execution authorization.

**L2 (engineering)**: What about mixed facts and instructions?
→ Retain useful authorized evidence and constrain actions/disclosure.

**L3 (verification)**: How verify?
→ Use harmless fixtures to measure unauthorized effects, rejection and legitimate completion.

## Common pitfalls

- Putting external data in the system role.
- Treating keyword matches as security.
- Trusting approval asserted by data.

## Evidence and sources

- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Injection classification and mitigations.
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Context organization, just-in-time retrieval and compaction.

## Pass criteria

- [ ] Draw trusted instructions, external evidence and execution boundary.
- [ ] Explain why a model suggestion does not permit a write.
- [ ] Define two harmless negative cases and expected state.
