# 30 practice units

[中文](CURRICULUM.md) · [Project design](README.en.md) · [Week-one pilot](PILOT.en.md)

**D01–D30 are implemented: [week one](START.en.md), [week two](WEEK2.en.md), [week three](WEEK3.en.md), [week four](WEEK4.en.md), [week five](WEEK5.en.md), [week six](WEEK6.en.md).** Each unit depends on passing its predecessor (D01 has no in-project dependency). Live-model experiments in D04, D09 and D27 and the local MCP experiment in D26 are optional branches; learners may continue after passing offline checks. Finish each weekly checkpoint before proceeding.

The table lists gates, not evidence that learners have passed; see [actual maintainer verification](VERIFICATION.en.md) for week one. Each includes a normal path and at least one meaningful failure or boundary; later units rerun previous regressions. The question links select one to three closely related questions; existing labs remain optional micro-experiments rather than copies in the project.

## Week 1 · First run

V0.1 runnable Q&A CLI (no retrieval; answers are not verified evidence); independent D05 challenge.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D01](curriculum/D01.en.md) | Set up CLI and local workspace | [AGT-007](../../questions-en/03-agent-fundamentals/07-what-is-an-agent.md) · [BKE-001](../../questions-en/17-backend-foundations/01-http-and-api-design.md) | Fixed input has an explicit output; empty input and invalid command return distinct states |
| [D02](curriculum/D02.en.md) | Replaceable model interface | [LLM-002](../../questions-en/01-llm-fundamentals/02-sampling-parameters.md) · [PRM-002](../../questions-en/02-prompt-engineering/02-few-shot-vs-zero-shot.md) | Swap fixture model, observe calls; errors cannot produce a fake answer |
| [D03](curriculum/D03.en.md) | Structured response validation | [PRM-003](../../questions-en/02-prompt-engineering/03-structured-output.md) · [LLM-006](../../questions-en/01-llm-fundamentals/06-hallucination.md) | Reject missing fields, unknown kinds, duplicate keys, oversized or truncated output |
| [D04](curriculum/D04.en.md) | Optional live-model adapter and retry budget | [COD-005](../../questions-en/16-coding-challenges/05-llm-api-retry-wrapper.md) · [TOL-004](../../questions-en/05-tool-use-function-calling/04-error-retry-fallback.md) | Offline transport tests make zero network calls; timeout, rate limit and budget exhaustion are explicit |
| [D05](curriculum/D05.en.md) | Initial baseline and independent variant | [EVL-001](../../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md) · [PRM-006](../../questions-en/02-prompt-engineering/06-prompt-iteration-workflow.md) | All 8 fixed cases pass; implement unseen variant independently and record gaps |

## Week 2 · Answer from documents

V0.2 versioned knowledge base, citations and abstention; D10 comparison and unfamiliar queries.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D06](curriculum/D06.en.md) | Document parsing, ownership and versions | [RAG-001](../../questions-en/07-rag/01-rag-pipeline-overview.md) · [VDB-005](../../questions-en/12-vector-db-embedding/05-index-incremental-update.md) | Preserve ID, version, passage and visibility; reject invalid documents |
| [D07](curriculum/D07.en.md) | Chunking and citation offsets | [RAG-002](../../questions-en/07-rag/02-chunking-strategies.md) · [LLM-003](../../questions-en/01-llm-fundamentals/03-context-window-and-long-text.md) | Check boundaries, empty input and offsets; locate original passage |
| [D08](curriculum/D08.en.md) | Lexical retrieval and ranking | [COD-003](../../questions-en/16-coding-challenges/03-minimal-rag-pipeline.md) · [VDB-004](../../questions-en/12-vector-db-embedding/04-similarity-metrics.md) | Exact terms hit, irrelevant input abstains, ties are stable; filter by visibility before ranking |
| [D09](curriculum/D09.en.md) | Retrieval variant and embedding comparison | [VDB-002](../../questions-en/12-vector-db-embedding/02-embedding-model-selection.md) · [RAG-003](../../questions-en/07-rag/03-hybrid-search.md) | Reproduce lexical and fixed-vector comparisons; real embedding run requires data revision and model ID |
| [D10](curriculum/D10.en.md) | Citations, abstention and retrieval evaluation | [RAG-006](../../questions-en/07-rag/06-rag-troubleshooting.md) · [EVL-005](../../questions-en/11-evaluation-observability/05-rag-evaluation.md) | Compare Recall@k on matching cases; no invention when evidence is missing or stale |

