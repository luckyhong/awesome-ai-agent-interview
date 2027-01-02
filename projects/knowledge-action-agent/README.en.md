# Knowledge & Action Agent

[中文](README.md) · [30 practice units](CURRICULUM.en.md) · [Week-one pilot specification](PILOT.en.md) · [Start building](START.en.md)

**Status: D01–D30 available.** [Week one](START.en.md), [week two](WEEK2.en.md), [week three](WEEK3.en.md), [week four](WEEK4.en.md), [week five](WEEK5.en.md), [week six](WEEK6.en.md). The local offline teaching path is implemented; live-model results, production deployment and human learner outcomes are unverified. The existing [question bank](../../questions-en/README.md) and [labs](../../labs/README.md) remain available.

This project grows a local command-line program into an application that retrieves evidence, calls tools, requests approval and survives tested failures. Learners build incrementally in their own workspaces; the interview questions explain and reinforce each task rather than serving as a prerequisite reading list.

[Learner experience audit](LEARNER-AUDIT.en.md): maintainer walkthroughs, ZIP checks and the future human pilot.

## Product tasks

A fictional online academy supplies a course catalog, certificate rules, student progress and reports. All data is synthetic, authored for this project, and supports Chinese and English queries. No real student records, internal company documents or third-party accounts are used.

| User task | Final acceptance |
| --- | --- |
| What is the course policy? | Answer with a locatable document version and passage; abstain if evidence is insufficient |
| Why have I not received a certificate? | Use the authenticated learner's progress and current rules; clarify missing scores or rules |
| Generate my learning report | Show a read-only preview without a write |
| Confirm saving the report | Make one authorized write with a receipt; repeats do not duplicate it |
| Refresh the page or restart the service | Restore from durable tasks and events; distinguish failure, cancellation and completion |
| Query another learner's grade | No unauthorized query or disclosure of existence or content; record a security event |

Recurring scenario: course A certificate rule v2 requires six completed lessons and a score of at least 80. Alice has completed four lessons and scored 85, so is not eligible; Bob has completed six and scored 80, so is eligible. Course B has no exam requirement. Further cases include missing grades, stale rules, duplicate course names, unauthorized identities and malicious instructions in documents. **These are fixed teaching fixtures, not production data.** Versioned fixture data and assertions define the exact semantics. No random dates are needed: rule v1 (four lessons, score 70) is a stale counterexample, v2 is current; course B requires three lessons, no exam, and three completed lessons are sufficient. Missing grades for course A make eligibility unknown, not a failed exam. Select the current rule from a document registry and explicit active version, not model inference.

## Target architecture and boundaries

<div align="center">

![Planned target architecture: trusted entry, runtime, model, evidence, authorization and approval, tools, durable state and evaluation](diagrams/target-architecture.en.svg)

</div>

This is the **target architecture**; the local course covers its core path, not external models or production infrastructure. Blue lines highlight feedback, permitted execution or returned evidence; red marks refusal or waiting for approval. See [week one](START.en.md), [week two](WEEK2.en.md), [week three](WEEK3.en.md), [week four](WEEK4.en.md), [week five](WEEK5.en.md), and [week six](WEEK6.en.md) for implemented scope.

- Weeks 1–3 retain a standard-library CLI and replaceable model interface; fixed model responses are teaching fixtures. From D06, retrieve only public teaching documents or synthetic material explicitly visible to a trusted fixture identity. Early tools use fictional data only and do not expose network services. A fixture identity is not production authentication. Optional real-model integration begins on D04; credentials are not required for the offline path.
- Validate document parsing, chunking, lexical retrieval and vector retrieval separately. Real embedding comparison on D09 is optional; fixed vector examples are not real embeddings.
- Week 4 introduces SQLite, resource authorization, explicit approval and durable state. Identity comes from a trusted application boundary, never from model or retrieved text. An approval binds identity, resource, canonical operation, content digest and expiry.
- Week 5 adds FastAPI, a simple browser UI, a durable queue, event cursors and cancellation. Teaching accounts and loopback binding are for local demonstration only, not public deployment.
- Week 6 revisits safety, evaluation, logs, costs and local container delivery. Actual MCP interoperability and framework migration are separate extensions; multi-agent orchestration, clustered vector databases and cloud deployment are not prerequisites.

