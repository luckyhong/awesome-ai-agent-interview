# Week three · From answering to acting

[中文](WEEK3.md) · [Week two](WEEK2.en.md) · [Roadmap](CURRICULUM.en.md)

Week two can find and quote a current policy. Answering "Can I get a certificate?" also needs the learner's own completion count and exam score. Turn this small task into a bounded agent: the model proposes a next step; the application validates and executes read-only tools, records real observations, and derives a conclusion from the rule.

| Unit | Build today | Experiment |
| --- | --- | --- |
| [D11](curriculum/D11.en.md) | Read-only tool contract | Unknown tools, invalid arguments and wrong resources do not execute |
| [D12](curriculum/D12.en.md) | Intent and task scope | Establish identity and course; model cannot switch identity |
| [D13](curriculum/D13.en.md) | Bounded execution loop | Rule, progress, observations and explicit finish |
| [D14](curriculum/D14.en.md) | Context budget | Retain trusted constraints and complete call/result groups |
| [D15](curriculum/D15.en.md) | Failure and evaluation | Distinguish errors, no progress, valid rereads and exhausted budgets |

The model is a deterministic planner or scripted test double; tools read local synthetic data, while the execution loop is real application code. The learner CLI uses fictional Alice; Bob is only used in controlled tests, and local files are not private from filesystem users. This is not production authentication, evidence of real model tool-use quality, a writable agent or a complete deployment. The application calculates eligibility from observed rule and progress; the model does not invent the result.


<div align="center">

![D15 actual read-only loop: intent, bounded model proposal, scoped tools, observed ledger, terminal result](diagrams/week-three.en.svg)

</div>

## Continue your own workspace

Run `python check.py D10` in your learning directory, confirm it passes, then back up or commit your work. Update the course repository, then run from the course directory:

```bash
python course.py upgrade ../../../my-academy-agent
```

Both Git and ZIP readers can follow the [upgrade instructions](START.en.md#continuing-each-week); point the command at the existing learner workspace.

Substitute your actual learning project. At D10, the upgrade only adds week-three TODOs, fixtures and tests, and updates the unmodified checker. It does not overwrite earlier source or progress.md. Conflicting custom files stop the upgrade. In D11, check the stage limits of your existing cli.py and knowledge.py as instructed. Do not clear your workspace to upgrade.

## Inspect the finished reference

The following is an observation path, not independent work. In the course directory, generate a separate reference:

```bash
python course.py checkpoint D15 ../../../academy-reference-w3
cd ../../../academy-reference-w3
python -m academy_agent.action run "我能拿课程 A 证书吗？"
python -m academy_agent.action run "Can I get the Course B certificate?"
python -m academy_agent.action run "Can I get the Course A certificate?" --tool-budget 1
python -m academy_agent.action evaluate
python check.py D15
```

Alice has completed 4/6 lessons and scored 85 for A; the policy requires six lessons and 80, so she is not eligible. B has no exam requirement, and the new synthetic progress record is 3/3, so she qualifies. Inspect facts for the rule citation and progress observation, and events for executed observations and termination. Results retain verified=false (not verification of real-world facts).

Weekly independent challenge: predict new tool responses, write assertions for an unfamiliar scenario, and explain why the loop stopped while looking at actual state. The [verification record](VERIFICATION-W3.en.md) documents maintainer runs, not learner pass rates.

Next: [Week four](WEEK4.en.md), from read-only evidence to authorized local writes.
