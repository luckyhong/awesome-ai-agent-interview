<!-- question-metadata
---
id: FTN-001
volume: Role track
chapter: Fine-tuning and alignment
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-001/lab.py
asked_in_interviews: 0
source: questions/13-fine-tuning-alignment/01-when-to-fine-tune.md
---
-->

# Q1. When should you fine-tune instead of prompting or RAG?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/13-fine-tuning-alignment/01-when-to-fine-tune.md)

## 30-second answer

> Diagnose failures first. For current knowledge or citations, prefer retrieval/versioned data. For formatting/style/classification, first try instructions, examples and structured interfaces. Consider fine-tuning for persistent high-volume gaps with trustworthy training data and evaluation. It does not guarantee factuality, permissions or citations.

## Principle

Changing course rules suggest RAG; stable classification gaps suggest prompt/schema/few-shot before adapters. A fine-tuned smaller model may reduce cost if quality holds; not universally.

Assume training/validation costs 2,000 units and savings 0.02 per successful task: break-even 100k successful tasks, excluding maintenance, serving and governance. Decline release if quality or critical failures worsen. Combine RAG and fine-tuning when appropriate; adapted behavior still requires authorized factual retrieval.

As of 2026-12-31 OpenAI self-serve fine-tuning API/dashboard shut down Dec 15. Existing models remain usable until base shutdown. Check actual provider or authorized open model training paths; retired API tutorials are not runnable.

![When should you fine-tune instead of prompting or RAG?](../../assets/diagrams/en/ftn-001-when-to-finetune.png)

[Editable source](../../assets/diagrams/en/ftn-001-when-to-finetune.excalidraw)

## Runnable Lab

[Local exercise](../../labs/ftn-001/lab.py)

```bash
python3 labs/ftn-001/lab.py
(cd labs/ftn-001 && python3 test_lab.py)
```

Fixed strategy and cost model; no model training and no actual gains claimed.

## Follow-ups

**L1 (concept)**：Can RAG and fine-tuning coexist?
→ Yes. Dynamic evidence and stable task behavior differ, but evaluate them jointly.

**L2 (engineering)**：How many examples suffice?
→ No universal count. Look at quality, diversity, difficulty, learning curves and held-out tests.

**L3 (verification)**：How choose investment?
→ Compare qualified baseline and candidate on identical tasks, quality, cost, latency, governance and general capabilities. Calculate savings per successful task.

## Common pitfalls

- Memorizing frequently changing policies through fine-tuning.
- Training on secrets or unlicensed data.
- Using retired APIs as current instructions.

## Evidence and sources

- [OpenAI — Deprecations](https://developers.openai.com/api/docs/deprecations) — Retired self-serve fine-tuning status.
- [OpenAI — SFT](https://developers.openai.com/api/docs/guides/supervised-fine-tuning) — Historical workflow and current limitations.

## Pass criteria

- [ ] Choose approaches for missing facts, format and behavior.
- [ ] Calculate 100k-task break-even and assumptions.
- [ ] List data, evaluation, access and rollback requirements.