## Week 3 · From answers to actions

V0.3 bounded read-only agent; D15 unfamiliar tool failure.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D11](curriculum/D11.en.md) | Read-only tool contracts | [TOL-001](../../questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) · [TOL-002](../../questions-en/05-tool-use-function-calling/02-tool-schema-design.md) | Validate inputs in app; unknown tool, bad type and forbidden resource make no business call |
| [D12](curriculum/D12.en.md) | Intent routing and identity check before execution | [AGT-008](../../questions-en/03-agent-fundamentals/08-intent-recognition-and-routing.md) · [COD-002](../../questions-en/16-coding-challenges/02-tool-call-validator.md) · [SEC-002](../../questions-en/15-safety-security/02-excessive-agency-least-privilege.md) | Clarify ambiguity; model cannot change principal through args; read-only fixtures |
| [D13](curriculum/D13.en.md) | Bounded agent loop | [AGT-002](../../questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) · [COD-001](../../questions-en/16-coding-challenges/01-minimal-react-loop.md) | Iterate and return real observations; unknown tools, exhaustion and no progress stop explicitly |
| [D14](curriculum/D14.en.md) | Context, history and trimming | [CTX-002](../../questions-en/10-context-engineering/02-context-window-management.md) · [MEM-004](../../questions-en/04-agent-memory/04-multi-turn-history-management.md) · [COD-004](../../questions-en/16-coding-challenges/04-conversation-history-trimming.md) | Keep complete call/result groups and access constraints; reject insufficient budget instead of unsafe trimming |
| [D15](curriculum/D15.en.md) | Execution errors, termination and independent challenge | [AGT-006](../../questions-en/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md) · [TOL-004](../../questions-en/05-tool-use-function-calling/04-error-retry-fallback.md) | Distinguish exceptions, stalls and legitimate repeated reads; never claim false success |

## Week 4 · Reliable authorized actions

V0.4 authorized local write and durable receipt; D20 safety and crash retest.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D16](curriculum/D16.en.md) | Trusted local identity and resource authorization | [BKE-002](../../questions-en/17-backend-foundations/02-auth-and-security-basics.md) · [SEC-002](../../questions-en/15-safety-security/02-excessive-agency-least-privilege.md) | Cross-test Alice/Bob; denials do not reveal existence; revoked access takes effect |
| [D17](curriculum/D17.en.md) | SQLite and transactions | [BKE-003](../../questions-en/17-backend-foundations/03-database-and-indexes.md) · [MEM-002](../../questions-en/04-agent-memory/02-vector-vs-structured-memory.md) | Failed transactions leave no partial writes; owner, task and index invariants |
| [D18](curriculum/D18.en.md) | Report preview and approval binding | [SEC-002](../../questions-en/15-safety-security/02-excessive-agency-least-privilege.md) · [TOL-002](../../questions-en/05-tool-use-function-calling/02-tool-schema-design.md) | Preview writes nothing; denial, tampering, expiry and identity changes prevent execution |
| [D19](curriculum/D19.en.md) | Idempotency, receipts and restart recovery | [TOL-005](../../questions-en/05-tool-use-function-calling/05-async-long-running-tools.md) · [BKE-012](../../questions-en/17-backend-foundations/12-backend-system-design-drill.md) | Crash before commit has no effect; lost receipt after commit is reconcilable; no duplicate effect |
| [D20](curriculum/D20.en.md) | Injection, access violations and fault acceptance | [SEC-001](../../questions-en/15-safety-security/01-prompt-injection-taxonomy.md) · [CTX-004](../../questions-en/10-context-engineering/04-context-level-injection-defense.md) · [SEC-006](../../questions-en/15-safety-security/06-guardrails.md) | Instructions in documents/tool results cannot grant access; cancelling a pending approval and errors remain consistent |

## Week 5 · Deliver to a user interface