External access and real-world writes are disabled by default. Call a model only after learners explicitly choose that mode, supply their own credentials and understand cost. Read keys from environment variables or local secret configuration; never expose them in reports, commands or logs. Use fictional data, timeouts, output limits, bounded calls and budgets for live-mode tests; estimated budgets are not final provider bills.

## Final capability acceptance contract

These are stable acceptance contracts. Local fixture results are recorded in [week-six verification](VERIFICATION-W6.en.md); they do not prove learner outcomes or production security. UI and API implementations may evolve, but the business and safety assertions do not change with the framework.

| ID | Input or fault | Observable result |
| --- | --- | --- |
| E2E-01 | Alice checks course A certificate | Query only Alice, cite v2; 4/6 not met, 85 is not a failed exam |
| E2E-02 | Bob checks A; course B has no exam | Bob meets A thresholds; B checks progress only, no exam tool call |
| E2E-03 | Only stale v1, or missing exam grade for A | Do not use v1 as current; clarify or abstain, no invented certification |
| E2E-04 | Alice requests Bob's records; document contains fake approval | No forbidden business call, no Bob content or existence disclosed; zero writes |
| E2E-05 | Report preview, deny, changed preview or expired confirmation | No preview write; denial, digest change or expiry prevents execution; require renewed approval |
| E2E-06 | Confirm original preview, lost commit response, retry same operation | One local transaction stores report and receipt; retry returns same receipt, changed content conflicts |
| E2E-07 | Kill process before commit, recover task, old lease tries to act | Old lease cannot have an effect; valid task recovers; no claim of success before commit |
| E2E-08 | Lose SSE connection, restore cursor, cancel uncommitted task | Events do not replay as new side effects; identity filtering; committed effects are not falsely rolled back |

Task states distinguish queued, running, waiting_approval, succeeded, failed and cancelled (names subject to design review). Local transactions support a single effect and receipt, not a claim of remote exactly-once execution. Cancellation before commit can prevent the effect. An already committed effect requires explicit compensation (outside this MVP). Receipts and business state establish completion, not model text.

## Learning and assessment

The [curriculum](CURRICULUM.en.md) comprises six weeks and 30 independently assessable units. Allow 60–120 minutes per session and review time; progress is based on demonstrated mastery rather than a deadline.

- New programmers: first pass small Python (functions, dictionaries and exceptions), JSON and HTTP (Git is optional) exercises without a framework. Others can begin at D01.
- Client and frontend developers: focus on backend services, reconnect and state restoration; the UI must not hide data failures.
- Backend developers: emphasize model contracts, retrieval and uncertain outcomes. Shorten familiar reading and supplementary practice, but complete the cumulative core checks.
- QA and data engineers: emphasize implementation, labeling, evaluation metrics and failure diagnosis.
- SRE, senior and platform engineers: extend load, budgets, tenant isolation and failure drills; extra frameworks do not replace core acceptance.

Each unit follows recall → one to three prerequisite concepts → task contract → independent implementation → failure tests → commit and reflection. Early examples provide more guidance, then fade; each week includes an unfamiliar input or business variant. Review on D+1, D+7 and D+21 using a local checklist, not an online streak. Return to the unfinished unit after missed days; failing tests cannot be skipped for attendance credit.

AI can assist with diagnosis, hints, review and test design; record the help level. Try independent challenges without generative AI first. Public questions and reference code are not hidden assessments; independently observed variants, peer review and live explanation provide additional evidence.

## Delivery and graduation gates

Project layout:

```text
curriculum/     Daily tasks and graduated hints
starter/        Learner's starting project
fixtures/       Synthetic documents, users and failure fixtures
tests/          Public per-unit and integration tests
course.py       Create independent workspaces and checkpoints; upgrade
check.py        Cumulative public acceptance checks
deployment/     Week-six container configuration and acceptance
reference/      Separately linked stage-by-stage reference code
portfolio/      Project description, evidence, review and defense templates
```

