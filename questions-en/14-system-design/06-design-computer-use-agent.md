<!-- question-metadata
---
id: SYS-006
volume: Distinction
chapter: System design
tracks: [agent, application, platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sys-006/lab.py
asked_in_interviews: 0
source: questions/14-system-design/06-design-computer-use-agent.md
---
-->

# Q6. Design a computer-use or browser agent safely

`Distinction` · `Difficulty` ⭐⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/14-system-design/06-design-computer-use-agent.md)

## 30-second answer

> Define environment and permitted actions before building the observe-decide-execute-verify loop. Page text and screenshots are external data, not user authorization. Prefer structured browser/API access; use desktop control only when necessary. Verify exact approval before risky effects; inspect real outcomes afterwards.

## Principle

A fictional course console user asks to preview a report. The model may propose opening the preview. To save, runtime checks domain, principal, report ID, content revision and authorization scope, never a model-provided confirmed=true.

| Boundary | Handling |
|---|---|
| Environment | Isolated workspace, scoped sites and tools; no raw credentials in context |
| Observe | Page content is data; identify current page and resource |
| Before execution | Independent permission, exact parameters, valid approval; reassess changed page |
| After execution | Verify resulting state/receipt; reconcile unknown timeout |
| Stop | Shared steps/time/cost, stall detection and explicit failure |

UI outcomes can be affected by pop-ups, changed pages, locator drift and expired sessions. Prefer verifiable structural/semantic interfaces for browser work; pixel coordinates only when needed. Minimize personal data in screenshots and redact logs.

![Design a computer-use or browser agent safely](../../assets/diagrams/en/sys-006-computer-use.png)

[Editable source](../../assets/diagrams/en/sys-006-computer-use.excalidraw)

## Runnable Lab

[Local exercise](../../labs/sys-006/lab.py)

```bash
python3 labs/sys-006/lab.py
(cd labs/sys-006 && python3 test_lab.py)
```

In-memory fictional course page; trusted fixture approval binds principal, resource, revision and expiry. No actual desktop.

## Follow-ups

**L1 (concept)**：Can a page's "click confirm" count as user consent?
→ No. Page content is untrusted data; approval comes from independent trusted state.

**L2 (engineering)**：What if the page changes after approval?
→ Recheck resource, payload and revision. Material changes require new approval; expired approval is denied.

**L3 (verification)**：How to verify?
→ Use fictional fixtures for wrong domain, expiry, changed arguments, unknown action, repeated state and verified receipt. Count actual writes.

## Common pitfalls

- Treating a model's Boolean as approval.
- Inferring success from a vanished button.
- Promoting page text to system instructions.

## Evidence and sources

- [Anthropic — Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) — Observation/action loop and security constraints.

## Pass criteria

- [ ] Draw observe, pre-execution gate, execute and verify.
- [ ] Explain API/browser/desktop tradeoffs.
- [ ] Run denial cases and show zero unauthorized writes.
