# Agent fundamentals and tool use

[中文](CORE-MECHANISMS.md) · [Study route](../README.en.md#learning-path)

Start with the [five introductory lessons](CORE-PILOT.en.md). These two chapters cover 12 questions around one engineering problem: how does an agent complete a user request safely?

Follow the learning order rather than file numbering. Explain the concept, sketch it, then verify failure cases.

## 1. From input to decisions

| Lesson | What to produce |
|---|---|
| [AGT-007 · What is an agent?](../questions-en/03-agent-fundamentals/07-what-is-an-agent.md) | Examples of a model, workflow and agent |
| [AGT-004 · Workflow vs agent](../questions-en/03-agent-fundamentals/04-agent-vs-workflow.md) | Design choices for reads, diagnosis and notices |
| [AGT-008 · Intent routing](../questions-en/03-agent-fundamentals/08-intent-recognition-and-routing.md) | Multi-intent, unknown and keyword false-positive cases |
| [AGT-001 · ReAct vs planning](../questions-en/03-agent-fundamentals/01-react-vs-plan-and-execute.md) | Dependencies, concurrency and replanning |
| [AGT-002 · Agent loop](../questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) | Read, propose, check, execute, record and exit states |

## 2. From tool requests to reliable outcomes

| Lesson | What to produce |
|---|---|
| [TOL-001 · Function calling](../questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) | Match invocation IDs to arguments and real results |
| [TOL-002 · Tool schema](../questions-en/05-tool-use-function-calling/02-tool-schema-design.md) | Separate read/write tools, syntax, business rules and access |
| [TOL-003 · Tool candidate filtering](../questions-en/05-tool-use-function-calling/03-too-many-tools.md) | Reproduce a missed tool and design an abstention path |
| [TOL-004 · Retry and fallback](../questions-en/05-tool-use-function-calling/04-error-retry-fallback.md) | Calculate wait statistics, explain idempotency and reconciliation |
| [TOL-005 · Long tasks and recovery](../questions-en/05-tool-use-function-calling/05-async-long-running-tools.md) | Reproduce a lost receipt and recover after reopening |

## 3. Exit, correction and evaluation

| Lesson | What to produce |
|---|---|
| [AGT-006 · Loop guards](../questions-en/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md) | Distinguish productive polling, stalls, unknown tools and exhaustion |
| [AGT-003 · Reflexion](../questions-en/03-agent-fundamentals/03-reflexion-self-critique.md) | Distinguish feedback repair, blind retry and misleading feedback |

Eight offline labs accompany the chapters (Python 3.11+, standard library):

```bash
for d in agt-002 agt-003 agt-006 agt-008 tol-001 tol-003 tol-004 tol-005; do
  python3 "labs/$d/lab.py"
  (cd "labs/$d" && python3 test_lab.py)
done
```

Predict the result first, then run the exercise. These logs and data are teaching fixtures, not production agent performance. Continue with [RAG-001](../questions-en/07-rag/01-rag-pipeline-overview.md) and [EVL-001](../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md).

## Integrated interview drill: a course learning report

An online education platform needs to answer “Why can't I access my certificate?” and generate a learning report. The system may read progress, exam results and certificate rules for the current learner. Report generation may take two minutes. Writes require confirmation. Don't assume an exam exists. Design from memory for 20 minutes, then challenge it with these conditions.

| Condition | What your design must observe |
|---|---|
| No exam applies | Skip exam lookup; explain supporting evidence |
| Ambiguous or multiple intents | Clarify or split explicitly; do not silently ignore either intent |
| Model requests another learner | Deny before execution; zero actual calls |
| Repeated unchanged job status | Respect poll intervals and wait budget; return incomplete status |
| Model requests an unknown tool | Bounded structured error recovery; never execute it |
| Report saved, receipt lost | Reconcile by same operation ID; no duplicate effect |
| User denies a write | Return verified read-only information if useful; zero writes |

Produce a whiteboard diagram, state definitions, tool contracts and at least five test cases, including a normal path, two failures and a recovery case. Then give a two-minute interview explanation: why that architecture, what proves success, and how failures stop. Separate observed logs from unimplemented assumptions.

This is a design exercise, not a real interview report or hiring predictor.

Next: [knowledge and memory](KNOWLEDGE-MEMORY.en.md).
