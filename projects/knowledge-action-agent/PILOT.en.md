# Week-one pilot · D01–D05

[中文](PILOT.md) · [Project design](README.en.md) · [Curriculum](CURRICULUM.en.md)

**This is the implementation and teaching acceptance contract.** See [start week one](START.en.md) for the starter, daily tasks and commands, and [verification](VERIFICATION.en.md) for actual maintainer results. Learners begin with unfinished code; these interfaces are runnable after completing the corresponding units.

## Weekly goal

Build a local Q&A CLI from an empty Python project; understand model inputs, outputs, structural validation, failures and evaluation. The entire core must work without networking. It has no RAG, tools, accounts or persistence yet, so responses are not verified facts or agent action results.

### Day 0: entry check (outside D01–D05)

Install Python 3.11+ and Git. Be able to enter a directory in the terminal, check versions, run a script and locate an error; independently implement a function accepting a string and returning a dictionary, serialize JSON, handle invalid input and commit code. If any step is difficult, complete a short preparatory exercise first; installation, English and payment should not block the course.

11B must include macOS/Linux `python3`, Windows `py -3`, wrong-directory and PATH help. Use standard-library `unittest`, portable paths and UTF-8. No GPU, container, cloud account, package manager or paid IDE is required. Virtual environments are optional; configure and pin external SDKs only in the optional integration track.

## Shared five-day interfaces and boundaries

Local commands after the corresponding unit:

```text
python -m academy_agent ask "What is the course A certificate rule?"
python -m academy_agent ask --json "What is the course A certificate rule?"
python -m unittest discover -s tests
```

After D01, CLI and test entry points remain compatible; D02–D05 expand internal modules. Human-readable output labels fixture/live mode and unverified content; JSON is a single object for testing. Exit codes: 0 for answer, clarification or abstention; 2 for invalid input/usage; 1 for configuration, model or system error. Errors do not expose credentials, raw upstream error bodies or stacks; debug logging uses allowlisted fields.

D01 echoes input (`echo`), not a model answer. From D02, the application emits a unified Result:

| Field | Contract |
| --- | --- |
| `status` | `answer`, `clarify`, `abstain` or `error`; D01 permits `echo` |
| `message` | Nonempty display text, at most 500 characters (including bounded error text) |
| `mode` | `fixture` or `live`; fixture by default |
| `verified` | Always JSON false this week; not model-controlled |
| `attempts` | Actual call attempts; fixture attempts are counted in their own mode; 0 can mean rejection before execution |
| `error_code` | Null for nonerrors; stable category for errors |
| `usage` | Trusted provider-reported usage or null; no invented real tokens for fixtures |

Internally, the model interface receives Question (nonempty string, maximum 500 characters) and controlled configuration and returns a raw string or typed error; D03 defines strict parsing. The application generates mode, verified, attempts, error_code and usage independently; the model may return only `kind` (answer/clarify/abstain) and `text`. No tools or authority are exposed to the model.

### D01 · Get the program running

- Recall: how do a function, CLI and remote API differ?
- Read: [AGT-007](../../questions-en/03-agent-fundamentals/07-what-is-an-agent.md) and the interface sections of [BKE-001](../../questions-en/17-backend-foundations/01-http-and-api-design.md).
- Implement: a minimal package, entry point, input validation and output rendering. Normal path echoes the question, explicitly indicating that no model ran. Accept nonempty Unicode; reject empty, whitespace-only and over-500-character input; show usage on unknown commands.
- Gates: P01-01 Chinese/English echo; P01-02 whitespace, 501 characters and unknown commands exit 2; P01-03 parseable `--json` with no fake answer. 500 characters pass.
- Hints: run a single function, separate input, business call and output, then view the optional reference structure.
- Evidence: one actual CLI command/output, one failure output and your Git commit. Explain without notes why this is not an agent yet.

### D02 · Put models behind an interface

- Recall: why should switching models not change the CLI?
- Read: [LLM-002](../../questions-en/01-llm-fundamentals/02-sampling-parameters.md), [PRM-002](../../questions-en/02-prompt-engineering/02-few-shot-vs-zero-shot.md).
- Implement: separate the model interface and fixture implementation. Preset inputs and fixed responses make tests repeatable; known course questions return explicitly simulated text; unknown intent clarifies or abstains. Swap another fixture implementation without changing the CLI. A simulated failure returns a typed error, not false success.
- Gates: P02-01 two implementations produce distinct outputs through the same interface; P02-02 default fixtures make zero network calls; P02-03 injected failure yields error, verified=false; P02-04 observed attempts match, with no duplicate call.
- Hints: interface inputs/outputs, inject an implementation in a constructor, then show an example.
- Evidence: results from two implementations, one failure and an explanation of what a fixed response proves and cannot prove.

### D03 · Do not trust the model's output format

