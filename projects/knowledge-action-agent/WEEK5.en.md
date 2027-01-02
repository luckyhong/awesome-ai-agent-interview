# Week five · Give the agent a real user interface

[简体中文](WEEK5.md) · [Week four](WEEK4.en.md) · [Course map](CURRICULUM.en.md)

Week four can save a report from the command line. But a user should not memorize a long digest or keep a connection open forever. This week connects the same agent to FastAPI and a browser without rewriting evidence, tools, approval or transactions.

| Unit | Build today | Verify |
| --- | --- | --- |
| [D21](curriculum/D21.en.md) | HTTP and local fixture identity | Server token determines identity; distinguish bad requests, missing access and missing evidence |
| [D22](curriculum/D22.en.md) | UI, evidence and explicit approval | Show exact preview; require confirmation; changing task clears confirmation |
| [D23](curriculum/D23.en.md) | Durable queue, leases and cancellation | Recover a stopped worker; fence expired workers; bound attempts |
| [D24](curriculum/D24.en.md) | SSE task events and reconnect | Replay by subject, task and cursor; distinguish a terminal state from a lost connection |
| [D25](curriculum/D25.en.md) | End-to-end acceptance | Real HTTP connection, disconnect, restart, receipt recovery, cross-user refusal and frozen gates |

## Continue your workspace

Run `python check.py D20` and back up or commit your changes. Update the repository and run from this course directory:

```bash
python course.py upgrade ../../../my-academy-agent
```

Both Git and ZIP readers can follow the [upgrade instructions](START.en.md#continuing-each-week); point the command at the existing learner workspace.

Adjust the path. This adds only new exercises, fixtures, tests, requirements-web.txt and an update to an unmodified checker. Code, progress and database remain intact. D21 introduces third-party Python packages; earlier weeks remain package-free. Return to the learner workspace containing requirements-web.txt. Create an isolated environment instead of installing dependencies into system Python.

<a name="venv"></a>

### Create a Python virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-web.txt
```

Windows PowerShell (no execution policy changes needed):

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-web.txt
```

Check Python and the installation location: `python -m pip --version` (use the virtual environment interpreter above on Windows). Use that same environment for every later `python` command; in PowerShell, replace `python` with `.\.venv\Scripts\python.exe` if not activating. In a new terminal, enter the same workspace and activate or specify the interpreter. If installation fails, keep the error and check Python/network access; do not change pinned dependencies at random.

Pinned dependencies are a reproducible classroom baseline, not a claim of newest versions. Official references: [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/) · [Streaming responses](https://fastapi.tiangolo.com/advanced/stream-data/) · [SQLite transactions](https://www.sqlite.org/lang_transaction.html).

## Observe the complete reference application

Create a separate reference directory (not independent implementation):

```bash
python course.py checkpoint D25 ../../../academy-reference-w5
cd ../../../academy-reference-w5
```

Follow the [virtual environment steps](#venv) in the reference workspace, then start the server:

```bash
python -m academy_agent.serve
```

The server listens only on `127.0.0.1:8765` and prints two ephemeral fixture tokens per startup. Open [http://127.0.0.1:8765](http://127.0.0.1:8765) on the same computer, paste Alice's token and Connect. In a second terminal, same workspace and virtual environment, run:

```bash
python -m academy_agent.worker
```

Both processes default to academy-web.sqlite3 in the workspace. If you use a custom `--db`, specify the same file in both. Select A and Check to see v2 and 4/6 progress. Preview the exact report, Approve its digest, and Submit to enqueue the task. Observe queued → running → succeeded, the receipt and event IDs. Copy the task ID; reload and reconnect (use a new token after server restart), enter the same ID, then Recover. The same receipt returns without another report. Alternatively stop the worker, submit then cancel, restart the worker and check that no report is added.

```bash
python -m academy_agent.web_eval
python check.py D25
```

Try both subjects on a fresh database. Bob attempting Alice's task ID must get the same denial as a missing task, not her events or receipt.

<details>
<summary>Actual reference screenshots (desktop preview and mobile restored receipt)</summary>

Synthetic report only; the disposable task and digest are not credentials.

![Desktop report preview](screenshots/report-preview-desktop.png)

<img src="screenshots/report-receipt-mobile.png" width="320" alt="Mobile dark-mode restored receipt and durable task events">

</details>

When finished, press Ctrl+C in each terminal to stop the API and worker. Restart the relevant processes after changing code or the stage number for the next unit. If the port is busy, check whether a previous lesson's service is still running.

## Choose an extra exercise

- New developers: manually complete one success and refusal in the browser, then sketch four states.
- Mobile/frontend: implement an equivalent native client with session, confirmation, request generation and SSE cursor recovery; a success notification must not stand in for a committed receipt.
- Backend: race two workers, expire a lease, cancel and restart, then inspect actual table rows.
- QA/data/platform: design an unfamiliar fault matrix, recording request, event, effect and receipt separately.

## Scope

Random local tokens identify synthetic Alice/Bob; this is not production login, TLS or tenant-safe local files. The browser holds its token in memory, not persistent storage. No public server, real model, payment or external write. SSE streams SQLite task events, not model tokens; it does not hold a business transaction open. Ten-second leases and three claims suit small local tasks, not a distributed queue. Continue to [week six](WEEK6.en.md) for MCP, observability, container delivery, unfamiliar requirements and the defense.

[Verification record](VERIFICATION-W5.en.md)
