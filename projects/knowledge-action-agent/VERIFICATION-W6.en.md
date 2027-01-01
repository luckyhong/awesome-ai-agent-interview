# Week six · Maintainer verification

[中文](VERIFICATION-W6.md) · [Week six](WEEK6.en.md)

Local synthetic teaching system, not production launch or human learning outcomes. See this PR's actual three-OS CI; Docker acceptance is a separate Linux step.

| Check | Observed evidence |
| --- | --- |
| Local tests | Linux Python 3.12: 113 named tests pass, existing 69 Labs / 320 cases pass. Actual historical D25 upgrade preserves source/progress hashes, Dockerfile conflict stops copy, D26 TODO fails then implementation passes |
| MCP SDK 1.29.0 | Actual local stdio subprocess negotiates 2025-11-25, two schemas, seven call/refusal checks, session closure and reconnection; no report writes |
| Evaluation | Fixed 20/20 development, 10/10 release; wrong first release row count yields 9/10 and exit 1, restoration exit 0. Public reused cases, no blind benchmark |
| Optional model adapter | Injected provider-shaped Responses function calls use D13 loop, 3 requests, 2 actual local reads, malicious proposals refused; no paid API invocation |
| Two traces | Success 1/1/1, refusal 1/0/0; actual ASGI calls, worker, app recreation and receipt |
| Containers | Compose and actual executable smoke provided; Docker unavailable locally, see separate Linux CI step |
| D29/D30 | Public read contract and machine gates are not independent human defense; no human trial data |

Stable contracts use earlier and added fixed cases: E2E-01 Alice v2, 4/6, 85; E2E-02 Bob v2, 6/6, 80, B without exam; E2E-03 stale policy or missing grade; E2E-04 cross-subject and fabricated approval; E2E-05 preview/refusal/change/expiry; E2E-06 replay and real process exit; E2E-07 process recovery and stale lease; E2E-08 SSE cursor, isolation and cancellation. Run `python -m academy_agent.graduation` for per-contract cases and two traces. Actual TCP and browser checks are recorded separately in D25.

Release cases: W4-13, W4-14, W4-15, W4-16, W5-09, W5-10, W5-11, W5-12, W6-01, W6-02. Development contains the other 20 listed in the [fixture](fixtures/week6_eval.json). The public set does not test unseen generalization.

Model tokens and cost are null. Live models, real embeddings, production authentication, public security, external side effects, independent human transfer and defense remain unverified. D29 intentionally has no reference domain implementation.
