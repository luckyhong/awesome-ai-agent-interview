<div align="center">

# Awesome AI Agent Interview

### For software engineers interviewing for AI Agent roles. Few questions. Each one you can actually explain.

[中文](README.md) · [Learning path](#learning-path) · [Question index](#question-index) · [How to use](#how-to-use) · [Interview reports](interviews/README.md) · [China hot questions](interviews/china-hot/README.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/questions-126-blueviolet)
![Categories](https://img.shields.io/badge/categories-20-blue)
![Last Update](https://img.shields.io/badge/last_verified-2026--12--31-green)
<!-- STATS_END -->
![Labs](https://img.shields.io/badge/runnable_labs-66-teal)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Stars](https://img.shields.io/github/stars/luckyhong/awesome-ai-agent-interview?style=flat&color=yellow)

[Architecture map (Chinese)](assets/architecture.svg) · [Core pilot (English)](docs/CORE-PILOT.en.md)

</div>

This is a Chinese-first interview bank, and also a sequence you can study in order. Some readers have spent years on mobile, frontend, or backend. Some are just starting with large models. The first time a term shows up, it gets a one-line explanation.

**Agent** here means: the model does more than answer. It decides the next step — look something up, call a tool, change the plan.  
**RAG** (retrieval-augmented generation) means: find the relevant passages in your own documents, then answer from those passages.  
**MCP** (Model Context Protocol) means: a standard way for an AI app to connect to outside tools and data.

This repo does not promise you will pass. What it does promise: frequent questions have an answer, follow-ups, and a source. When an answer goes stale, a script can flag it.

The bank is bilingual in progress. This page is the English entry: the full learning path, how to read a question, and 99 questions translated in [questions-en/](questions-en/). Translation progress is in [docs/TRANSLATION.md](docs/TRANSLATION.md).

## Contents

- [What is in this repo](#what-is-in-this-repo)
- [Learning path](#learning-path)
- [Question index](#question-index)
- [How to read a question](#how-to-read-a-question)
- [How to use](#how-to-use)
- [Whiteboard diagrams](#whiteboard-diagrams)
- [Interview reports](#interview-reports)
- [How quality is kept](#how-quality-is-kept)
- [Layout](#layout)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

## What is in this repo

| You want | Go here |
|---|---|
| Study in order | [Learning path](#learning-path) below |
| Drill by topic | [Question index](#question-index) |
| Switch from a specific background | [docs/LEARNING-PATHS.en.md](docs/LEARNING-PATHS.en.md) |
| Whiteboard diagrams for hard topics | [assets/diagrams/](assets/diagrams/) |
| Code you can run | [labs/](labs/) |
| Send a real interview report | [interviews/](interviews/) |
| See what China interviews have been asking | [interviews/china-hot/](interviews/china-hot/README.md) (Chinese) |
| Translated flagship questions | [questions-en/](questions-en/) |
| The 2026-12-30 quality review | [docs/ANALYSIS.md](docs/ANALYSIS.md) |

The difference from a "10,000 questions" dump is concrete. The bank is capped around 150. Answers should trace to official docs or papers. Some questions ship a Lab you can run. Every question has a verification date, and a script marks the ones that expired.

## Learning path

New to agents? Start with the [five-lesson bilingual pilot](docs/CORE-PILOT.en.md), with independent practice and free local exercises. Then study [agent fundamentals and tool use (12 questions, 8 labs)](docs/CORE-MECHANISMS.en.md), including decisions, execution and recovery. Both [Agent fundamentals](questions-en/03-agent-fundamentals/README.md) and [Tool use](questions-en/05-tool-use-function-calling/README.md) have complete English chapter indexes. Next, study [knowledge and memory (16 questions, 11 labs)](docs/KNOWLEDGE-MEMORY.en.md), with complete English chapters in [RAG](questions-en/07-rag/README.md), [embeddings](questions-en/12-vector-db-embedding/README.md) and [memory](questions-en/04-agent-memory/README.md). Continue with [agent reliability (17 questions, 12 labs)](docs/RELIABILITY.en.md): complete English chapters on [context](questions-en/10-context-engineering/README.md), [evaluation](questions-en/11-evaluation-observability/README.md) and [safety](questions-en/15-safety-security/README.md). Next, work through [integration: MCP, frameworks and multi-agent systems](docs/INTEGRATION.en.md) (17 questions, 8 topic labs and one capstone), with paths for different backgrounds. Finish this section with [system design and backend engineering](docs/SYSTEM-ENGINEERING.en.md) (18 questions), including real process-exit and durable task recovery. Study [model fundamentals, prompts and alignment](docs/MODEL-ENGINEERING.en.md) (19 questions) alongside the appropriate stage, with numerical and tiered exercises. The full study route follows.

Walk this order. If the previous stage is still fuzzy, do not jump to system design.

### 1. Basics, from zero

Build the intuition first. Do not rush to memorize framework names.

1. [What an AI Agent is](questions-en/03-agent-fundamentals/07-what-is-an-agent.md) — Chinese original: [07-what-is-an-agent.md](questions/03-agent-fundamentals/07-what-is-an-agent.md)
2. [What self-attention is doing](questions-en/01-llm-fundamentals/01-self-attention-mechanism.md)
3. [How tokens are split](questions-en/01-llm-fundamentals/04-tokenization-bpe.md)
4. [Why the context window cannot grow forever](questions-en/01-llm-fundamentals/03-context-window-and-long-text.md) — Chinese original: [03-context-window-and-long-text.md](questions-en/01-llm-fundamentals/03-context-window-and-long-text.md)
5. [Why hallucination happens](questions-en/01-llm-fundamentals/06-hallucination.md) — Chinese original: [06-hallucination.md](questions-en/01-llm-fundamentals/06-hallucination.md)
6. [How temperature and top-p change the output](questions-en/01-llm-fundamentals/02-sampling-parameters.md) — Chinese original: [02-sampling-parameters.md](questions-en/01-llm-fundamentals/02-sampling-parameters.md)

Goal for this stage: when someone says "context", "hallucination", or "sampling", you know what they mean.

### 2. Core mechanisms

These are the mechanisms interviewers drill. Several have whiteboard diagrams. Look at the picture before the paragraph.

1. [Agent Loop](questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) — Chinese original: [02-agent-loop-state-machine.md](questions/03-agent-fundamentals/02-agent-loop-state-machine.md)
2. [ReAct and Plan-and-Execute](questions-en/03-agent-fundamentals/01-react-vs-plan-and-execute.md) — Chinese original: [01-react-vs-plan-and-execute.md](questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)
3. [Function Calling](questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) — Chinese original: [01-function-calling-mechanism.md](questions/05-tool-use-function-calling/01-function-calling-mechanism.md)
4. [The full RAG pipeline](questions-en/07-rag/01-rag-pipeline-overview.md) — Chinese original: [01-rag-pipeline-overview.md](questions/07-rag/01-rag-pipeline-overview.md)
5. [How memory is layered](questions-en/04-agent-memory/01-memory-hierarchy.md) — Chinese original: [01-memory-hierarchy.md](questions/04-agent-memory/01-memory-hierarchy.md)
6. [What MCP is](questions-en/08-mcp-protocol/01-what-is-mcp.md) — Chinese original: [01-what-is-mcp.md](questions-en/08-mcp-protocol/01-what-is-mcp.md)
7. [MCP Host, Client, and Server](questions-en/08-mcp-protocol/02-mcp-architecture.md) — Chinese original: [02-mcp-architecture.md](questions-en/08-mcp-protocol/02-mcp-architecture.md)

Goal for this stage: you can draw the loop, the retrieval path, and a tool call on a whiteboard.

### 3. Engineering practice

This is where things break: too many tools, retrieval misses, context that keeps growing, a cache that never hits.

1. [How to write a tool schema](questions-en/05-tool-use-function-calling/02-tool-schema-design.md) — Chinese original: [02-tool-schema-design.md](questions/05-tool-use-function-calling/02-tool-schema-design.md)
2. [RAG is weak. How do you locate the cause?](questions-en/07-rag/06-rag-troubleshooting.md) — Chinese original: [06-rag-troubleshooting.md](questions/07-rag/06-rag-troubleshooting.md)
3. [How to manage the context window](questions-en/10-context-engineering/02-context-window-management.md) — Chinese original: [02-context-window-management.md](questions/10-context-engineering/02-context-window-management.md)
4. [When Prompt Caching actually saves money](questions-en/10-context-engineering/06-prompt-caching.md) — Chinese original: [06-prompt-caching.md](questions/10-context-engineering/06-prompt-caching.md)
5. [Backend foundations](questions-en/17-backend-foundations/README.md): HTTP, auth, cache, queues, streaming
6. [Coding questions](questions/16-coding-challenges/): write it yourself, then check the answer

Labs live in [labs/](labs/). The gap between "I get it" and "it runs" is one interview.

### 4. System design and harder topics

Put the earlier pieces into a system that can go live.

1. [How to evaluate an Agent](questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md) — Chinese original: [01-how-to-evaluate-agents.md](questions/11-evaluation-observability/01-how-to-evaluate-agents.md)
2. [When multi-agent is worth it](questions-en/06-multi-agent-systems/02-when-to-use-multi-agent.md)
3. [How to defend against prompt injection](questions/15-safety-security/01-prompt-injection-taxonomy.md)
4. [Where Guardrails sit](questions/15-safety-security/06-guardrails.md)
5. [Design a customer-service Agent](questions-en/14-system-design/01-design-customer-service-agent.md)
6. [Design an Agent that can operate a computer](questions-en/14-system-design/06-design-computer-use-agent.md)
7. [How Agent Skills and MCP split the work](questions-en/09-agent-frameworks/06-agent-skills.md)

Role-track questions are in [questions/20-role-tracks/](questions/20-role-tracks/): FDE, on-device, model gateway, inference. Pick the ones that match the job you are interviewing for.

### 5. Mock interviews

Knowing the concept is not enough. It has to survive follow-ups.

1. [Project deep dive](questions/19-verification/01-project-deep-dive.md)
2. [How to verify a metric](questions/19-verification/03-metrics-verification.md)
3. [How to run a mock interview](questions/19-verification/04-mock-interview-protocol.md)
4. [How you use AI coding tools day to day](questions/19-verification/08-ai-coding-tools-daily.md)
5. [How to check code when the interview allows AI](questions/19-verification/05-live-coding-with-ai.md)
6. [How to defend a system design under challenge](questions/19-verification/06-system-design-defense.md)

The drill is plain: have someone ask you down the follow-up chain, record it, and listen for where you stall. If you stall at L3, go back and fill in the project numbers. Do not memorize another definition.

Background changes the catch-up order. iOS, frontend, backend, QA, ops, and data each have a path in [docs/LEARNING-PATHS.en.md](docs/LEARNING-PATHS.en.md).

## Question index

The live index is generated into the Chinese [README](README.md#题库导航). Counts as of this rewrite:

| Category | Questions |
|---|---|
| [LLM fundamentals](questions-en/01-llm-fundamentals/README.md) | 8 |
| [Prompt engineering](questions-en/02-prompt-engineering/README.md) | 6 |
| [Agent fundamentals](questions/03-agent-fundamentals/) | 7 |
| [Agent memory](questions/04-agent-memory/) | 5 |
| [Tool use / Function Calling](questions/05-tool-use-function-calling/) | 5 |
| [Multi-agent systems](questions-en/06-multi-agent-systems/README.md) | 5 |
| [RAG](questions/07-rag/) | 6 |
| [MCP](questions-en/08-mcp-protocol/README.md) | 5 |
| [Agent frameworks](questions-en/09-agent-frameworks/README.md) | 7 |
| [Context engineering](questions/10-context-engineering/) | 6 |
| [Evaluation and observability](questions/11-evaluation-observability/) | 5 |
| [Vector DB and embeddings](questions/12-vector-db-embedding/) | 5 |
| [Fine-tuning and alignment](questions-en/13-fine-tuning-alignment/README.md) | 5 |
| [System design](questions-en/14-system-design/README.md) | 6 |
| [Safety and security](questions/15-safety-security/) | 6 |
| [Coding challenges](questions/16-coding-challenges/) | 5 |
| [Backend foundations](questions-en/17-backend-foundations/README.md) | 12 |
| [Transition](questions/18-transition/) | 8 |
| [Verification](questions/19-verification/) | 8 |
| [Role tracks](questions/20-role-tracks/) | 6 |

Open a category folder to see difficulty and the last verification date. Sixteen categories have complete English chapter indexes; others link to Chinese originals.

## How to read a question

Start with the flagship sample: [How do you evaluate an Agent system?](questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md)

Most questions try to keep these parts:

| Part | What it is for |
|---|---|
| 30-second answer | The version you say out loud in the room |
| Principle diagram | Why it is designed this way. Hard topics get a whiteboard figure |
| Follow-up chain L1 to L3 | Concept, engineering, then "show me the project numbers" |
| Evidence and sources | Which sentence has an official source, and which is the author's judgment |
| Pass criteria | Can you explain it with the book closed |

Not every question has a Lab. If it does, guess a result before you run it.

## How to use

| Where you are | Suggestion |
|---|---|
| Just starting the switch | Walk the learning path from stage 1 to stage 5 |
| Interview next week | Walk the diagrams in stage 2, then the 30-second answers for the role you want. Write the project numbers down first |
| Filling one weak spot | Enter from the question index. If a question has a diagram, look at the diagram first |

The full path is a bit over 120 questions. Getting stage 2 fluent beats bookmarking every category.

## Whiteboard diagrams

Hard topics have whiteboard figures. The PNG is enough to read. The `.excalidraw` file is there if you want to edit. The full list is in [assets/diagrams/README.md](assets/diagrams/README.md).

Start with the stage-2 figures:

- [Agent Loop](assets/diagrams/en/agt-002-agent-loop.png)
- [ReAct vs Plan-and-Execute](assets/diagrams/agt-001-react-vs-plan.png)
- [Function Calling](assets/diagrams/en/tol-001-function-calling.png)
- [RAG pipeline](assets/diagrams/en/rag-001-pipeline.png)
- [Memory layers](assets/diagrams/mem-001-hierarchy.png)
- [MCP architecture](assets/diagrams/mcp-002-architecture.png)

Twenty-seven figures have English editions, including the core-mechanism, knowledge and reliability diagrams. Remaining figures are in Chinese.

## Interview reports

A question you were actually asked is more useful than ten more written questions. How to send one: [interviews/README.md](interviews/README.md). Open an Issue, or drop a file that follows the template into `interviews/reports/`.

A maintainer maps the original question onto an existing item. Only after that mapping does `asked_in_interviews` go up by 1. If nothing matches, the next step is a discussion about a new question. This repo does not publish invented company reports. `reports/` is empty on purpose.

What public China interview notes have been asking lately is indexed in [interviews/china-hot/](interviews/china-hot/README.md). That page is in Chinese. Its author counts come from an external tally and stay separate from `asked_in_interviews`.

## How quality is kept

- Check official docs, papers, and interview reports you can actually verify, then write the question.
- Evidence has three grades: official primary source, real interview report, author's inference. Inference is labeled.
- Every question has `verified_at` and a shelf life. Framework questions expire sooner than principle questions. Scan with [scripts/check_freshness.py](scripts/check_freshness.py).
- The source list is [sources/SOURCES.md](sources/SOURCES.md). Changes go in [CHANGELOG.md](CHANGELOG.md).

## Layout

```
awesome-ai-agent-interview/
├── questions/          questions, in 20 categories
├── questions-en/       flagship questions translated into English
├── interviews/         interview-report intake: template and inbox
├── labs/               small experiments you can run
├── assets/diagrams/    whiteboard figures: PNG + Excalidraw source
├── docs/               design notes, learning paths, analysis
├── scripts/            index, format check, freshness, diagram render
└── sources/            sources we keep watching
```

## Roadmap

Already done: 126 questions, 66 Labs, 51 Chinese whiteboard figures (50 with English editions), an interview-report intake, a China hot-question index, the English README, and 99 translations. Details are in [CHANGELOG.md](CHANGELOG.md).

Still open:

- [ ] Translate the remaining questions. Progress: [docs/TRANSLATION.md](docs/TRANSLATION.md)
- [ ] Interview reports are still empty. Which questions are frequent cannot be filled in by writing more answers

## Contributing

Three kinds of contribution, most useful first: a question you were actually asked (see [interview reports](interviews/README.md)), a stale or wrong answer you spotted, a new question or Lab that follows the template. Steps: [CONTRIBUTING.md](CONTRIBUTING.md).

If this is useful, a Star is enough. It is the signal that the repo is still being maintained.

## License

[MIT](LICENSE). By [luckyhong](https://github.com/luckyhong).
