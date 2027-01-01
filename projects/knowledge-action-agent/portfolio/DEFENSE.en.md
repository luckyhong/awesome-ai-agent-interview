# Delivery and defense checklist

[中文](DEFENSE.md) · [Week six](../WEEK6.en.md)

Do not score memorized questions. Record actual evidence; mark any missing proof as unverified. The maintainer reference is not independent learner work.

## Five-minute demo

1. 30 sec: problem and why an Agent rather than pure chat.
2. 60 sec: draw your own data flow; explain visibility and active version before retrieval, model proposals and server validation.
3. 90 sec: Alice A, citation and 4/6, preview → confirm → job → receipt; show Bob's refusal.
4. 60 sec: interrupt worker or SSE, recover without increasing report rows; show a failure trace.
5. 60 sec: denominator, failure case, improvement and unknowns; contrast local design with live models, production authentication and distributed transactions.

## Evidence packet

| Artifact | Actual command/link | Result and untested items |
| --- | --- | --- |
| Own source commit, installation and startup | | |
| Development/release fixture SHA and actual report | | |
| Success/refusal traces and row counts | | |
| Interrupt/recovery and authorization counterexample | | |
| D29 independent transfer and unseen variant test | | |
| Live model or MCP/container (if actually run) | | |

## Reviewer competence gates

0 = cannot explain/demo, 1 = completes with hints, 2 = independent and explains tradeoffs. A total score cannot compensate for a safety failure.

| Skill | Question | Score/evidence |
| --- | --- | --- |
| Fundamentals and retrieval | Why reject stale rules and irrelevant documents? | |
| Agent mechanism | Distinguish model proposals from trusted execution; when stop? | |
| Business authorization (critical) | Why can't model or document approve for a user? | |
| Durability (critical) | What happens before/after commit failure, and how prove no duplicate? | |
| Evaluation and operation | Fixed data vs live-model evaluation, and reproduction? | |
| Independent transfer (critical) | Can you design authorization and failure tests for a new domain? | |

Suggested course threshold: each critical gate earns 2, none of the others earns 0, and the unseen variant passes without a tutorial. Revisit failed topics; this is not a hiring cutoff. D+1, D+7, D+21: change an input, rule or fault; record independent time, hint level, outcomes and fix. Real learner trials require informed consent; report only de-identified aggregate results and sample size.
