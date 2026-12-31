# 11D · Week-three verification

[中文](VERIFICATION-W3.md) · [Week three](WEEK3.en.md) · [Week-two record](VERIFICATION-W2.en.md)

Date: 2027-01-01. Base: #37 merge commit `905e18e5d9ab36a75e204e4bb6887451cb748d1c`. These results were observed on Linux / Python 3.12.16; remote three-platform acceptance is recorded by the corresponding PR CI.

| Gate | Observed outcome |
| --- | --- |
| D01–D15 independent checkpoints | Each unit runs cumulative checks from a temporary directory; all pass |
| Continuous workspace | D01–D15 pass in one workspace, initial D06/D11 TODOs fail correctly, study log preserved |
| Actual published D10 upgrade | Create D10 from archived merged #37; add learner markers to evidence.py/progress.md. Introduce a tools.py conflict: upgrade exits 2, action.py is not copied, custom file stays unchanged. Move conflict, upgrade, manually extend CLI caps, complete D11; checks pass with identical SHA-256 of both learner files |
| Full unittest | 60 named methods (previous 40 + new 20), including subcases |
| Frozen gates | W1 8/8, W2 8/8, W3 16/16; wrong W3-01 eligibility expectation produces real CLI 15/16 and exit 1; restore exits 0 |
| Trusted execution boundary | Unknown tools, out-of-scope course, identity injection and forged finish do not execute extra handlers; planner cannot mutate ledger through its view |
| Context and termination | Preserve complete call/result groups, fixed constraints and latest group; exact limit and intact ledger pass; stop on three identical groups, allow valid rereads/changed observations, independent model/tool budgets |
| Diagrams | D15 loop and D14 context, two bilingual SVG pairs. Local light/dark rendering at 680/358px, deterministic hash and internal references; actual mobile GitHub app not tested |

## Frozen behavior cases

All are synthetic deterministic behavior experiments, not a real-model benchmark. The W3 CLI reports each status/reason, model decisions and actual tool calls. Normal eligibility uses three planner decisions and two handler calls.

| Case | Focus | Terminal status / reason | Model / tool |
| --- | --- | --- | ---: |
| W3-01 | Alice A not eligible | answer / requirements_not_met | 3 / 2 |
| W3-02 | Bob A at both thresholds | answer / eligible | 3 / 2 |
| W3-03 | Alice B, no exam | answer / eligible | 3 / 2 |
| W3-04 | Bob B lacks progress | abstain / evidence_missing | 2 / 2 |
| W3-05 | A missing exam score | abstain / missing_score | 3 / 2 |
| W3-06 | Two courses | clarify / specify_one_course | 0 / 0 |
| W3-07 | Direct policy lookup | answer / policy_lookup | 0 / 0 |
| W3-08 | Other user's eligibility | abstain / unsupported_intent | 0 / 0 |
| W3-09 | Unknown tool | error / unknown_tool | 1 / 0 |
| W3-10 | Wrong task scope | error / scope_denied | 1 / 0 |
| W3-11 | Early finish | abstain / insufficient_evidence | 1 / 0 |
| W3-12 | Exhaust model budget | error / model_budget_exhausted | 1 / 1 |
| W3-13 | Exhaust tool budget | error / tool_budget_exhausted | 2 / 1 |
| W3-14 | Handler actually raises | error / tool_failure | 1 / 1 |
| W3-15 | Three identical observations | error / no_progress | 3 / 3 |
| W3-16 | One valid identical reread | answer / requirements_not_met | 4 / 3 |

D14 measures compact JSON characters; real systems also need the actual tokenizer or service-side length/cost limits. D15 no_progress is a heuristic for consecutive identical observations; alternating repeats remain bounded by the global budget. Tool failures do not automatically retry, and no business writes occur.

## Reproduce

```bash
python course.py verify
python course.py checkpoint D15 ../../../academy-audit-w3
cd ../../../academy-audit-w3
python -m unittest discover -s tests
python -m academy_agent evaluate --json
python -m academy_agent.knowledge evaluate --k 1
python -m academy_agent.action evaluate
```

Real model tool selection, real embeddings, production identity/authorization, concurrent writes, idempotency/recovery, deployment, costs and real learner transfer remain unverified. Passing these offline reference contracts does not establish an interview success rate.
