<!-- question-metadata
---
id: FDE-002
volume: Specialist tracks
chapter: Specialist tracks
tracks: [fde]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/20-role-tracks/02-fde-delivery.md
---
-->

# Q2. FDE delivery: from a successful proof of concept to production

`Specialist tracks` · `Difficulty` ⭐⭐⭐⭐ · `Track` fde · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/20-role-tracks/02-fde-delivery.md)

## 30-second answer

> A proof of concept shows feasibility within a bounded scenario. Production also needs data authorization, quality gates, operations and user workflow. Agree scope and acceptance first, progress from isolated experiment to limited pilot, and ensure rollback, traceability and ownership.

## Principle

For a policy assistant, the POC uses anonymized documents and simulated identities. Before pilot, introduce approved representative data, authorization groups, conflicting versions and missing evidence; freeze baseline and critical failure thresholds. Verify the workflow with approved pilot users, recording errors, escalation, latency and cost.

Release requirements include permission review, backup/rollback exercise, alerts, deletion, runbooks and handoff. A POC does not validate real load or production security; a demo “95%” is not a release target. Have maintainers independently replay and fix a failure before handoff.

## Follow-ups

**L1 (concept)**：Real data in POC?
→ Only with explicit authorization, isolation and minimization.

**L2 (engineering)**：When not release?
→ Critical safety failure, no rollback or no maintenance owner.

**L3 (verification)**：Verify handoff?
→ Customer maintainer independently diagnoses and regresses one failure.

## Common pitfalls

- Deploying after demo success
- using unauthorized data
- leaving no owner.

## Evidence and sources

- [Palantir role description](https://www.palantir.com/careers/students-and-early-talent)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Write a POC-to-pilot gate with normal and critical tests, rollback triggers, owners and reproducible exercises.
