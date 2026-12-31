<!-- question-metadata
---
id: BKE-008
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/17-backend-foundations/08-observability-logs-metrics-traces.md
---
-->

# Q8. Observability: logs, metrics and traces for agents

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/08-observability-logs-metrics-traces.md)

## 30-second answer

> Metrics show trends and alerts; logs capture events; traces correlate spans for a task. Agent telemetry should include decision stages, model/tool timing, tokens, outcome and evidence references. Default to redacted necessary metadata, not wholesale prompts or tool contents.

## Principle

| Signal | Example |
|---|---|
| Metric | Full success, P95, queue wait, tokens per success, critical denial |
| Log | Task ID, event type, error category, timestamp, state |
| Trace | Root task, model, retrieval, tool and approval spans |

Root runs 0–100ms, two overlapping spans take 70 and 65ms; do not sum them to 135ms. Use timeline for waiting and overlap. Record authorized evidence references, versions and verification; raw content debugging needs separate access, retention and audit. Avoid high-cardinality user IDs in metrics; aggregate at appropriate levels to protect cost and privacy.

Success derives from business terminal state, not queued or streamed output. Telemetry failure must not alter authority or task facts. Correlate retries and long-task lifecycle deliberately.

## Follow-ups

**L1 (concept)**：Can logs replace traces?
→ Individual events do not automatically establish causality or critical path; signals complement each other.

**L2 (engineering)**：How reproduce failures without leaking data?
→ Use redacted metadata, versions and controlled fixtures; limited audited raw samples only when necessary.

**L3 (verification)**：How alert?
→ Tie queue wait, success, spend and critical failures to explicit SLA, denominator, window and impact; inject failures to test alarms.

## Common pitfalls

- Summing child spans as root time.
- Logging secrets and user documents wholesale.
- Counting HTTP 200 as task success.

## Evidence and sources

- [OpenTelemetry — Signals](https://opentelemetry.io/docs/concepts/signals/) — Logs, metrics and trace concepts.
- [OpenTelemetry — GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md) — GenAI names; pin the deployed convention version.

## Pass criteria

- [ ] Draw logs, metrics and traces for one task.
- [ ] Explain root time under overlapping spans.
- [ ] Define a metric with denominator, window and threshold.
