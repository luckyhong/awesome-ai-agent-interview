# From tools to a complete agent system

[中文](INTEGRATION.md) · [Learning path](../README.en.md#learning-path) · [Previous stage: reliability](RELIABILITY.en.md)

These 17 questions across three chapters prepare you to explain decision ownership, execution, durable state, authorization, recovery and evidence of completion. Knowing framework names alone is insufficient.

## Where to start

| Background | Start with | Produce |
|---|---|---|
| New programmer, student, non-developer | [Backend foundations](../questions/17-backend-foundations/README.md) (Chinese) → [Five-lesson pilot](CORE-PILOT.en.md) → MCP-001/003 | Explain one call in plain language and change a lab fixture. Learn functions, variables, JSON and HTTP if needed |
| Mobile, frontend, full-stack | MCP-002/005, FRM-003/007 | Separate streaming UI, cancellation and actual task state; draw client/server boundary |
| Java / Go / Python backend | FRM-001/004/007, MAS-004 | Design durable state, service contracts, recovery and idempotency |
| QA, data, applied ML | MAS-002/003, MCP-004, FRM-005 | Design independent gold labels, denial cases and fair baselines |
| SRE, platform, senior architecture | MAS-001/004/005, FRM-002 | Explain cost, failure domains, rollout, isolation, migration and rollback |

The standard-library examples require no GPU, account, paid API or cloud service. The paths are suggestions, not restrictions by age, education or former role. Skip familiar material only after a closed-book check.

## Study the three modules

| Module | Sequence and outcome |
|---|---|
| Connecting capabilities | [MCP-001](../questions-en/08-mcp-protocol/01-what-is-mcp.md) → [003](../questions-en/08-mcp-protocol/03-mcp-vs-function-calling.md) → [002](../questions-en/08-mcp-protocol/02-mcp-architecture.md) → [005](../questions-en/08-mcp-protocol/05-build-mcp-server.md) → [004](../questions-en/08-mcp-protocol/04-mcp-security-risks.md): interfaces, identity, versions, execution |
| Orchestration | [FRM-004](../questions-en/09-agent-frameworks/04-build-vs-use-framework.md) → [001](../questions-en/09-agent-frameworks/01-langgraph-core-concepts.md) → [003](../questions-en/09-agent-frameworks/03-openai-agents-sdk.md) → [006](../questions-en/09-agent-frameworks/06-agent-skills.md) → [005](../questions-en/09-agent-frameworks/05-langchain-vs-llamaindex.md) → [002](../questions-en/09-agent-frameworks/02-framework-comparison.md) → [007](../questions-en/09-agent-frameworks/07-java-go-agent-frameworks.md): state and responsibility, not brands |
| Multiple agents | [MAS-002](../questions-en/06-multi-agent-systems/02-when-to-use-multi-agent.md) → [001](../questions-en/06-multi-agent-systems/01-multi-agent-architecture-patterns.md) → [004](../questions-en/06-multi-agent-systems/04-agent-communication.md) → [003](../questions-en/06-multi-agent-systems/03-common-failure-modes.md) → [005](../questions-en/06-multi-agent-systems/05-a2a-protocol.md): split based on measured benefit |

## Capstone: a course-report assistant

Do not add roles for their own sake. Start with two read-only sources and produce one preview; save a local report only after approval of the exact content. Compare direct orchestration, one agent with concurrent tools, and supervisor with specialists on the same task. Keep complexity only if it delivers measured improvement.

```bash
python3 labs/integration-capstone/lab.py
(cd labs/integration-capstone && python3 test_lab.py)
```

[Source](../labs/integration-capstone/lab.py) · [Tests](../labs/integration-capstone/test_lab.py)

| Case | Required observation |
|---|---|
| Out-of-order or identical duplicate lookup | Same preview, no duplicate aggregation |
| Missing, stale, cross-user or conflicting evidence | No usable preview |
| No approval, wrong identity, changed content or operation | Zero saved reports |
| Save succeeds before checkpoint update crashes | Reopen the database, reconcile receipt; one saved report |
| Changed content under same operation ID | Conflict; no overwrite |

The fixture uses the standard library, fictional inputs and SQLite. No LLM or network runs; this does not establish MCP/A2A interoperability, model quality or production authorization. The transaction is local to the report and receipt. Real external services may require an idempotency contract, reconciliation or escalation.

## Demonstrate mastery at three levels

- **Introduction:** explain the end-to-end flow in two minutes, predict the failures, run tests and modify one fixture.
- **Developer:** implement a read-only tool and error mapping; choose an official MCP SDK and actual host, pin versions and test discovery, invocation and errors. Then replace the local adapter with a graph or custom loop, retaining regressions. Keep redacted traces and identify untested areas. A deterministic stub is fine initially, but distinguish it from a real model.
- **Advanced:** draw components and trust boundaries. Compare three architectures on one evaluation set; report actual success, P95, cost per success, permission failures and recovery. Add concurrency and a real restart and verify external idempotency semantics.
- **Interview:** if you lack production experience, state what you reproduced locally, observed and have not verified. Ask the interviewer or practice partner to change a constraint and explain your revised design.

Prepare a project README, architecture diagram, regression report and execution records. Explain one full path before tackling more complex system design.
