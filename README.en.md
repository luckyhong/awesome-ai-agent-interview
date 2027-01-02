# Awesome AI Agent Interview

An open-source study guide and interview question bank for AI agent engineers. Topics include LLMs, agent architecture, tool use, RAG, evaluation, security and system design.

[中文](README.md) · [Quick start](#quick-start) · [Learning path](#learning-path) · [Question index](#question-index) · [Contributing](CONTRIBUTING.en.md)

[![CI (main)](https://github.com/luckyhong/awesome-ai-agent-interview/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/luckyhong/awesome-ai-agent-interview/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

<!-- STATS_START -->
**126 questions** · 20 chapters · 69 labs · 55 bilingual diagrams
<!-- STATS_END -->

Each question includes a short answer, explanation, follow-ups, sources and a practice criterion. Selected topics have Python exercises that run without a GPU or model API key.

<a name="how-to-use"></a>

<a name="what-is-in-this-repo"></a>

## Quick start

- **New to agents?** Work through the [five introductory questions](docs/CORE-PILOT.en.md).
- **Already a developer?** Choose a [path for your background](docs/LEARNING-PATHS.en.md).
- **Interviewing soon?** Try the [independent coding exercises and mock interviews](docs/INTERVIEW-READINESS.en.md).
- **Build from scratch?** Start [week-one practice](projects/knowledge-action-agent/START.en.md), then [week two](projects/knowledge-action-agent/WEEK2.en.md), then [week three](projects/knowledge-action-agent/WEEK3.en.md), then [week four](projects/knowledge-action-agent/WEEK4.en.md), then [week five](projects/knowledge-action-agent/WEEK5.en.md), then [week six](projects/knowledge-action-agent/WEEK6.en.md) (D01–D30 local practice).

Want a short Lab before starting the course? Install Python 3.11 or later. Clone if you have Git; otherwise choose Code → Download ZIP on this page, extract it, open a terminal in `awesome-ai-agent-interview-main` (the folder containing `scripts/` and `labs/`), and run only the last command.

```bash
git clone https://github.com/luckyhong/awesome-ai-agent-interview.git
cd awesome-ai-agent-interview
python3 scripts/run_labs.py agt-002 --smoke
```

On Windows, use `py -3` in place of `python3`. This exercise demonstrates an agent that pauses for approval and resumes or handles denial. Predict the outcome, then run the code. [Lab setup and exercises](labs/README.md#english)

## How an agent works

<div align="center">

![Agent runtime: organize state and evidence, call the model, validate and authorize tool requests, and feed the observed tool result back.](assets/agent-runtime.en.svg)

</div>

The model proposes tool calls; the application controls execution. Retrieved material and tool responses are inputs to verify, not grants of authority. Pause for confirmation when required; do not execute a denied request. [Agent loop](questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) · [Tool calling](questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) · [Security boundaries](questions-en/15-safety-security/02-excessive-agency-least-privilege.md)

## Learning path

1. [Models and prompts](docs/MODEL-ENGINEERING.en.md): tokens, sampling, context and structured outputs; quantization and fine-tuning as needed.
2. [Agent fundamentals and tool use](docs/CORE-MECHANISMS.en.md): decision loops, tool contracts, stopping and error recovery.
3. [Retrieval and memory](docs/KNOWLEDGE-MEMORY.en.md): search, reranking, citations, state and versioned knowledge.
4. [Context, evaluation and security](docs/RELIABILITY.en.md): task evaluations, tracing, permissions and failure handling.
5. [MCP, frameworks and multi-agent systems](docs/INTEGRATION.en.md): protocols, orchestration and integration.
6. [Backend engineering and system design](docs/SYSTEM-ENGINEERING.en.md): APIs, queues, streaming, durable tasks and architecture trade-offs.
7. [Interview practice and specialist tracks](docs/INTERVIEW-READINESS.en.md): independent coding, project reviews and mock interviews.

Adapt the order to your [target role](docs/LEARNING-PATHS.en.md). Study fine-tuning, inference infrastructure and on-device deployment in depth when relevant.

<a name="layout"></a>

## Question index

<!-- INDEX_START -->
- **Models and prompts**: [LLM fundamentals (8)](questions-en/01-llm-fundamentals/README.md) · [Prompt engineering (6)](questions-en/02-prompt-engineering/README.md) · [Fine-tuning and alignment (5)](questions-en/13-fine-tuning-alignment/README.md)
- **Agent fundamentals**: [Agent fundamentals (7)](questions-en/03-agent-fundamentals/README.md) · [Agent memory (5)](questions-en/04-agent-memory/README.md) · [Tool use / Function Calling (5)](questions-en/05-tool-use-function-calling/README.md) · [Context engineering (6)](questions-en/10-context-engineering/README.md)
- **Retrieval and knowledge**: [Retrieval-augmented generation (6)](questions-en/07-rag/README.md) · [Vector databases and embeddings (5)](questions-en/12-vector-db-embedding/README.md)
- **Integration**: [Multi-agent systems (5)](questions-en/06-multi-agent-systems/README.md) · [MCP (5)](questions-en/08-mcp-protocol/README.md) · [Agent frameworks (7)](questions-en/09-agent-frameworks/README.md)
- **Evaluation and security**: [Evaluation and observability (5)](questions-en/11-evaluation-observability/README.md) · [Agent safety and security (6)](questions-en/15-safety-security/README.md)
- **Engineering and system design**: [Backend foundations (12)](questions-en/17-backend-foundations/README.md) · [Coding challenges (5)](questions-en/16-coding-challenges/README.md) · [System design (6)](questions-en/14-system-design/README.md)
- **Interview and role tracks**: [Career transition (8)](questions-en/18-transition/README.md) · [Interview verification (8)](questions-en/19-verification/README.md) · [Specialist tracks (6)](questions-en/20-role-tracks/README.md)
<!-- INDEX_END -->

[Full chapter index](questions-en/README.md) · [中文题库](questions/README.md)

## How to read a question

Try [How do you evaluate an agent?](questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md). Answer without looking at the solution, read the explanation and follow-ups, then predict the Lab output, run it and change a failure condition. Use the practice criteria to check what you can explain and do independently.

<a name="whiteboard-diagrams"></a>

## Diagrams

Each question diagram has both language editions and editable source: [Agent loop](assets/diagrams/en/agt-002-agent-loop.png), [Function calling](assets/diagrams/en/tol-001-function-calling.png), [RAG](assets/diagrams/en/rag-001-pipeline.png), and the [complete diagram index](assets/diagrams/README.md#english).

<a name="how-quality-is-kept"></a>

## Quality and maintenance

Questions cite primary specifications, documentation and papers where applicable; editorial judgments are labeled. CI checks bilingual structure, indexes, internal links and local exercises on Linux, macOS and Windows. These exercises are not production benchmarks or live model evaluations.

[Release audit](docs/RELEASE-AUDIT.en.md) · [Quality gate (Chinese)](docs/QUALITY-GATE.md) · [Translation inventory (Chinese)](docs/TRANSLATION.md) · [Changelog (Chinese)](CHANGELOG.md)

<a name="interview-reports"></a>
<a name="contributing"></a>
<a name="roadmap"></a>

## Interview reports and contributing

[Submit a firsthand interview report](interviews/README.en.md), or [suggest a correction or improve an exercise](CONTRIBUTING.en.md). [Regional interview research (Chinese)](interviews/china-hot/README.md) is tracked separately from community-submitted reports.

D01–D30 local practice is available. Next: verify live-model integration and collect feedback from learners and interview candidates.

## License

[MIT](LICENSE)
