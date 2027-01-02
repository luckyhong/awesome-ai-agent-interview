# Week one · From zero to a running Q&A program

[中文](START.md) · [Project design](README.en.md) · [30 units](CURRICULUM.en.md)

**Week one: D01–D05.** Build a local CLI with entirely offline fixtures. D04 offers an optional live model REST adapter. No RAG, business tools or persistent state yet; this is not the completed end-to-end agent.


<div align="center">

![D05 week-one architecture: CLI, application checks, fixture or optional REST model, strict parsing and unverified result](diagrams/week-one.en.svg)

</div>

This is the scope at the end of D05. D01 only echoes; later units add model interfaces, validation and budgets. D05 evaluation is a separate offline command, not something that runs on every question.

## Day 0: prepare the environment

You only need [Python 3.11 or newer](https://www.python.org/downloads/); [Git](https://git-scm.com/) is recommended for tracking your own work. No GPU, model key, paid IDE, Docker or extra Python dependency is needed.

Check in a terminal:

```bash
python --version
```

If python is not found, use `python3` on macOS/Linux or `py -3` on Windows. **Replace every python command below consistently with your interpreter.** On Windows, reopen the terminal after installation and check your PATH; do not mix Python environments.

Git is optional. Run `git --version` only if you plan to clone or record commits.

Try a small function first: accept a string, return a dictionary with its length, serialize with the standard-library json module and reject blank input. Begin D01 once you can write, run and change it. Experienced developers may start directly; otherwise learn functions, dictionaries, exceptions, JSON and terminal navigation without rushing.

## Create your own project

Choose one download method. Open a terminal in a folder you can write to (for example, Documents); quote paths that contain spaces.

**With Git**

```bash
git clone https://github.com/luckyhong/awesome-ai-agent-interview.git
cd awesome-ai-agent-interview/projects/knowledge-action-agent
```

**With ZIP (no Git needed)**

Open the [repository home](https://github.com/luckyhong/awesome-ai-agent-interview), choose Code → Download ZIP on GitHub, and extract it. If your terminal is in the parent of the extracted folder:

```bash
cd awesome-ai-agent-interview-main/projects/knowledge-action-agent
```

If the extracted folder has a different name, use that name. From the course folder containing `course.py`, both routes use the same commands:

```bash
python course.py start ../../../my-academy-agent
cd ../../../my-academy-agent
```

The `my-academy-agent` directory is next to the repository. It contains independent `academy_agent/`, `tests/`, `fixtures/`, `check.py` and a local progress file. The helper refuses a nonempty directory and never overwrites your work. Choose a new destination rather than deleting an existing exercise.

Run in your own directory:

```bash
python check.py D01
```

On the first run, expect `NotImplementedError: D01: ...` and the final `NOT YET: fix the failed checks ...` (exit code 1). These TODOs are intentional, not an installation error. Open `academy_agent/contracts.py` in your learner workspace, implement the two functions using [D01](curriculum/D01.en.md), and recheck until `PASS: public regression checks`.

Optional: use Git to track your own work (configure your local Git name and email before committing):

```bash
git init
git add .
git commit -m "Start week one"
```

You can complete the entire course without Git: save a dated local snapshot or diff of your changes and record actual commands, success/failure output, help level and reviews in `progress.md`. Keep your own evidence separate from the reference. This log stays local by default.

## Continuing each week

Keep the same learner workspace, `my-academy-agent`. Back up or commit after passing the previous week. If the source repository needs updating, Git users can run `git pull --ff-only` in the source repository; ZIP users can extract the new snapshot into a separate folder and enter its `projects/knowledge-action-agent`. From that source course folder run `python course.py upgrade "actual path to your learner workspace"`. Do not practice inside an old course archive or run start on your existing workspace. If the repository and learner workspace still share a parent folder, use the relative path shown in each week. Conflicts are refused; prior source, database and progress remain intact.

If your current `progress.md` stops at D25, append the five blank D26–D30 rows from the [full log template](portfolio/PROGRESS.md) without replacing your records.

## Five units

| Unit | Goal | Your deliverable |
| --- | --- | --- |
| [D01](curriculum/D01.en.md) | CLI entry | Input, echo and error states |
| [D02](curriculum/D02.en.md) | Replaceable model | Fixture interface, success and failure |
| [D03](curriculum/D03.en.md) | Strict parsing | JSON contract and negative cases |
| [D04](curriculum/D04.en.md) | Bounded transport | Budget, retry after confirmed rejection, unknown timeout |
| [D05](curriculum/D05.en.md) | First evaluation | Baseline report, counterexample and independent challenge |

Each day, implement the current TODOs, then update the number in your `academy_agent/stage.txt` as instructed and run the relevant command from `python check.py D01` through D05. Checks rerun earlier tests without editing code. Fix failures before advancing. Do not skip to unit 5 or claim a pass from an empty report.

## Just want to see the result?

The reference is separate from the learning path and **does not count as independent completion**. From the repository's `projects/knowledge-action-agent/` folder:

```bash
python course.py checkpoint D05 ../../../academy-reference
cd ../../../academy-reference
python -m academy_agent ask --json "What is the course A certificate rule?"
python -m academy_agent evaluate
python check.py D05
```

A normal simulated answer has fixture mode, verified=false, attempts=1. Evaluation reports 8/8 fixed acceptance cases, not real model capability. The D04 live option is not needed to finish this week.

Use the same command for each D01–D05 reference checkpoint: substitute the desired unit and choose a different empty destination. Early checkpoints omit later feature modules; they never overwrite your workspace. If you copy reference code, mark that assistance in your log rather than claiming independent authorship.

## Troubleshooting and learning discipline

| Symptom | Check first |
| --- | --- |
| No module named academy_agent | Current directory is your workspace, not the repository root |
| Python/py not found | Version, install path, reopened terminal |
| NOT YET / NotImplementedError | Current TODOs implemented and stage number updated appropriately |
| garbled JSON or Chinese | UTF-8 editor/interpreter; CLI configures UTF-8 output |
| model_error / invalid_response | Stable error category and test assertions; never post raw errors or keys publicly |
| Live model failure | Check authorized model, network, credential and budget; retain an honest failure, not a fake success |

Each day, recall without notes, read the linked questions, implement, test, and record one important failure and fix. Open the first hint before the next one; a reference is not your own work. Use AI to explain, diagnose or review; try the weekly independent challenge without AI first, then record help level.

See [week-one verification](VERIFICATION.en.md). No human learner pilot and no paid API call have been conducted by maintainers. De-identified feedback is welcome, but never submit credentials or personal learning records.

When D05 passes, continue to [week two: retrieval and evidence](WEEK2.en.md) in your own workspace.
