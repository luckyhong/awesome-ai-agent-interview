# Week five verification record

[简体中文](VERIFICATION-W5.md) · [Week five](WEEK5.en.md)

Subject: local FastAPI, fixed course data, SQLite report queue and browser UI. Business logic from earlier weeks is reused. Maintainer checks use Linux Python 3.12; consult actual PR CI for cross-platform outcomes.

| Check | Acceptance evidence |
| --- | --- |
| Daily/continuous learning | 25 independent reference checkpoints, cumulative D01–D25; additive upgrade in one workspace preserving D20 historical checker, dependency collision and local edits |
| Week-five regression | 19 new named tests, 100 cumulative; W1–W4 remain 8/8, 8/8, 16/16, 16/16 |
| Frozen HTTP behavior | 12/12; deliberate incorrect W5-01 row count gives 11/12, CLI exits 1, restore exits 0 |
| Reliability | Actual child exits 73 before/after commit, rollback on lease expiry inside transaction; three exhausted claims do not starve later tasks |
| Actual Chromium | Desktop 1280px light/mobile 390px dark; check, cancel, preview, approve, submit, worker, SSE, browser reload/recover, Bob denied; actual rows 2/1/1; no horizontal mobile overflow |
| Real published-version migration | D20 made from main release; local file collision prevents copying, clear it and upgrade; learner code/progress hashes unchanged; unfinished D21 fails and implemented D21 passes |
| Real TCP | Uvicorn binds temporary loopback port; client consumes a full SSE frame then disconnects and resumes remaining events; new token after service restart retrieves unchanged receipt without extra report |

Each W5 case uses actual ASGI requests with an independent temporary database. Rows are intents / reports / receipts.

| Case | Observed | Rows |
| --- | --- | --- |
| W5-01 Alice certificate | not_eligible | 0/0/0 |
| W5-02 Bob certificate | eligible | 0/0/0 |
| W5-03 Not authenticated | 401:unauthenticated | 0/0/0 |
| W5-04 Bob inaccessible course | 404:denied | 0/0/0 |
| W5-05 Enqueue without approval | 404:denied | 0/0/0 |
| W5-06 Submit cancelled preview | 409:not_approved | 1/0/0 |
| W5-07 Altered digest | 409:preview_changed | 0/0/0 |
| W5-08 Queue and save | committed | 1/1/1 |
| W5-09 Recreate app and replay | same_receipt | 1/1/1 |
| W5-10 Event cursor resume | resumed | 1/1/1 |
| W5-11 Cancel running job | cancelled | 1/0/0 |
| W5-12 Inaccessible events | 404:denied | 1/0/0 |

The real HTTP reconnect/restart test differs from in-process ASGI tests. The optional Playwright smoke script was actually executed on local headless Chromium (see screenshots in the week entry); the Python CI is not a browser test. Live LLMs, public deployment, actual tenant authentication, external services/effect coordination, power loss and human learning outcomes remain unverified.