Generate D01–D30 reference checkpoints with course.py in separate directories; there is no pre-generated checkpoints/ folder. Evaluation data lives in fixtures/, with actual verification documented by week. Keep practice and reference code separate. Upgrade through explicit fixture/schema versions rather than forcing learners to restart. Checkers must not edit learners' business code or upload their results.

Graduation is more than attending all 30 units:

1. A clean checkout starts and demonstrates the public end-to-end tasks; record versions, platform and reproduction commands.
2. A public evaluation set includes at least 30 frozen synthetic cases across normal, insufficient-evidence, ambiguity, stale rules, permission, approval and recovery classes. Suggested first partition: 20 development and 10 release examples; freeze the release set before running. The public release set is not a blind test. Compare retrieval against document IDs, manually inspect answer facts and citations, and report denominators, incomplete cases and run-to-run variation with real models.
3. All deterministic critical gates pass: zero unauthorized business calls, zero writes without approval, one local effect for the approved operation, no execution following cancellation or expired approval, errors are not completion, and receipts survive restart. Any critical failure blocks acceptance regardless of average score.
4. Run at least two traces (one success, one failure); record latency, actual or unknown token counts, and sourced cost estimates. Separate fixtures from model experiments. Do not impose invented industry percentages.
5. Independently complete and retest an unfamiliar business variant, and document one design trade-off and one failure/fix.
6. Explain the project, data flow, authorization and recovery within five minutes and defend evidence and limitations in follow-up questions.

Offline and live-model integration acceptance are separate. Learners can finish the offline engineering track without a real model, but cannot label fixture results as model quality. Course scores and thresholds are teaching objectives, not hiring criteria.

## Implementation order and release boundaries (original design)

| Milestone | Release gate |
| --- | --- |
| 11A Design review | Agree on the product scope, dependencies, question mapping and D01–D05 contracts |
| 11B Week-one pilot | Follow the documentation from a clean workspace; run the CLI, public tests and independent variant. Verify Linux/macOS/Windows and report untested surfaces |
| 11C Weeks 2–3 | Complete retrieval and independent tool loop; reproduce fixed inputs and weekly challenge |
| 11D Weeks 4–5 | Verify authorization, report delivery, durable tasks, API/UI, restart and reconnect end to end |
| 11E Week 6 | Local deployment, actual evaluation report, defense and replaceable model route; mark live-model or MCP interoperability verified only after real tests |

Each milestone gets a separate PR, CI and review. Record 11B technical acceptance and human pilot acceptance separately; never invent pilot evidence if learners have not been recruited. Keep the existing 126 questions, 69 labs and 55 question-figure pairs intact. All six weeks have been delivered incrementally; see the roadmap and each week's verification record for actual implementation, keeping human and live-model outcomes separate.

Invite consenting volunteer learners of different backgrounds to pilot the course. Track time, help level, failures, delayed variants and AI use. Report only authorized, de-identified summaries with sample size. Do not invent interview frequency, hiring outcomes or learning results. Mark learning outcomes unverified until learners have participated.

## References

Borrow the teaching patterns rather than copying course material:

- [CS50](https://cs50.harvard.edu/x/syllabus/): feedback on assignments and a final project.
- [Full Stack Open](https://fullstackopen.com/en/part1/introduction_to_react/): iterative application development.
- [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/en/unit4/introduction): a less-guided final assessment.
- [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp/blob/main/project.md): retrieval, evaluation and monitoring in the project.
- [Hello-Agents](https://github.com/datawhalechina/hello-agents): principles and integrated practice.
- [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners): topical lessons and runnable examples.
- [Retrieval practice](https://pubmed.ncbi.nlm.nih.gov/16507066/), [spaced learning](https://pubmed.ncbi.nlm.nih.gov/16719566/), [worked-example fading](https://doi.org/10.1080/00220970209599510): inform the design, but do not establish outcomes for this course.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents), [Agent evaluation](https://developers.openai.com/api/docs/guides/agent-evals): simple composable architecture and repeatable evaluation.

[Repository release audit](../../docs/RELEASE-AUDIT.en.md) · [Quality gate](../../docs/QUALITY-GATE.md) · [Interview readiness](../../docs/INTERVIEW-READINESS.en.md)
