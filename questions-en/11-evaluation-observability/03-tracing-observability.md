<!-- question-metadata
---
id: EVL-003
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 38 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/11-evaluation-observability/03-tracing-observability.md
---
-->

# Q3. How do you design Agent observability and traces?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / fde / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/03-tracing-observability.md](../../questions/11-evaluation-observability/03-tracing-observability.md)

Frequently asked in China: medium · How do you diagnose a bad answer and feed failures back?

## 30-second answer

> A task trace correlates model calls, retrieval, tools, authorization, handoffs and actual outcomes. Each span records type, parent, time, status, versions and needed usage. Capture structured/redacted metadata by default, not full conversation or private reasoning. A trace explains observed execution; it does not guarantee safe or deterministic replay.

## Principle

![EVL-003 — principle diagram](../../assets/diagrams/en/evl-003-trace.png)

Editable source: [evl-003-trace.excalidraw](../../assets/diagrams/en/evl-003-trace.excalidraw)

A learner asks why a report wasn't generated. Correlate the request with spans:

| Span | Minimal useful fields |
|---|---|
| task | trace ID, redacted category, release version, actual outcome |
| model | span/parent ID, model and prompt version, duration, input/output tokens |
| retrieval | index version, authorized candidate IDs, count and duration |
| tool/approval | operation ID, tool name, authorization, receipt state and duration |
| handoff | source/destination, state reference and failure reason |

A span success flag is not proof of final business success. Do not sum concurrent child durations to get end-to-end latency; use the root wall-clock span and account for queueing.

Default to metadata; retain redacted content briefly only when necessary and permitted. Failure-prioritized sampling needs buffers and budgets and can still lose traces. Turn anonymized reproducible failures into offline cases rather than publishing private user text.

Reconstruct scenarios without replaying external writes.

## Runnable Lab

[Mechanism exercise: labs/evl-003](../../labs/evl-003/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/evl-003/lab.py
(cd labs/evl-003 && python3 test_lab.py)
```

Fixed spans model concurrent work and a failed final outcome; only allowed metadata is exported. Not a full OpenTelemetry implementation; field allowlisting alone cannot sanitize field values.

## Follow-ups

**L1 (concept)**: Trace, span and thread?
→ A trace correlates execution, a span is one operation, a thread can span requests.

**L2 (engineering)**: How log sensitive data?
→ Default to metadata; redact and limit access/retention if content is necessary.

**L3 (verification)**: How verify diagnosability?
→ Inject missing spans/versions, outcome mismatches and timing errors; measure coverage/loss.

## Common pitfalls

- Dumping user text or secrets into traces.
- Equating span success with task success.
- Replaying real writes.

## Evidence and sources

- [OpenTelemetry — GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — Entry point for GenAI telemetry conventions; pin the version.
- [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/) — Tracing and sensitive-data configuration.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Tasks, trials, graders, outcomes and human calibration.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; wording is paraphrased.

## Pass criteria

- [ ] Draw a trace with concurrent retrieval.
- [ ] Explain root duration versus summed child times.
- [ ] Run the lab and check absence of synthetic private values.
