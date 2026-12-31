<div align="center">

# Awesome AI Agent Interview

**A bilingual guide to building, explaining and testing AI agent systems.**

[中文](README.md) · [Start learning](#learning-path) · [Question index](#question-index) · [Labs](labs/README.md#english) · [Contribute](CONTRIBUTING.en.md)

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/questions-126-blueviolet)
![Categories](https://img.shields.io/badge/categories-20-blue)
![Last Update](https://img.shields.io/badge/last_verified-2026--12--31-green)
<!-- STATS_END -->
![Labs](https://img.shields.io/badge/runnable_labs-69-teal)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

![Learning map](assets/learning-map.en.svg)

</div>

This is for software developers preparing for AI agent roles, from readers with basic programming experience to experienced engineers filling a specific gap. Each question has a concise answer, mechanism, follow-ups, sources and a practice criterion. Local labs use Python and do not require model credentials.

The goal is understanding and reproducible engineering, not memorizing a company's interview answers or guaranteeing an offer.

## What is in this repo

[Study path](#learning-path) · [Question index](#question-index) · [Role paths](docs/LEARNING-PATHS.en.md) · [Labs](labs/README.md#english)

## Learning path

**New here?** [Start with the five-question pilot](docs/CORE-PILOT.en.md), then choose a route below. If Python collections and functions are unfamiliar, use the [Lab setup guide](labs/README.md#english) first.

1. **Model foundations** · [Model engineering](docs/MODEL-ENGINEERING.en.md)
   Explain tokens, sampling, attention, context and structured outputs; study fine-tuning later when needed.
2. **Agent fundamentals** · [Core architecture and tool use](docs/CORE-MECHANISMS.en.md)
   Draw a bounded loop, validate tool calls and separate authorization from model proposals.
3. **Retrieval and memory** · [Knowledge and memory](docs/KNOWLEDGE-MEMORY.en.md)
   Find authorized evidence, abstain when it is missing, and keep task state recoverable.
4. **Reliable execution** · [Reliability](docs/RELIABILITY.en.md)
   Build matched evaluations, trace errors and verify security boundaries.
5. **Integration** · [Integration](docs/INTEGRATION.en.md)
   Choose MCP, frameworks or multiple agents based on measured needs.
6. **Engineering and design** · [System engineering](docs/SYSTEM-ENGINEERING.en.md)
   Implement APIs, queues, retries, streaming and durable recovery.
7. **Interview practice** · [Interview readiness](docs/INTERVIEW-READINESS.en.md)
   Code independently, defend a project and choose a specialist role.

Study by evidence, not by a calendar. The [background-specific paths](docs/LEARNING-PATHS.en.md) cover mobile, frontend, backend, QA, data, SRE and newcomers. Interviewing soon? Pick the relevant role and practice the 45-minute mock instead of reading all 126 answers in one sitting.

## Question index

<!-- INDEX_START -->
| Category | Questions |
|---|---|
| [LLM fundamentals](questions-en/01-llm-fundamentals/README.md) | 8 |
| [Prompt engineering](questions-en/02-prompt-engineering/README.md) | 6 |
| [Agent fundamentals](questions-en/03-agent-fundamentals/README.md) | 7 |
| [Agent memory](questions-en/04-agent-memory/README.md) | 5 |
| [Tool use / Function Calling](questions-en/05-tool-use-function-calling/README.md) | 5 |
| [Multi-agent systems](questions-en/06-multi-agent-systems/README.md) | 5 |
| [Retrieval-augmented generation](questions-en/07-rag/README.md) | 6 |
| [MCP](questions-en/08-mcp-protocol/README.md) | 5 |
| [Agent frameworks](questions-en/09-agent-frameworks/README.md) | 7 |
| [Context engineering](questions-en/10-context-engineering/README.md) | 6 |
| [Evaluation and observability](questions-en/11-evaluation-observability/README.md) | 5 |
| [Vector databases and embeddings](questions-en/12-vector-db-embedding/README.md) | 5 |
| [Fine-tuning and alignment](questions-en/13-fine-tuning-alignment/README.md) | 5 |
| [System design](questions-en/14-system-design/README.md) | 6 |
| [Agent safety and security](questions-en/15-safety-security/README.md) | 6 |
| [Coding challenges](questions-en/16-coding-challenges/README.md) | 5 |
| [Backend foundations](questions-en/17-backend-foundations/README.md) | 12 |
| [Career transition](questions-en/18-transition/README.md) | 8 |
| [Interview verification](questions-en/19-verification/README.md) | 8 |
| [Specialist tracks](questions-en/20-role-tracks/README.md) | 6 |
<!-- INDEX_END -->

## How to read a question

1. Answer it in your own words without looking at the solution.
2. Read the explanation and state one counterexample.
3. If it has a Lab, predict its result, run it, change an input and explain why the output changed.
4. Try the follow-ups and pass criteria. If you used AI, record what it did and what you independently verified.

Example: [Agent evaluation](questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md).

## How to use

Clone the repository or download a ZIP. With Python 3.11+ installed, run from the repository root:

```bash
python scripts/run_labs.py agt-002 --smoke
```

On macOS/Linux use `python3` if `python` is not available. [All labs and setup](labs/README.md#english) · [Independent interview exercises](docs/INTERVIEW-READINESS.en.md).

## Whiteboard diagrams

Every diagram has both languages and an editable source. Start with [Agent loop](assets/diagrams/en/agt-002-agent-loop.png), [Tool calling](assets/diagrams/en/tol-001-function-calling.png), [RAG](assets/diagrams/en/rag-001-pipeline.png), or browse the [figure index](assets/diagrams/README.md#english).

## Interview reports

We distinguish real community reports from external research. The intake has no submitted candidate reports yet. Do not infer interview frequency from the question count. [Submit a report](interviews/README.en.md) · [China-specific research (Chinese)](interviews/china-hot/README.md).

## How quality is kept

- Primary sources and clearly labeled editorial recommendations. Verification dates mark review, not perpetual correctness.
- Both question editions, indexes, local links and executable Labs are checked; tests do not prove production reliability or hiring outcomes.
- [Release audit](docs/RELEASE-AUDIT.en.md) · [Translation inventory (Chinese)](docs/TRANSLATION.md) · [Changelog (Chinese)](CHANGELOG.md).

## Layout

`questions` and `questions-en`: lessons; `labs`: executable exercises; `docs`: study paths and evaluation; `assets`: diagrams; `interviews`: evidence intake; `scripts`: checks.

## Roadmap

- [ ] Validate a complete agent with a real, explicitly enabled model and a version-pinned SDK.
- [ ] Invite readers to repeat unseen tasks and collect actual learning/interview evidence.
- [ ] Keep sources and regional question research current.

## Contributing

[Report an error, propose a topic, submit a genuine interview report or improve a Lab](CONTRIBUTING.en.md). Keep examples reproducible and do not publish confidential data.

## License

[MIT](LICENSE) · [luckyhong](https://github.com/luckyhong)
