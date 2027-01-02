# Learner experience audit

[中文](LEARNER-AUDIT.md) · [Start building](START.en.md) · [Course map](CURRICULUM.en.md)

2027-01-02. Baseline: six-week merge `de5187c`. This records maintainer walkthroughs, reproductions and fixes, not human research or interview outcomes. Historical verification records retain their original scope.

## From entry to delivery

| Reader path | Baseline finding | Change and acceptance |
| --- | --- | --- |
| Chinese/English beginner without Git | Home showed clone only; week-one ZIP navigation was vague and D01 asked for a commit | Separate download paths and explain the first failed check; local snapshots work without Git |
| Experienced developer using Git | Course source, learner workspace and reference checkpoints can be confused | Each week links the same upgrade guidance; conflicts preserve source, fixtures and logs |
| Mobile/frontend developer | Role paths were separate from practice; dual-terminal environment and restarts were underspecified | Link D19/D24, clarify virtual environment, shared database, stopping and restarting |
| Backend, QA, data, platform | Historical stage caps differ from the complete starter; D28 started containers before setting 28 | Change only old caps; set the stage before starting; test the exact D28 checkpoint |
| Independent transfer and review | Progress template ended at D25; D29 module location and original D30 workspace were unclear | Cover all 30 rows, preserve old logs, separate migration from academy regression evidence |
| Maintenance | Home roadmap still described an unbuilt end-to-end project; course layout listed absent folders | Correct current scope; keep historical records; live-model and human outcomes remain unverified |

One core course serves different backgrounds. Everyone completes the cumulative checks and chooses additional work from the [role paths](../../docs/LEARNING-PATHS.en.md). Public reference code and public checks are not blind tests.

## Reproducible checks

- `python scripts/verify_course_onboarding.py` from repository root: the maintainer archives the tracked release candidate with Git. Extract into paths containing spaces, then run learner commands without Git on PATH or model keys. Exercise the first Lab, expected starter D01 failure, all 30 log rows, refusal to overwrite; use a D05 reference to upgrade from a separate source snapshot, retain prior work and expose genuine D06 TODOs. The reference exercise is not independent human work.
- `python projects/knowledge-action-agent/course.py verify`: 30 clean reference checkpoints, one continuously upgraded workspace, weekly regressions, deliberate negative cases and progress preservation.
- Manual D01 walkthrough: implement the two functions in a temporary starter, run a Chinese echo, English JSON, blank-input exit 2 and all three public tests. Maintainer exercise, not a blind test.
- Local Linux clean virtual environment without third-party packages passes cumulative D20 checks. A separate environment installs pinned web dependencies, passes `pip check` and cumulative D28 checks. Three-OS CI repeats the course; actual Docker acceptance runs on Linux only.
- Container acceptance starts from D28 rather than D30, restarts and replaces both containers, compares IDs, rejects old tokens, recovers the original receipt and checks actual row counts. Do not claim the added test passed unless CI actually ran it successfully.

## Future human pilot

Fill in evidence only after real participation. Start volunteers from the homepage alone: ideally one developer new to Python and one mobile/frontend developer; include an English reader if feasible. Obtain voluntary consent, and do not collect credentials, real business data or personal details.

Observe the first 20 minutes: find the no-key path, locate Python and the learner workspace, explain the first D01 failure, identify the two TODOs and begin editing. Record language, OS, Git/ZIP, time, actual output, blockers and help level (independent/hint/review/solution viewed). Do not treat the time window as a learner cutoff.

After a week, check whether they can continue in their own workspace and explain one failure independently. Complete-course evidence, D29 independent transfer and D30 defense require separate assessment. Until participants take part mark outcomes unverified; report concrete observations and sample size, not inferred learning gains or hiring rates.
