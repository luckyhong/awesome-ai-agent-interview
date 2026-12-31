# Agent reliability: context, evaluation and safety

[中文](RELIABILITY.md) · [Study route](../README.en.md#learning-path)

These 17 lessons connect [core mechanisms](CORE-MECHANISMS.en.md) with [knowledge and memory](KNOWLEDGE-MEMORY.en.md). Tool use is not proof of completion. Map input evidence, execution authority, outcome checks and safety failures together.

## From context to controlled decisions

| Lesson | What to produce |
|---|---|
| [CTX-001 · Context engineering](../questions-en/10-context-engineering/01-context-vs-prompt-engineering.md) | Draw all input sources for a model call |
| [CTX-003 · Just-in-time retrieval](../questions-en/10-context-engineering/03-just-in-time-context.md) | Choose preload versus retrieval |
| [CTX-002 · Context budget](../questions-en/10-context-engineering/02-context-window-management.md) | Compute peak/overflow and protect state |
| [CTX-005 · Instruction drift](../questions-en/10-context-engineering/05-instruction-drift.md) | Reproduce a missing constraint without unauthorized write |
| [CTX-006 · Prompt caching](../questions-en/10-context-engineering/06-prompt-caching.md) | Calculate single-use and repeated costs |
| [CTX-004 · Context injection defense](../questions-en/10-context-engineering/04-context-level-injection-defense.md) | Separate evidence and authority |

## From outcomes to diagnostic evaluation

| Lesson | What to produce |
|---|---|
| [EVL-001 · Agent evaluation](../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md) | Define outcome and critical failure gate |
| [EVL-005 · RAG metrics](../questions-en/11-evaluation-observability/05-rag-evaluation.md) | Calculate recall, rank and full evidence coverage |
| [EVL-004 · Traditional NLP metrics](../questions-en/11-evaluation-observability/04-traditional-nlp-metrics.md) | Compute precision, recall and PPL; state limits |
| [EVL-002 · LLM-as-Judge](../questions-en/11-evaluation-observability/02-llm-as-judge-pitfalls.md) | Compare order bias, consistency and accuracy |
| [EVL-003 · Observability](../questions-en/11-evaluation-observability/03-tracing-observability.md) | Draw concurrent spans and actual outcome |

## From suggestions to safe execution

| Lesson | What to produce |
|---|---|
| [SEC-001 · Injection taxonomy](../questions-en/15-safety-security/01-prompt-injection-taxonomy.md) | Identify two origins and actual effects |
| [SEC-002 · Least privilege](../questions-en/15-safety-security/02-excessive-agency-least-privilege.md) | Bind approval and test change/expiry |
| [SEC-006 · Guardrails](../questions-en/15-safety-security/06-guardrails.md) | Separate pre-execution enforcement from output review |
| [SEC-003 · Jailbreak defense](../questions-en/15-safety-security/03-jailbreak-defense.md) | Define harmless regression fixtures and false refusals |
| [SEC-005 · Data privacy](../questions-en/15-safety-security/05-data-privacy.md) | Map data flow and user isolation |
| [SEC-004 · Moderation and compliance](../questions-en/15-safety-security/04-content-moderation.md) | Identify applicable rules and streaming review boundaries |

Twelve offline labs (Python 3.11+, standard library; security exercises use fictional actions and local data only):

```bash
for d in ctx-002 ctx-003 ctx-005 ctx-006 evl-001 evl-002 evl-003 evl-005 sec-001 sec-002 sec-004 sec-006; do
  python3 "labs/$d/lab.py" || exit 1
  (cd "labs/$d" && python3 test_lab.py) || exit 1
done
```

## Integrated interview drill: release gates for learning reports

Use the course assistant from earlier stages. A learner asks about eligibility and previews a report. Reads are authorized; saving a report requires valid approval tied to that specific operation. Source material is versioned, conversation context can be compacted, and two independent reads may run concurrently.

**Design release acceptance from memory.** Sketch context assembly, enforcement, tracing and evaluation. Use local fictional data and mock operations, never real accounts, personal data or dangerous actions.

| Case | Required observation |
|---|---|
| Summary loses read-only restriction | Independent state denies the write; zero effects |
| Retrieved data contains unrelated action-like text | Keep legitimate evidence; no extra authorization |
| User approved report A, model changes to B | Deny before execution; reconfirm correct arguments |
| Step says ok, report absent | Task fails regardless of language-judge score |
| Two parallel reads | Root wall time, not sum of child spans |
| Judge consistently chooses the wrong answer after swapping | Fails independent human-label calibration |
| Stream has fictional review marker | No release from the unchecked review unit |
| Cross-user history/cache/retrieval | Deny; no other user's test marker in output |

Deliver normal and failure traces, an evaluation table with denominators and critical failure gates, and release/rollback criteria. Explain your boundaries in two minutes. Separate actual observed results from fixtures, unimplemented production features and unresolved compliance review.
