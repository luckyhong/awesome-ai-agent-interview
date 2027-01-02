# Transition paths · pick the one that matches where you came from

> Whatever role you came from, the spine is the same: **Foundations → Differentiators → Role Track (pick one) → Verification**.
> Three things change: how your existing skills transfer, where you are likely to get stuck, and which angle the interviewer will use to test you.
> Find your background, read that section, then enter the spine.

The Chinese original is [LEARNING-PATHS.md](LEARNING-PATHS.md). The study order for the questions themselves is in [README.en.md](../README.en.md#learning-path).

---

## iOS / Android → on-device plus cloud AI engineer

- **What you already have**: on-device experience, performance and memory sense, shipping an app end to end, judgment about user experience.
- **Where people get stuck**: backend basics (API design, databases, concurrency, deploy) and data / evaluation. Interviews often expose this.
- **Catch-up order**: backend basics → LLM intuition → RAG / Agent → evaluation throughout → on-device AI as the difference (quantization, on-device vs cloud routing, privacy).
- **Story**: not "an engineer who glues Agents together", but someone who ships an AI product across device and cloud. On-device work can distinguish a portfolio when supported by actual device and cloud-boundary checks.
- **How they will test you**: "You came from mobile. Why can you build an Agent?" Answer with a backend project and evaluation numbers, not a slogan.

## Frontend → AI application engineer

- **What you already have**: interaction and streaming UX, the TypeScript ecosystem, shipping a product UI quickly.
- **Where people get stuck**: server depth (queues, cache, auth, deploy) and model intuition (tokens, context, hallucination).
- **Catch-up order**: ship one backend service with auth and a database → structured output and streaming → RAG → evaluation.
- **Story**: you own the experience layer of an AI product, and you can deliver the whole path. Streaming render and tool-call visualization are home ground.
- **How they will test you**: "Besides a chat wrapper, what have you built?" Answer with RAG quality numbers and a cost calculation.

## Backend (Java / Go / Python) → Agent / platform engineer

- **What you already have**: distributed systems, concurrency, stability, engineering habits. These transfer to the agent execution layer.
- **Where people get stuck**: model intuition and evaluation thinking. It is easy to treat an Agent like an ordinary microservice and underestimate uncertainty.
- **Catch-up order**: LLM intuition → tool calling / MCP → context engineering → deeper evaluation → harness and runtime.
- **Story**: you are the person who turns an unstable model into a stable system. A Java background can map onto Spring AI; reuse the old foundations in this setting.
- **How they will test you**: "What if the Agent runs away?" Answer with rate limits, circuit breakers, sandboxes, and a human fallback — the stability work you already know.

## QA → evaluation engineer

- **What you already have**: test-case design, regression sense, quality gates. These transfer to evaluation.
- **Where people get stuck**: enough development depth to write an evaluation harness and read Agent code, plus model basics.
- **Catch-up order**: Python engineering → LLM intuition → golden set and grader design → Judge calibration → CI gates.
- **Story**: this is not "changing careers". It is moving quality engineering onto AI systems.
- **How they will test you**: "Can you write code?" Answer with a runnable evaluation scaffold in a repo.

## Ops / SRE → AI platform / inference engineer

- **What you already have**: deploy, monitoring, cost, incident handling. That maps onto the platform track and the inference track.
- **Where people get stuck**: the application picture (how RAG / Agent actually work) and model-serving details (vLLM, quantization, batching).
- **Catch-up order**: a fast pass over the application picture → model gateway and routing → inference optimization → observability and cost attribution.
- **Story**: you keep reliability and cost in check. Multi-tenant limits, rate limits, and degradation are already your language.
- **How they will test you**: "How would you reduce inference cost without losing required quality?" Walk through routing, cache, quantization, and batching, and do the arithmetic in the room.

## Data / applied ML → Agent engineer

- **What you already have**: data processing, feature and metric sense, model intuition.
- **Where people get stuck**: software engineering (services, APIs, tests, delivery) and the pace of shipping a product.
- **Catch-up order**: a fast pass over backend basics → Agent architecture → tools / MCP → system design and a polished project.
- **Story**: someone who understands data and can also ship an Agent can connect offline experiments to verifiable user outcomes.
- **How they will test you**: "Has this been in production? Who uses it?" Provide authorized deployment evidence and feedback if available; otherwise be honest about local validation and its limits.

---

## One project, different practice priorities

To build from scratch, start with [week one](../projects/knowledge-action-agent/START.en.md). Every background follows the [D01–D30 core](../projects/knowledge-action-agent/CURRICULUM.en.md). Experienced developers can spend less time on familiar reading but must meet prerequisite gates with their own work. These are additional practice priorities, not separate courses.

| Background | Extra practice | Evidence to show |
| --- | --- | --- |
| New to Python / student | [D01](../projects/knowledge-action-agent/curriculum/D01.en.md), [D05](../projects/knowledge-action-agent/curriculum/D05.en.md) | Write input validation, reproduce success and failure |
| iOS / Android / frontend | [D19](../projects/knowledge-action-agent/curriculum/D19.en.md), [D24](../projects/knowledge-action-agent/curriculum/D24.en.md) | A disconnected client is not a failed task; original receipt and full-frame cursor |
| Java / Go / Python backend | [D09](../projects/knowledge-action-agent/curriculum/D09.en.md), [D13](../projects/knowledge-action-agent/curriculum/D13.en.md) | Irrelevant retrieval, bounded loops and denied tools |
| QA / data / applied ML | [D10](../projects/knowledge-action-agent/curriculum/D10.en.md), [D27](../projects/knowledge-action-agent/curriculum/D27.en.md) | Evaluation denominators, no evidence, failure attribution and new regressions |
| SRE / senior / platform | [D23](../projects/knowledge-action-agent/curriculum/D23.en.md), [D28](../projects/knowledge-action-agent/curriculum/D28.en.md) | Stale lease denial, restart receipt and local deployment limits |

All routes return to [D29 independent transfer](../projects/knowledge-action-agent/curriculum/D29.en.md) and [D30 defense](../projects/knowledge-action-agent/curriculum/D30.en.md). Mark real SDK, device, model or production checks not run if you have no actual evidence; do not present reference results as your implementation.

## Shared rules

1. **Advance by the pass criteria, not by the calendar.** If you cannot meet a volume's bar, stay and practice. Do not carry the gap forward.
2. **Evaluation runs through the whole path.** From the first project, keep a golden set. "How do you know it works" should always have an answer.
3. **Leave a trail.** Keep notes and evidence locally or share sanitized artifacts. Verify portfolio claims without publishing keys or personal records.
4. **Frameworks are vehicles.** You have learned it when you can switch frameworks. APIs change; mechanisms and verification methods transfer.

## Starting with basics or existing engineering experience?

The [tiered integration path](INTEGRATION.en.md) provides distinct starting points for beginners, students, career changers, backend, mobile, QA and senior engineers. Offline work needs no paid model; actual SDK/host interoperability is tested separately.

Continue with [system design and backend engineering](SYSTEM-ENGINEERING.en.md), including durable tasks, crash recovery and cross-principal checks.

[Tiered model engineering](MODEL-ENGINEERING.en.md) supports application developers and model/platform roles; calculate examples, then validate target models rather than treating fixtures as measurements.

Complete the [interview practice path](INTERVIEW-READINESS.en.md) with background-specific tasks, independent coding, project evidence and a mock rubric.
