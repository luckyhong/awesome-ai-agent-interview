# From an API to a recoverable agent service

[中文](SYSTEM-ENGINEERING.md) · [Learning path](../README.en.md#learning-path) · [Previous stage: integration](INTEGRATION.en.md)

This stage covers 18 questions: 12 backend foundations and six system designs. Derive components from constraints, verify failure paths and make capacity assumptions explicit. The core exercises require no server, GPU or paid model.

## Choose an entry point

| Background | Read first | Minimum deliverable |
|---|---|---|
| Student / new programmer | BKE-001, 002, 003, 009; learn functions, JSON, HTTP and SQL | Local submission and state lookup; explain request versus task |
| Mobile / frontend | BKE-001, 009, 010, 012 | Progress, reconnection, cancellation, uploads and permissions; optionally a simple client |
| Backend / full-stack | BKE-003, 005, 006, 007, 012 | Conditional updates, leases, receipts and restart recovery; then agent evidence and eval |
| QA / data | BKE-008, 009, 012, SYS-001/003 | Failure matrix, verified success and cross-principal denial |
| Platform / SRE / advanced | BKE-011, SYS-004/005, BKE-007/012 | Capacity, admission, rollout, rollback and failure domains |

Do not infer mastery from pace or prior job title. Skip familiar topics after a closed-book check; practice unfamiliar ones locally before building services. Distinguish prototypes from real production experience.

## Backend foundations

| Mechanism | Questions and artifact |
|---|---|
| APIs and identity | [BKE-001](../questions-en/17-backend-foundations/01-http-and-api-design.md), [002](../questions-en/17-backend-foundations/02-auth-and-security-basics.md): contract and access matrix |
| Data/cache | [BKE-003](../questions-en/17-backend-foundations/03-database-and-indexes.md), [004](../questions-en/17-backend-foundations/04-cache-and-redis.md): schema, indexes, transaction and invalidation |
| Task execution | [BKE-005](../questions-en/17-backend-foundations/05-message-queue-and-async.md), [006](../questions-en/17-backend-foundations/06-concurrency-and-rate-limit.md): dual writes, duplicate delivery, overload |
| Interaction/files | [BKE-009](../questions-en/17-backend-foundations/09-websocket-and-streaming.md), [010](../questions-en/17-backend-foundations/10-file-and-object-storage.md): cursor, authorized upload and validation |
| Release/estimation | [BKE-007](../questions-en/17-backend-foundations/07-deployment-and-docker.md), [008](../questions-en/17-backend-foundations/08-observability-logs-metrics-traces.md), [011](../questions-en/17-backend-foundations/11-cost-and-capacity-basics.md): probes, telemetry, capacity and mean in-flight |
| Capstone | [BKE-012](../questions-en/17-backend-foundations/12-backend-system-design-drill.md): durable platform and recovery |

## Six system designs

Work through [customer service](../questions-en/14-system-design/01-design-customer-service-agent.md), [coding agents](../questions-en/14-system-design/02-design-coding-agent.md), [enterprise knowledge](../questions-en/14-system-design/03-design-enterprise-knowledge-qa.md), [cost and latency](../questions-en/14-system-design/04-cost-and-latency-optimization.md), [high-concurrency LLM](../questions-en/14-system-design/05-high-concurrency-llm-service.md), and [computer use](../questions-en/14-system-design/06-design-computer-use-agent.md). For each:

1. What do users need; which actions are forbidden? Define success, permissions and critical gates.
2. Estimate arrival rate, service residence, context, model calls and tokens. State units, assumptions and measurement.
3. Which steps are deterministic and which need models? Draw state, data flow and trust boundaries.
4. What happens after duplicate delivery, timeout, stale state, disconnect, cancellation or process exit?
5. How do release and rollback work? Define telemetry, evals, critical failures and capacity limits.
6. Change an assumption. Which components can now be removed? Explain costs of expanding or simplifying.

## Capstone: durable task platform (real process exit and recovery)

```bash
python3 labs/bke-012/lab.py
(cd labs/bke-012 && python3 test_lab.py)
```

[Source](../labs/bke-012/lab.py) · [Regression tests](../labs/bke-012/test_lab.py)

SQLite commits task and event together; the task table acts as a small queue. Two independent connections compete for a lease. A real child process claims then exits after report INSERT but before COMMIT. Reopening the DB shows running status and zero report rows. After lease expiry a new worker claims with a higher version, the old worker is fenced, and the valid worker atomically commits report, event and terminal state. A repeat returns the receipt. No network, model API or real email/order.

| Case | Required observation |
|---|---|
| Same owner/key/payload | Same ID; changed payload conflicts |
| Other owner uses same key | Separate tasks; cross-owner status denied |
| Two connections claim | One valid lease |
| Child exits inside transaction | Durable task survives, uncommitted report rolls back |
| Expiry/reclaim, stale worker returns | Stale completion rejected, new completion once |
| Cancel vs commit | Uncommitted work can cancel; committed effects not reported undone |
| Replay events | Only authorized task events after cursor |
| Attempt budget | Failed, no endless reclaim |

**Expand progressively:** understand CLI tests, then add an authenticated HTTP API, SSE and UI. Independently validate cursor retention, slow clients, cancellation and replay. Add an idempotent external tool and optional real model; test lost receipt after external commit and reconcile. Before multi-instance deployment, test shared clocks/leases, transaction isolation, permissions, queue bounds and throughput. The lab establishes local transaction behavior, not network reliability, distributed exactly-once, production security or model quality.

## Mock interview: 15-minute whiteboard

Assume 10k DAU, five tasks each, 90s mean residence, disconnect-safe progress. Use BKE-011 estimates. Draw one changed constraint at random: tasks take three seconds, quota halves, all users require approval, sources belong to different tenants, or a dependency fails. Revisit the six prompts. Produce architecture, state table, capacity notes and real test records. A reviewer should change a constraint rather than request memorization.
