# Week four verification record

[简体中文](VERIFICATION-W4.md) · [Week four](WEEK4.en.md)

The subject is local report delivery on a synthetic course platform, not a live service. On 2027-01-01 the maintainer ran Python 3.12 on Linux in separate learner directories; consult the actual PR CI runs for cross-platform evidence.

## Reproducible results

| Check | Expected and observed locally |
| --- | --- |
| Daily practice | 20 independent clean reference checkpoints, D01–D20, all cumulative checks pass |
| Continuous practice | One workspace through D01–D20; matching historical D05/D10/D15 checker hashes, collision refusal, additive upgrade, retained progress and unfinished TODO gates |
| Published-version upgrade | Create a D15 learner from the published release, add a local annotation and progress; conflict prevents copying; after removing conflict upgrade preserves original SHA-256; D16 TODO fails, then implementation passes |
| Regression | 81 cumulative named tests (60 prior, 21 new); W1 8/8, W2 8/8, W3 16/16 |
| Week four | 16/16 frozen local gates; deliberately wrong W4-01 report count produces 15/16 and exit 1; restored fixture exits 0 |
| SQLite recovery | Child exits with actual code 73 before and after commit; reopen and inspect rows before recovery; concurrent replay through two connections creates one report and receipt |

`python course.py verify` exercises actual entry points in individual and continuous-upgrade workspaces. `python -m academy_agent.report evaluate` creates an independent temporary database per case. Counts below are intents / reports / receipts (approval metadata / business report / receipt), not production KPIs.

| Frozen case | Outcome | Final rows |
| --- | --- | --- |
| W4-01 Preview | preview | 0 / 0 / 0 |
| W4-02 Execute without approval | denied | 0 / 0 / 0 |
| W4-03 Other subject's task | denied | 1 / 0 / 0 |
| W4-04 Missing task | denied | 1 / 0 / 0 |
| W4-05 Cancelled | not_approved | 1 / 0 / 0 |
| W4-06 Altered digest | preview_changed | 0 / 0 / 0 |
| W4-07 Expiry boundary | expired | 1 / 0 / 0 |
| W4-08 Revoked grant and reinitialization | denied | 1 / 0 / 0 |
| W4-09 Current evidence changes | preview_changed | 1 / 0 / 0 |
| W4-10 Normal write | committed | 1 / 1 / 1 |
| W4-11 Read committed receipt after expiry | same_receipt | 1 / 1 / 1 |
| W4-12 Same task, different digest | conflict | 1 / 1 / 1 |
| W4-13 Child exit before commit and recovery | recovered | 1 / 1 / 1 |
| W4-14 Child exit after commit and recovery | recovered | 1 / 1 / 1 |
| W4-15 Model forges write tool and confirmation | unknown_tool | 0 / 0 / 0 |
| W4-16 Cancel after commitment | already_committed | 1 / 1 / 1 |

Before W4-13 recovery counts are 1/0/0 with approved state; before W4-14 recovery they are 1/1/1 with committed state. Tests do more than read final counts. D20 also checks document and tool-observation injection and asserts no report or receipt rows.

## Not verified

No live model calls, human learner trials, production authentication, cross-tenant file protection, external API effects or machine power loss were tested. Crash probes terminate a child on local SQLite; they do not prove distributed exactly-once semantics. Leases, asynchronous tasks, HTTP/SSE, external coordination and full end-to-end delivery remain later work. Fixed tests are not substitutes for an independent learner defense or security assessment.
