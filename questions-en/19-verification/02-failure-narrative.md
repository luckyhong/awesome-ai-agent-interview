<!-- question-metadata
---
id: VER-002
volume: Interview verification
chapter: Interview verification
tracks: [agent, application, fde, platform, on-device]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/19-verification/02-failure-narrative.md
---
-->

# Q2. How to explain a failure without hiding the evidence

`Interview verification` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/19-verification/02-failure-narrative.md)

## 30-second answer

> A useful failure narrative covers observation, impact, diagnosis, repair and prevention, not drama. Distinguish facts from hypotheses, identify your decisions and use a regression case to demonstrate the targeted fix.

## Principle

Imagine a lab where a tool commits but its response is lost, and a retry creates a duplicate. Timeline: commit, timeout, second write, detection. Root cause is not “bad network”; the code equated a missing response with no commit and lacked idempotency. Reproduce the same disconnect after repair; only one record remains.

Document triggers, detection gaps, impact, rollback and prevention. Do not invent losses. A real local failure is valid if labeled. Google SRE's blameless postmortem practice targets system improvement rather than removing accountability.

## Follow-ups

**L1 (concept)**：How distinguish cause from symptom?
→ Connect observations and test competing hypotheses.

**L2 (engineering)**：Prevent recurrence?
→ Add fault injection to CI and define alerting/ownership.

**L3 (verification)**：What compare?
→ Same input and disconnect point; compare durable state, not HTTP success.

## Common pitfalls

- Claiming someone else's incident
- repair without regression
- blaming the model for everything.

## Evidence and sources

- [Google SRE postmortem culture](https://sre.google/sre-book/postmortem-culture/)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Choose a failure you actually encountered; write half a page including trigger, evidence, fix, replay and what remains unproven.
