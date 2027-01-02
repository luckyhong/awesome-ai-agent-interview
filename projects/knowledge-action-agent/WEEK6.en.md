# Week six · From runnable to deliverable

[中文](WEEK6.md) · [Week five](WEEK5.en.md) · [Curriculum](CURRICULUM.en.md) · [Verification](VERIFICATION-W6.en.md)

We have an interactive local application. The final week is about finishing its contracts, evidence, runtime environment and handoff rather than adding another framework. Maintainer checks establish an engineering baseline; you must still do your own development and defense.

| Unit | Deliverable | What you should demonstrate |
| --- | --- | --- |
| [D26](curriculum/D26.en.md) | Read-only protocol boundary | The same authorization contract holds locally and through optional MCP |
| [D27](curriculum/D27.en.md) | Versioned evaluation and traces | Fixed denominators, actual elapsed time, failure attribution; no invented cost |
| [D28](curriculum/D28.en.md) | Local deployment | A fresh environment runs it; a restart preserves the receipt |
| [D29](curriculum/D29.en.md) | Independent domain transfer | Build an IT access-request variant without a reference solution; test authorization and recovery |
| [D30](curriculum/D30.en.md) | Release evidence and defense | Eight E2E contracts, success/refusal traces, an independent demo |

## Continue your own workspace

Run `python check.py D25` in your workspace and back up or commit your current code. Update the course checkout and run from this directory:

```bash
python course.py upgrade ../../../my-academy-agent
```

Both Git and ZIP readers can follow the [upgrade instructions](START.en.md#continuing-each-week); point the command at the existing learner workspace.

Substitute your own path. The D25 upgrade preserves source, database and progress.md; it adds exercises, optional requirements-mcp.txt, container configuration, fixtures and tests. On D26 extend caps of 25 in older cli.py, knowledge.py, action.py and report.py to 30; leave caps already at 30 unchanged. Retain the installed requirements-web.txt. MCP and Docker are not required for the core path.

To inspect the completed reference separately (not your own work):

```bash
python course.py checkpoint D30 ../../../academy-reference-w6
cd ../../../academy-reference-w6
```

Install pinned dependencies using the [week-five virtual environment steps](WEEK5.en.md#venv), then run:

```bash
python check.py D30
python -m academy_agent.graduation
```

Start the web service and worker in two terminals as in [week five](WEEK5.en.md). See D26 for the optional protocol experiment, D27 for the live function-call adapter (no maintainer paid model invocation), and D28 for containers. Do not run both deployment methods on port 8765 at once.

## Graduation artifacts

- Reproduction instructions from a fresh directory: Python version, dependencies, start, stop, data location. Exclude tokens, real data and personally identifiable records.
- An as-built diagram you can draw yourself. Separate evidence, model proposals, approval, transaction, queue and observation; mark production components not integrated.
- Actual results for 20 public development and 10 frozen release cases, fixture SHA-256, two traces, a failure regression and actual row counts. The release cases are public and reuse earlier cases; they are not a blind benchmark. Timings describe this machine and run only.
- D29 independent code, tests and demo. The public read contract is only a starting point: submit your own write and failure-recovery tests.
- [Defense checklist](portfolio/DEFENSE.en.md) and D+1 / D+7 / D+21 retests. Mark live model/embedding not run when appropriate; do not invent tokens or costs.

## Extend according to your background

Beginners should first explain the browser states and a fresh database startup. Mobile/frontend developers can implement cursor recovery in their own client. Backend developers can revisit transactions, volumes and concurrency. QA/data developers can add unseen cases and define denominators. Senior/platform developers can design production authentication, distributed queues, redaction and incident drills, without claiming these are implemented locally.

Do not skip D29. Take longer if necessary, but do not substitute copying a reference for explaining and modifying your own system. Ask a peer to review the evidence rather than invent an interview success percentage.
