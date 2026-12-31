<!-- question-metadata
---
id: SYS-002
volume: Distinction
chapter: System design
tracks: [agent, application, fde, platform, on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：从零设计 Agent 11 位作者 / 11 场。第二段样本里「各家 Harness 底层差异」是 28 位作者 / 41 场，两段不混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/14-system-design/02-design-coding-agent.md
---
-->

# Q2. Design a coding agent system

`Distinction` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / fde / platform / on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/02-design-coding-agent.md)

China interview survey: low · See sample scope in the source notes.

## 30-second answer

> A coding agent works from execution feedback: pin a baseline, explore on demand, isolate execution, make scoped changes, test and review independently. Runtime authorizes tools; commits and releases follow the approved scope. Tests establish evidence, not complete correctness.

## Principle

Example: add pagination to a course API without changing authorization. Confirm target branch, caller compatibility, test commands and file/network boundaries.

| Component | Design |
|---|---|
| Workspace | Independent checkout or worktree; record baseline SHA, dirty state, dependency version |
| Exploration | Search, symbols and references on demand; file text cannot grant authority |
| Execution | Least-privilege sandbox; isolate secrets and restrict network/tool access |
| Edit/verify | Start with failure cases; run relevant and impacted regression tests within budget |
| Delivery | Readable diff, test logs, unverified risks and PR; release only with authorized scope |

Separate baseline failures, environment blockers and regressions. Do not delete tests or loosen assertions to get green checks. Inspect unintended files, permission changes and old clients. External writes or deployment need independent authorization at the executor.

Ten independent five-minute tasks on two workers ideally take 25 minutes; conflicts, dependencies and CI can change the critical path. Use branch isolation and one writer for coupled changes.

![Design a coding agent system](../../assets/diagrams/en/sys-002-coding-sandbox.png)

[Editable source](../../assets/diagrams/en/sys-002-coding-sandbox.excalidraw)

## Follow-ups

**L1 (concept)**：Why not put a whole repo in context?
→ Window, cost, noise and secret exposure matter. Locate the relevant code, then read what is needed.

**L2 (engineering)**：Keep retrying failed tests?
→ Pin inputs and environment, compare baseline, bound retries, report no progress or missing permission.

**L3 (verification)**：How do we prove success independently?
→ Record actual commands, exit codes, covered boundaries, baseline and diff; verify release separately.

## Common pitfalls

- Executing unreviewed scripts with broad rights.
- Allowing the model to approve push or deployment.
- Claiming whole-project validation from one passing test.

## Evidence and sources

- [Claude Code — Best practices](https://code.claude.com/docs/en/best-practices) — Exploration, verification and permissions.
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — On-demand context.
- [China interview survey notes](../../interviews/china-hot/SOURCES.md); not real reports submitted here.

## Pass criteria

- [ ] Draw exploration, edit, execution, verification and release boundaries.
- [ ] Differentiate baseline failures, regressions and unverified areas.
- [ ] Design backward-compatible pagination tests.
