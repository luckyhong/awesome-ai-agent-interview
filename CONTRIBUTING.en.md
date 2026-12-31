# Contributing

[中文](CONTRIBUTING.md) · [Question index](README.en.md#question-index)

We welcome corrections, independently reproducible exercises, diagrams and genuine interview reports.

## Edit or add a question

- Keep the stable ID and matching path in `questions/` and `questions-en/`. Both editions must describe the same mechanism, evidence, limitations and Lab.
- Update the hidden metadata's verification date only after checking the content. Preserve the existing evidence category and interview occurrence count unless verified evidence justifies a change.
- State the contract, mechanism, an important counterexample, sources and an independent practice criterion. Use [existing questions](questions-en/) as examples; the original [template](templates/question-template.md) is Chinese.
- Do not invent experience, results, citations or company interview questions. Synthetic exercises must be labeled. Source links should use primary documentation or papers when available.
- For new IDs, register the bilingual pair in [scripts/check_pilot.py](scripts/check_pilot.py). Prefer the existing 20 chapters; discuss new categories before adding them.

## Run before opening a PR

From the repository root using Python 3.11+:

```bash
python scripts/build_index.py
python scripts/validate_format.py
python scripts/check_pilot.py
python scripts/check_release.py
python scripts/test_quality_checks.py
python scripts/run_labs.py --smoke
```

Include generated indexes. For image changes, keep the PNG and editable Excalidraw source in both languages, and document how to reproduce the figure. For lab changes, record the actual checks and limitations in the PR.

## Report real interviews

[English submission instructions](interviews/README.en.md). Reports must be firsthand and permitted to share. External public frequency research is not a substitute for a verified reader report.

## Review expectations

Explain what failed before the change, what evidence now passes and what remains untested. Small scoped fixes are welcome. Do not submit keys, private employer code, customer material or identifying details about other participants.
