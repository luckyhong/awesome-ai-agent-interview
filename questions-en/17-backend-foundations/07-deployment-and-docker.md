<!-- question-metadata
---
id: BKE-007
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/17-backend-foundations/07-deployment-and-docker.md
---
-->

# Q7. Deploying agent services: containers, configuration and probes

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/07-deployment-and-docker.md)

## 30-second answer

> Images pin code, dependencies and runtime; configuration and secrets are injected separately. Startup, readiness and liveness probes answer different questions. Deploy API and workers independently. Validate compatibility before rollout; drain work safely on termination. Rollback is more than swapping an image.

## Principle

| Component | Release requirement |
|---|---|
| Image | Locked dependencies/digest and repeatable build; no secret layers |
| Configuration | Review environment differences, manage/rotate secrets, never log them |
| Startup | Initialization completed? |
| Readiness | Accept new work now? |
| Liveness | Unrecoverable failure requiring restart? |

A transient DB outage may make an instance unready without requiring restart; avoid restart storms. On worker termination, stop claiming, maintain leases until safe exit or checkpoint, reclaim incomplete work. Fence stale completions. During rollout, both worker versions need compatible task schemas; expand/contract migrations and rollback must handle queued messages, state revisions and config.

## Follow-ups

**L1 (concept)**：Does Docker make environments identical?
→ Images pin part of runtime; CPU architecture, kernel, config, network and dependencies can differ.

**L2 (engineering)**：Why distinguish readiness and liveness?
→ One controls traffic, the other restart; a dependency outage is not necessarily process failure.

**L3 (verification)**：How to validate deployment?
→ Stop workers, reclaim tasks, roll old clients through upgrade, test probes/config/rollback; record actual behavior, not container start alone.

## Common pitfalls

- Secrets in image layers or logs.
- Restart storms on DB blips.
- Image rollback ignoring schema and queued tasks.

## Evidence and sources

- [Docker — Build secrets](https://docs.docker.com/build/building/secrets/) — Build-time secrets.
- [Kubernetes — Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) — Probe responsibilities.
- [Kubernetes — Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) — Termination lifecycle.

## Pass criteria

- [ ] Draw independently deployed API and workers.
- [ ] Design the three probes.
- [ ] State graceful termination and rollback fault cases.