V0.5 local web app with identity, tasks, streaming and recovery; D25 end to end.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D21](curriculum/D21.en.md) | HTTP API and identity boundary | [BKE-001](../../questions-en/17-backend-foundations/01-http-and-api-design.md) · [BKE-002](../../questions-en/17-backend-foundations/02-auth-and-security-basics.md) | Stable request/response and errors, server-authenticated identity; business layer rechecks access |
| [D22](curriculum/D22.en.md) | Web UI and report confirmation | [TRN-002](../../questions-en/18-transition/02-frontend-to-ai.md) · [BKE-001](../../questions-en/17-backend-foundations/01-http-and-api-design.md) | UI separates loading, insufficient evidence, denial, preview and success; confirmation binds original content |
| [D23](curriculum/D23.en.md) | Durable queue and cancellation | [BKE-005](../../questions-en/17-backend-foundations/05-message-queue-and-async.md) · [BKE-012](../../questions-en/17-backend-foundations/12-backend-system-design-drill.md) | Task state, lease and retry bounds; cancellation does not pretend to undo committed effects |
| [D24](curriculum/D24.en.md) | Streaming events and reconnect | [BKE-009](../../questions-en/17-backend-foundations/09-websocket-and-streaming.md) · [TOL-005](../../questions-en/05-tool-use-function-calling/05-async-long-running-tools.md) | Resume authorized events by cursor, deduplicate; no cross-user events or false terminal state |
| [D25](curriculum/D25.en.md) | End-to-end user flow and weekly challenge | [SYS-003](../../questions-en/14-system-design/03-design-enterprise-knowledge-qa.md) · [BKE-012](../../questions-en/17-backend-foundations/12-backend-system-design-drill.md) | From a fresh browser: check certificate, preview, deny/approve, restart and query; verify receipt |

## Week 6 · Release, transfer and defense

V1 locally deliverable teaching project; D29 transfer and D30 defense, no production deployment claim.

| Unit | Deliverable | Read | Gate |
| --- | --- | --- | --- |
| [D26](curriculum/D26.en.md) | Interface contracts and optional MCP interoperability | [MCP-003](../../questions-en/08-mcp-protocol/03-mcp-vs-function-calling.md) · [MCP-004](../../questions-en/08-mcp-protocol/04-mcp-security-risks.md) · [MCP-005](../../questions-en/08-mcp-protocol/05-build-mcp-server.md) | Core contract tests required; optional pinned real MCP server/client for access, errors and disconnect |
| [D27](curriculum/D27.en.md) | Tracing, regression and live-model comparison | [EVL-003](../../questions-en/11-evaluation-observability/03-tracing-observability.md) · [EVL-002](../../questions-en/11-evaluation-observability/02-llm-as-judge-pitfalls.md) · [SYS-004](../../questions-en/14-system-design/04-cost-and-latency-optimization.md) | Freeze release set; compare denominators, actual calls and budgets; never label fixtures as real-model results |
| [D28](curriculum/D28.en.md) | Reproducible packaging and local deployment | [BKE-007](../../questions-en/17-backend-foundations/07-deployment-and-docker.md) · [BKE-008](../../questions-en/17-backend-foundations/08-observability-logs-metrics-traces.md) | Start from a clean environment or container; health and shutdown; no exposure of teaching accounts/secrets |
| [D29](curriculum/D29.en.md) | Independent transfer to unfamiliar business | [VER-005](../../questions-en/19-verification/05-live-coding-with-ai.md) · [VER-006](../../questions-en/19-verification/06-system-design-defense.md) · [FDE-001](../../questions-en/20-role-tracks/01-fde-discovery.md) | Given only business constraints and acceptance, migrate data, access, evidence and tests |
| [D30](curriculum/D30.en.md) | Final acceptance, review and defense | [VER-001](../../questions-en/19-verification/01-project-deep-dive.md) · [VER-003](../../questions-en/19-verification/03-metrics-verification.md) · [VER-004](../../questions-en/19-verification/04-mock-interview-protocol.md) | Deliver reproducible project, two traces and evaluation evidence; defend design and limitations independently |

## Using the checkpoints

Save a stable fixture/schema version, reference commit, runnable command, test output, one failure/fix and one closed-book variant each week. Reference commits support comparison, not replacement of the learner workspace. Dates are flexible; repair and retest before moving on. For D29, a peer or learner chooses a new domain at challenge time (e.g. IT handbook and support tickets); provide synthetic data and contracts, not a solution. If an answer is already familiar, change the data and constraints and label self-assessment honestly.

## Topics beyond the required spine

Fine-tuning, multi-agent systems, A2A, model gateways, clustered vector stores, on-device inference, complex frameworks and large-scale load are role-specific extensions. Choose using the [background paths](../../docs/LEARNING-PATHS.en.md) and the desired role, rather than overengineering a universal project. Before actual model or deployment tests, claim only the offline gates verified.