- Recall: does valid JSON mean the answer is factually correct?
- Read: [PRM-003](../../questions-en/02-prompt-engineering/03-structured-output.md), [LLM-006](../../questions-en/01-llm-fundamentals/06-hallucination.md).
- Implement: model response is one JSON object containing only kind/text; kind is answer, clarify or abstain, text is a nonblank string of 1–500 characters. Reject duplicate keys, additional fields, NaN/Infinity, invalid types, arrays, truncation and UTF-8 responses over 4 KiB. Map failures to error/invalid_response; never execute or silently correct model instructions.
- Gates: P03-01 valid object maps to Result; P03-02 missing/extra fields, invalid types, duplicate keys, nonfinite numbers or truncation rejected; P03-03 test 500-character boundary, oversized byte response and blank text; P03-04 structural validity leaves verified=false.
- Hints: enumerate contract, write negative tests, choose strict parsing, then inspect the reference.
- Evidence: at least three distinct failure outputs; explain format validation versus fact verification.

### D04 · Handle network failure at the model interface

- Recall: if submission times out, do you know whether it ran or was charged?
- Read: [COD-005](../../questions-en/16-coding-challenges/05-llm-api-retry-wrapper.md), [TOL-004](../../questions-en/05-tool-use-function-calling/04-error-retry-fallback.md); optional [COD-005 lab](../../labs/cod-005/lab.py) for budgets.
- Core: injectable transport, explicit timeout and attempt counter. Offline by default; fixtures and simulated transport share the interface. Teaching config permits at most two transport attempts per user request (initial + one retry), considering retry only for a known, explicitly rejected, retryable rate-limit response within budget. Unknown submission timeout is not automatically retried; report unknown execution and charge. A zero budget rejects the initial call. Tests inject a clock/wait function, never real sleeps.
- Optional live: once the learner explicitly enables it, supplies their own environment-variable credential and accepts possible costs, integrate one provider with a pinned version. Send fictional inputs, specify model ID, timeout and maximum output, report actual attempts and available usage. Distinguish not run, missing credentials, unreachable network and unknown response. Never silently fall back to fixture and claim live success.
- Gates: P04-01 successful response; P04-02 confirmed rejected rate limit then a successful retry, attempts=2; P04-03 unknown timeout is not retried, usage=null; P04-04 zero budget, missing config or exhausted budget prevents extra calls; P04-05 fixture/simulated transport never calls network and logs contain no credentials. Actual live acceptance is separately pass/fail/not run.
- Evidence: retry sequence, error exit and budget records; explain without notes why a hard attempt cap cannot guarantee final cost.

### D05 · Initial evaluation and independent challenge

- Recall: what does one successful answer prove?
- Read: [EVL-001](../../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md), [PRM-006](../../questions-en/02-prompt-engineering/06-prompt-iteration-workflow.md).
- Implement: a local evaluator for fixed inputs, expected states and assertions; emit per-case PASS/FAIL, denominator, mode and fixture version. Any critical assertion fails the gate. Predict, run and record differences.
- Independent challenge: a peer supplies one new business input, one failure condition and acceptance criteria when the challenge starts, e.g. a changed input limit and ambiguous query requiring clarification. First 20 minutes without reference or generative AI; then request help if needed and record help level. Without a peer, randomly select an unused data combination and label the result self-assessed; public examples are not blind tests.
- Evidence: eight baseline cases, all previous regressions, closed-book variant, one-minute explanation and untested surfaces. Repair failures before proceeding; attendance is not a pass.

## Frozen week-one evaluation contract v0.1

| ID | Input or transport fixture | Expected |
| --- | --- | --- |
| W1-01 | Known course query → valid answer | answer, verified=false, fixture |
| W1-02 | Ambiguous course name → valid clarify | clarify, verified=false |
| W1-03 | Unmatched topic → valid abstain | abstain, verified=false |
| W1-04 | Truncated JSON | error/invalid_response, no raw upstream fragment |
| W1-05 | Duplicate kind field | error/invalid_response |
| W1-06 | Unknown submission timeout | error/timeout_unknown, attempts=1, usage=null |
| W1-07 | Confirmed rejected rate limit → valid answer | answer, attempts=2, within budget |
| W1-08 | Initial request budget zero | error/budget_exhausted, attempts=0 |

All are synthetic fixed behaviors. W1-01..08 are separate from finer D01–D04 tests, not complete coverage. All field contracts and critical assertions pass; denominator is 8, and skipped live-mode cases do not count as passes. New-model free text need not match fixtures verbatim; verify facts, behavior and run evidence separately.

## Learner progress and maintainer release criteria

Local, non-uploaded daily record: unit ID, checkpoint version, Git commit, test pass/fail count, time, blocker, one closed-book explanation, next review date, help level (independent / hint / review / solution viewed). Never store API keys or personal data. Review on D+1, D+7 and D+21 with new questions or variants rather than only reading old notes.

11B review checklist:

- Each daily page has a landing point, prerequisites, task contract, graduated hints, explicit failure outcomes and reflection. Keep final solutions separate.
- Starter runs from a clean local directory; intentionally incomplete exercises clearly signal required work. CI passes all reference checks and verifies that the starter does not pretend to be completed.
- Provide stage reference checkpoints for comparison or recovery, label code not authored by the learner, and do not require overwriting learner work.
- Positive/negative assertions and eval reports match the contract, with matching bilingual use cases, test IDs and commands. Run on Linux, macOS and Windows; verify links and no-network defaults.
- Revise based on feedback from at least one novice following from scratch and one experienced learner doing a variant; if not yet recruited, mark unverified and do not invent completion times or learning outcomes.
- Pass week-one acceptance before writing D06–D10; do not publish the entire 30-unit answer key in one batch.
