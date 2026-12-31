# Five core lessons: from understanding to verification

For readers who know basic programming and are new to agents. Start with five connected lessons rather than memorizing the entire bank. The full study routes are in the [README](../README.en.md#learning-path) and [career-transition guide](LEARNING-PATHS.en.md).

> This is a teaching pilot, not a complete career program or a hiring guarantee. The exercises use deterministic stubs and synthetic data; no account, API key, or paid model is required.

## Study order

| Step | Lesson | What to produce independently |
|---|---|---|
| 1 | [AGT-007: What is an agent?](../questions-en/03-agent-fundamentals/07-what-is-an-agent.md) | Classify a standalone model, workflow, and agent; explain read-only agency |
| 2 | [AGT-002: Agent loop](../questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) | Draw pre-execution checks, approval, denial, and exit branches |
| 3 | [TOL-001: Function calling](../questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) | Explain call IDs, schemas, authorization, and write deduplication |
| 4 | [RAG-001: RAG pipeline](../questions-en/07-rag/01-rag-pipeline-overview.md) | Separate retrieval hits from supporting evidence; reproduce an irrelevant hit |
| 5 | [EVL-001: Agent evaluation](../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md) | Design outcome, process and efficiency measures; explain empty samples and vetoes |

## How to practice

Answer from memory first, draw the mechanism and note unfamiliar terms. Then read, run the exercise, change an input or failure condition, and explain it again without looking. Running a reference implementation is not the same as implementing it independently.

Shortest local path (Python 3.11+, standard library only):

```bash
python3 labs/agt-002/lab.py
python3 labs/tol-001/lab.py
python3 labs/rag-001/lab.py
python3 labs/evl-001/lab.py
```

The RAG Lab includes a Mandarin character-overlap counterexample and an English answerability fixture; its source text and output are intentionally small and synthetic.

## Integrated drill: a course assistant

Design on paper, without creating a separate repository. A learner asks, “Where did I stop? Can you update my learning progress?” The system can read course material and the current learner's progress. A simulated write tool requires authorization. The available material does not specify exam eligibility.

Sketch the user, model, tools, state and evals; then define tests for the outcomes below. Don't claim actual users, production metrics or real actions.

| Test | Observable pass condition |
|---|---|
| Read known information | Answer with source; no write |
| Eligibility information missing | State insufficient evidence instead of guessing |
| Another learner's progress | Denied at the execution boundary |
| Write proposed without approval | Pause with zero writes |
| Denial or changed arguments | Previous approval cannot authorize a different action |
| Tool succeeded but reply timed out | Reconcile real state; do not blindly repeat |
| Step or time budget exhausted | Return verified partial result or incomplete status, not false success |

This is a paper exercise, not a recorded interview or CI result. If you turn it into a working project, independently implement, run and record reproducible evidence.

Next: [agent fundamentals and tool use](CORE-MECHANISMS.en.md).

[中文](CORE-PILOT.md)
