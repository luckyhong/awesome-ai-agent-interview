# From answering questions to independent interview practice

[中文](INTERVIEW-READINESS.md) · [Learning path](../README.en.md#learning-path)

The final 27 questions turn earlier mechanisms into deliverable, reviewable skills. They are practice material, not an employer's hiring threshold or question list. Choose the target role, complete the shared foundations, and demonstrate transfer to unseen variants.

## Choose an entry by background

| Background | Starting point | Independent evidence |
| --- | --- | --- |
| Beginner / student | Python collections, functions, exceptions and Git; COD-002, 005, 001 then 003/004 | Three independent failure cases; explain tokens, tools, retrieval and state |
| iOS / Android / frontend | [TRN-001](../questions-en/18-transition/01-ios-to-ai.md), [TRN-002](../questions-en/18-transition/02-frontend-to-ai.md); API, auth, queues | Streaming state, reconnect, cancellation, citations, authorization |
| Backend / full stack | [TRN-003](../questions-en/18-transition/03-backend-to-agent.md), COD-001/005, system and eval | Durable tasks, retry receipts, cross-identity and budget checks |
| QA / data | [TRN-004](../questions-en/18-transition/04-qa-to-eval.md), [TRN-006](../questions-en/18-transition/06-data-to-agent.md) | Repeatable evaluation, matched baseline, critical failures, authorized retrieval |
| Ops / SRE | [TRN-005](../questions-en/18-transition/05-sre-to-ai-platform.md), PLT-001/002 | Tenant quotas, overload handling and inference experiment design |
| Senior / FDE | FDE-001/002, VER-001/006; system questions matched to the role | Acceptance, trade-offs, rollback, handoff and fault evidence |

If dictionaries, loops and exceptions are unfamiliar, study those first. Experienced engineers can reproduce exercises in a familiar language. Progress depends on demonstrated skills, not a promised 30- or 90-day transition.

## Coding practice: define the contract before implementing

| Question | Independent task | Critical counterexample |
| --- | --- | --- |
| [COD-001](../questions-en/16-coding-challenges/01-minimal-react-loop.md) | Bounded tool loop | Unknown tool, sanitized errors, exhaustion is not success |
| [COD-002](../questions-en/16-coding-challenges/02-tool-call-validator.md) | Flat argument validation | true ≠ 1; unsupported rules rejected |
| [COD-003](../questions-en/16-coding-challenges/03-minimal-rag-pipeline.md) | Sparse retrieval and abstention | Unrelated query, empty index, missed paraphrase |
| [COD-004](../questions-en/16-coding-challenges/04-conversation-history-trimming.md) | Whole-turn budget | 6 fails, 7 fits; explain extension to tool groups |
| [COD-005](../questions-en/16-coding-challenges/05-llm-api-retry-wrapper.md) | Bounded backoff | Hard quota, insufficient wait budget, lost response after commit |

Write contracts, assertions and predictions before looking at solutions. Compare with the local Lab, record differences, and retest with a different input or failure. Shared Python tests demonstrate particular mechanisms, not real models, distributed operation or production performance.

## 45-minute mock interview

Ask a peer to select a question and hide the answers and implementation. Self-review is useful too, but is not a hiring evaluation. Do not record another person without permission.

| Time | Section | Check |
| --- | --- | --- |
| 0–5 min | [Project introduction](../questions-en/19-verification/01-project-deep-dive.md) | Goal, individual contribution, evidence |
| 5–15 min | Mechanisms | Explain tool use, RAG or state machine; give a counterexample |
| 15–30 min | Coding | Variant from the table; run positive and negative tests, record hints and AI use |
| 30–40 min | [System design](../questions-en/19-verification/06-system-design-defense.md) | Change a constraint; trade-offs, authorization, failures and tests |
| 40–45 min | Feedback | Evidence for each dimension, one remediation and retest condition |

### Practice rubric (not a hiring prediction)

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Concept | Confuses mechanisms | Definition without counterexample | Explains mechanism, counterexample and applicability |
| Implementation | Violates contract | Happy path passes, critical cases missing | Independently implements and tests critical cases |
| Failure boundaries | Slogans or bypasses | Names risks but incomplete handling | Explains and verifies permission/state/failure behavior |
| Evidence | Untested or invented | Some reviewable evidence, incomplete | Version, denominator, reproduction and untested scope clear |

Record each dimension separately: variant, answer, hints, reproduction command, observations and next step. A total is a training record only. Fabricated experience, unauthorized access, duplicate critical writes and deliberate concealment of failures cannot be offset by other high scores.

### Unseen variants

1. **Beginner**: system costs 4 units, mandatory latest turn 5, budget=8. Implement handling and retest at 9.
2. **Application**: the model claims tool success but the service disconnects; reconnect delivers duplicate events. Explain how to verify true completion.
3. **Evaluation/data**: baseline 21/30, candidate 24/30 with one critical unauthorized action. Recompute matched changes and decide release.
4. **Platform/senior**: tenant budget 1200 tokens, two requests estimate 800 simultaneously. Implement reservation and handle unknown usage.
5. **FDE/on-device**: data must stay on-device but a target device lacks model support. Explain degradation and verification of data flow.

Use the relevant question's pass criteria to review. Retest by changing numbers or failure points. Without a peer, keep your own written or recorded response and actual test output, labeled self-review.

## Optional capstone: course-document assistant

Use synthetic course, authorization and progress materials for policy search, progress lookup and ticket previews. A real model is not a prerequisite for the first version.

- Beginner: local CLI, deterministic model stub, citations and evidence-based abstention.
- Engineering: API and identity, durable state, separate reads/writes, streaming replay, cancellation and write approvals.
- Advanced: matched evaluation, model routing, capacity and cost, failure drills and deletion.
- Deliverable: reproduction commands, architecture diagram, two traces, before/after metrics with denominator/environment/version, critical failures and limitations.

A project need not be in production. Distinguish lab, simulation, real integration and production in a resume. Do not disclose unauthorized information. Interview occurrence counts remain zero without reports; submit real experiences through the [interview-report entry](../interviews/README.md) (Chinese contribution guidance).

[Coding challenges](../questions-en/16-coding-challenges/) · [Career transition](../questions-en/18-transition/) · [Interview verification](../questions-en/19-verification/) · [Specialist tracks](../questions-en/20-role-tracks/)
