# Week four · Before writing, check whether writing is allowed

[简体中文](WEEK4.md) · [Week three](WEEK3.en.md) · [Course map](CURRICULUM.en.md)

Alice has checked her certificate eligibility and wants to save a learning report. Once the task changes from reading to writing, correctness alone is not enough. Who authorized it? Which exact report was approved? What if the evidence changes, or the client loses the response after the save?

This week connects the read-only agent from the first three weeks to a local report delivery module. Reports come from D13's actual observations. The model has no write tool; the application controls the action path.

| Unit | Build today | Verify yourself |
| --- | --- | --- |
| [D16](curriculum/D16.en.md) | Trusted subject and resource scope | Cross-user requests; inaccessible and nonexistent resources are denied alike |
| [D17](curriculum/D17.en.md) | SQLite, transactions and relational constraints | Rollback on error; reopening never restores revoked access |
| [D18](curriculum/D18.en.md) | Preview and explicit human approval | Zero-write preview; approval binds content, subject, course, task and expiry |
| [D19](curriculum/D19.en.md) | Atomic write, receipt and idempotency | Actual child-process exits; no effect before commit, recover the receipt afterward |
| [D20](curriculum/D20.en.md) | Safety acceptance | Fake approval in documents, observations or model output cannot write; cancellation has a clear boundary |

## Continue your own D15 workspace

Run `python check.py D15` in your learning directory and back up or commit your work. After updating this repository, run from the course directory:

```bash
python course.py upgrade ../../../my-academy-agent
```

Both Git and ZIP readers can follow the [upgrade instructions](START.en.md#continuing-each-week); point the command at the existing learner workspace.

Adjust the path for your workspace. The additive upgrade copies only week-four TODOs, tests and fixtures and updates an unmodified checker. Existing code and progress.md are preserved. In D16, check the stage caps on earlier entry points. Compare conflicting files rather than clearing your workspace. Because old .gitignore files are not rewritten, add `*.sqlite3` and `*.sqlite3-*` locally if missing.

## Observe a reference run first

This is observation, not independent practice. Create a separate empty reference directory (Python 3.11+, no API key).

```bash
python course.py checkpoint D20 ../../../academy-reference-w4
cd ../../../academy-reference-w4
python -m academy_agent.report init
python -m academy_agent.report preview A report-1
```

The output includes a structured report and a 64-character hexadecimal digest. Read it first: Alice completed 4 of 6 lessons and scored 85, but does not yet meet the certificate rule. Once you have reviewed that exact report, replace `DIGEST` below with the full value shown (approval lasts 300 seconds from confirmation).

```bash
python -m academy_agent.report approve A report-1 DIGEST
python -m academy_agent.report execute A report-1 DIGEST
python -m academy_agent.report receipt A report-1 DIGEST
python -m academy_agent.report execute A report-1 DIGEST
python -m academy_agent.report evaluate
python check.py D20
```

Both executions return the same receipt; local `academy-demo.sqlite3` contains one report and one receipt. Alternatively, run `cancel A report-1 DIGEST` before execution; that task cannot execute afterward. Use a new task for a new review.

## Choose one extra exercise after D20

- New developers: explain the four tables, draw three states and reproduce one refusal without hints.
- Mobile or frontend engineers: sketch what the confirmation screen shows and how to recover from a lost response without enabling a second submission.
- Backend engineers: inspect the actual rows after rollback and add a concurrent changed-key case.
- QA, data and platform engineers: extend the fixed failure matrix with an unfamiliar case; record preconditions, row counts and repeatability.

The same core checkpoints apply to everyone; these are extensions, not four separate courses.

## Scope

This is a local SQLite exercise with synthetic Alice/Bob identities. A trusted local caller establishes identity; this is not login or file-system privacy. Anyone who can modify the database or program can bypass the application boundary. The preview writes no database rows; approval writes only intent metadata; the business effect is a structured local report. No email, certificate issuance, external payment or production service is involved. A digest compares content; it is not a signature or identity credential. Idempotency covers one database transaction, not exactly-once external API effects. HTTP, asynchronous tasks, leases, cursor recovery, deployment and the final defense belong to D21–D30.

[Verification record](VERIFICATION-W4.en.md) · Run the refusals and failure cases in your own implementation before reading the reference.

Next: [Week five / D21](WEEK5.en.md).
