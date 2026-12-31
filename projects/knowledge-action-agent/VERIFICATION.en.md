# 11B week-one verification record

[中文](VERIFICATION.md) · [Start week one](START.en.md) · [Pilot contract](PILOT.en.md)

Date: 2026-12-31. Baseline: 11A merge commit `f9812467cbd5d6619604043c50561c59d39ff9ef`.

This is the historical 11B verification record. See [week-two verification](VERIFICATION-W2.en.md) for the later implementation.

## Actual maintainer checks

Ran maintainer acceptance from a clean Linux / Python 3.12.16 checkout. No model credentials or paid external calls. These are observations, not learner success rates.

| Check | Observed result |
| --- | --- |
| Initial starter | D01 intentionally fails as incomplete; a second copy to the nonempty directory is rejected |
| Independent reference checkpoints | D01 through D05 each run from a clean temporary directory; cumulative checks pass |
| Continuous work in one workspace | Maintainer applied each day's implementation; cumulative tests pass and progress file survives; not an independent human pilot |
| D05 full unittest | 24 named test methods pass, including subcases for types, lengths, access configuration and failures |
| W1-01..08 baseline | 8/8 pass, fixture=week1-v0.1, live=not_run |
| Deliberately incorrect evaluator input | Changed expected W1-01 to another valid status; CLI exit 1, 7/8, gate fails; restored values exit 0, 8/8 |
| Optional model adapter | Mocked HTTP exchange tests request body, confirmed rate limits, quota, timeout, refusal, truncation, invalid response and usage; real service not called |
| Platform scope | Linux actually run locally. GitHub CI on three OS with Python 3.11 adds the same checkpoint checks; consult the corresponding commit's CI for results |

Continuous progression exposed a stale Python bytecode edge case when changing a same-length stage source file quickly: the checker could see the old unit after advancement. The implementation now reads a separate plaintext `stage.txt` and repeats D01–D05 in one workspace as regression. This maintainer exercise assembled the reference implementations; it is not evidence of five days of human learning.

## Reproduce

From this directory:

```bash
python course.py verify
python course.py checkpoint D05 ../../../academy-verify-week1
cd ../../../academy-verify-week1
python -m unittest discover -s tests -v
python -m academy_agent evaluate --json
```

Choose another empty directory if a destination is not empty. Use `py -3` on Windows or `python3` on macOS/Linux if appropriate. All code checks use synthetic data; model transports in tests inject fixed responses rather than relying on the network. Example output:

```text
W1-01 PASS
W1-02 PASS
W1-03 PASS
W1-04 PASS
W1-05 PASS
W1-06 PASS
W1-07 PASS
W1-08 PASS
8/8 passed; fixture=week1-v0.1; live=not_run
```

Unknown real usage remains null; simulated results do not supply real token counts or costs. The 8/8 covers eight fixed behaviors, not independent model quality.

## Unverified items and next phase

- Actual models, regional connectivity, provider rate limits and billing, human completion time and delayed learning outcomes are unverified. The optional adapter uses local mock HTTP tests only, not live compatibility or effectiveness claims.
- At the 11B checkpoint, D06–D30 RAG, tools, authorization, persistence, deployment and eight E2E contracts were unimplemented.
- The human-learning feedback gate defined in 11A remains pending. Readers from different backgrounds are welcome to attempt the course independently and submit de-identified failures or learning obstacles; do not submit secrets, personal assessment data or inferred interview records.

Proceed to the D06–D10 retrieval and knowledge-base pilot after the week-one learning flow and three-platform CI are stable.
