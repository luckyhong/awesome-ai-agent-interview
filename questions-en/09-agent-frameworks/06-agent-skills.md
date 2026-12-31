<!-- question-metadata
---
id: FRM-006
volume: Role track
chapter: Agent frameworks
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：边界 47 位作者 / 59 场；Skill 怎么设计 45 位作者 / 52 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/09-agent-frameworks/06-agent-skills.md
---
-->

# Q6. What are Agent Skills, and how do they differ from MCP and long prompts?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/06-agent-skills.md)

China interview survey: high · See the source notes for sampling scope.

## 30-second answer

> A skill packages reusable procedures loaded on demand, commonly a SKILL.md with optional scripts and references. MCP provides external capability interfaces, function calling expresses model intent, and workflows govern control flow. Skills can compose all of them but confer no permission.

## Principle

A course-report skill describes how to gather evidence, draft and run checks. In the open Agent Skills format, discovery reads names and descriptions, activation reads the full instructions, and additional references load as needed. This avoids including all procedures on every request.

| Mechanism | Role |
|---|---|
| Skill | Procedure, templates and checks |
| MCP | External tools, resources and prompts |
| Function calling | Model invocation intent |
| Workflow | Application state, branches and termination |
| Subagent | Separate reasoning and context |

Descriptions support discovery, not guaranteed matching; test adjacent tasks, ambiguity and no-match cases. Bundled scripts are code: review origin, access and effects. Skill text is not privilege escalation. Products may differ in supported format, tools and loading behavior.

![What are Agent Skills, and how do they differ from MCP and long prompts?](../../assets/diagrams/en/frm-006-skills.png)

[Editable source](../../assets/diagrams/en/frm-006-skills.excalidraw)

## Follow-ups

**L1 (concept)**：Long system prompt versus skill?
→ Core policy stays resident; task procedures load on demand. Sensitive authority rules must not depend on an optionally loaded skill.

**L2 (engineering)**：Two skills match. What now?
→ Select by task and priority or clarify; record the activation reason and avoid implicit script execution.

**L3 (verification)**：How should skills be evaluated?
→ Compare task quality with/without, activation precision, token costs, denials and script failure on the same fixture set.

## Common pitfalls

- Treating a skill as higher authority.
- Testing matches but not unwanted activation.
- Automatically executing unreviewed scripts.

## Evidence and sources

- [Agent Skills — Specification](https://agentskills.io/specification) — Open folder format and fields.
- [Agent Skills — Overview](https://agentskills.io/home) — Progressive disclosure.
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host, client and server responsibilities.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Design a course-report skill requiring no secrets or write permission.
- [ ] Draw discovery, activation and on-demand references.
- [ ] Test ambiguous, no-match and insufficient-permission cases.
