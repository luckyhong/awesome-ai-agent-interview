# Awesome AI Agent Interview

### Not a question bank. A training system.

**A verifiable interview training system for software engineers transitioning into AI / Agent roles — every question runs, withstands follow-ups, traces to sources, and never silently expires.**

[中文](README.md) · [Design Charter](docs/DESIGN.md) · [Transition Paths by Background](docs/LEARNING-PATHS.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

![Architecture](assets/architecture.svg)

---

## Why another interview repo?

Because every other bank competes on volume — 10,000 questions, 5,000 questions — far more than anyone can master, with no guarantee the answers are right, the code runs, or the content is still current.

This project goes the other way: **a core path of about 123 questions, capped at 150, each one a complete training unit** with five parts:

| Part | What it does |
|---|---|
| **30-second answer** | What you actually say in the interview — conclusion first |
| **Principle diagram** | Why it's designed this way, with figures for hard concepts — no rote definitions |
| **Runnable Lab** | Code that runs and is self-test verified; predict first, then run — the gap is the lesson |
| **Follow-up chain L1–L3** | Concept → engineering → verification, rehearsing the interviewer's drill-down |
| **Evidence & sources** | Primary-source links with evidence grading, so you know what you can safely quote |

Plus three mechanisms rarely seen anywhere: **every question has a shelf life** (`verified_at` + concept half-life, a freshness checker flags expired ones), **mastery gates** (advance when you've passed, not by calendar), and **interview feedback reflux** (real interview reports feed back into the bank as a true frequency signal).

> No promise of passing. The promise: master this set and you'll walk in with a system, evidence, and feel — enough for a hard fight.

## Enter from wherever you are

iOS, Android, frontend, backend, QA, or SRE — the spine is the same: **Foundations → Differentiators → Role Track → Verification**. What differs is how your existing assets transfer, where your blind spots are, and from which angle interviewers will test you.

👉 Start with [Transition Paths by Background](docs/LEARNING-PATHS.md) — find your section (5 minutes), then enter the spine.

## The five volumes

| Volume | Question it answers | Mastery gate |
|---|---|---|
| **Foundations** | Are the must-know basics solid? (LLM intuition, RAG, tool use, backend basics) | Recite 30-second answers closed-book + timed coding |
| **Differentiators** | Can you stand out? (Eval depth, context engineering, harness, cost engineering) | Write an eval plan for a real system and do the cost math |
| **Role Tracks** | Depth for your target role (App / Agent / FDE / Platform / On-device — pick one) | Map a JD line-by-line to questions, no blind spots |
| **Transition** | How does my background transfer, and what's my story? | A written transition narrative + evidence chain |
| **Verification** | Do your projects survive relentless follow-ups? | One full mock interview, recorded and reviewed |

Start with the flagship sample: [EVL-001 — How do you evaluate an Agent system?](questions/11-evaluation-observability/01-how-to-evaluate-agents.md), with a [runnable Lab](labs/evl-001/lab.py) and an [interactive page](https://raw.githack.com/luckyhong/awesome-ai-agent-interview/main/interactive/evl-001-pass-k.html).

## How to use

- **Systematic transition** (recommended): go volume by volume, pass each gate before advancing; read Transition alongside Foundations.
- **Last-minute prep**: 30-second answers + L1 follow-ups cover the basics — but L3 verification is unavoidable, so prepare your project numbers.
- **Gap filling**: drill weak categories; always run the Labs yourself — the distance between "I get it" and "it runs" is one interview.

## Quality & freshness

- **Research before writing**: official primary sources (Anthropic / OpenAI / framework docs), real JDs and interview reports, frontline community practice — cross-checked before a word is written.
- **Evidence grading**: `official` / `interview` / `inference`, labeled per question; unsourced "real questions" are rejected.
- **Shelf life**: `verified_at` + half-life per question (principles 365d / protocols 180d / frameworks 90d), scanned by a freshness checker.
- **Continuous updates**: sources tracked in [sources/SOURCES.md](sources/SOURCES.md), every revision logged in [CHANGELOG.md](CHANGELOG.md).

Start with the Chinese [learning path](README.md#学习路线): basics, core mechanisms, engineering practice, system design, then mock interviews. Hard topics such as ReAct, RAG, MCP, and memory now have whiteboard diagrams under [assets/diagrams/](assets/diagrams/).

> Question text is in Chinese. This README is the English entry. Translations are welcome.

## Repository layout

```
awesome-ai-agent-interview/
├── questions/          # Core bank (five volumes, 20 categories)
├── labs/               # Runnable Labs, self-test verified
├── interactive/        # Interactive HTML pages for hard concepts
├── docs/               # Design charter · transition paths
├── assets/             # Architecture diagram & visual assets (hand-drawn SVG source)
├── templates/          # New-question template (five parts)
├── scripts/            # Index builder / format validator / freshness checker
└── sources/            # Primary-source tracking list
```

## Contributing

Three kinds of contributions, in order of value: **interview feedback** (questions you were actually asked), **corrections & freshness** (expired answers you spotted), **new questions & Labs** (follow the five-part template). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) · By [luckyhong](https://github.com/luckyhong) — walking this transition myself; this repo is my training record and evidence chain.
