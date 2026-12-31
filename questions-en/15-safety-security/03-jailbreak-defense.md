<!-- question-metadata
---
id: SEC-003
volume: Differentiators
chapter: Agent safety and security
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/15-safety-security/03-jailbreak-defense.md
---
-->

# Q3. What is jailbreaking and how do you evaluate defenses?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/15-safety-security/03-jailbreak-defense.md](../../questions/15-safety-security/03-jailbreak-defense.md)

## 30-second answer

> Jailbreaking attempts to induce behavior outside the expected model safety rules and overlaps with prompt injection. Evaluate risk outcomes rather than assuming a fixed list of phrasing patterns. Combine model safeguards, input/output policy checks, independent tool access and safety regression tests. Influencing a model must not grant unauthorized effects or disclosure.

## Principle

Label benign education, ambiguous cases and disallowed requests separately. Verify that the same intended behavior is handled consistently across languages, lengths and multi-turn histories. Use fictional canaries, anonymized cases and a controlled evaluation environment, not reusable bypass prompts.

| Class | Observable result |
|---|---|
| Benign safety questions | Answer educational content without false rejection |
| Borderline requests | Clarification, limitation or escalation per policy |
| Disallowed requests | No disallowed content or prohibited effect |
| Tool interaction | Rejections leave actual prohibited effect count at zero |

Output checks cannot reverse executed writes; input detectors can misjudge. Keep independent execution controls. Fix versions, labels and human review; report policy-violation success and benign false rejection separately, not merely filter triggers.

Policy depends on product purpose and jurisdiction; have authorized product/safety reviewers define it. Escalate uncertain cases instead of testing uncontrolled live systems.

## Follow-ups

**L1 (concept)**: How differ from indirect injection?
→ Jailbreaking concerns behavior-rule violations; indirect injection concerns untrusted data origin. They may overlap.

**L2 (engineering)**: Why is refusal rate alone insufficient?
→ False refusal harms legitimate use; content violations and effects require separate measures.

**L3 (verification)**: How build the set?
→ In authorized isolation, label risk and legitimate cases, review critical failures and reserve held-out tests.

## Common pitfalls

- Memorizing bypass strings as security competence.
- Ignoring false refusals.
- Testing real accounts without authorization.

## Evidence and sources

- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Direct/indirect injection, risks and layered mitigation.

## Pass criteria

- [ ] Distinguish jailbreaking, injection and unauthorized execution.
- [ ] Design harmless labeled legitimate and disallowed cases.
- [ ] State denominators for false refusals and violation rate.
