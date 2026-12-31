<!-- question-metadata
---
id: LLM-003
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：上下文太长 49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/01-llm-fundamentals/03-context-window-and-long-text.md
---
-->

# Q3. What is a context window and why is it finite?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md)

China interview survey: high · See sample scope in source notes.

## 30-second answer

> The context window limits tokens in a model invocation; APIs may also impose separate output caps and reasoning-token accounting. Compute, memory and training length constrain it. Fitting does not ensure effective evidence use. Reserve output, assemble necessary input, and split or stop if it cannot fit.

## Principle

Assume total 8192 tokens and reserve 2048 output: input budget 6144. Trusted rules 500, goal/state 400, history 1500, evidence 3000, tool outputs 900 = 6300, 156 over. Trim noncritical history or externalize large results; protect approval, identity and required evidence. Split or report limits if protected content alone exceeds budget.

Dense attention computation grows with sequence length; KV cache grows with retained length. Effective use depends on training, task, position and distractors. Lost in the Middle demonstrates positional sensitivity in studied settings, not that every model favors edges. Move the same evidence to start/middle/end while holding total length, other text and question constant, measure correct answers and required evidence.

Long context, RAG and summaries complement each other. Retrieval removes irrelevant content; summaries are lossy; keep critical state durable. Use versioned API constraints and actual tokenizer counts.

![What is a context window and why is it finite?](../../assets/diagrams/en/llm-003-context-window.png)

[Editable source](../../assets/diagrams/en/llm-003-context-window.excalidraw)

## Runnable Lab

[Local exercise](../../labs/llm-003/lab.py)

```bash
python3 labs/llm-003/lab.py
(cd labs/llm-003 && python3 test_lab.py)
```

Offline budget and constructed position weights. The assumed bias is not measured model behavior.

## Follow-ups

**L1 (concept)**：Can a million-token window ingest an entire database?
→ Even if it fits, cost, access, noise and useful evidence remain concerns.

**L2 (engineering)**：How to handle overflow?
→ Reserve generation, protect required state, trim or split; never drop critical constraints to fit.

**L3 (verification)**：How test positional effects?
→ Hold corpus, length and question constant; move evidence and measure accuracy per position.

## Common pitfalls

- Treating a window as a memory database.
- Calling a toy position weight model measurement.
- Ignoring output/reasoning budget.

## Evidence and sources

- [Liu et al. — Lost in the Middle](https://arxiv.org/abs/2307.03172) — Position experiments on particular models and tasks.
- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Scaled dot-product attention, heads and masks.
- [China interview survey](../../interviews/china-hot/SOURCES.md); not reports submitted here.

## Pass criteria

- [ ] Calculate the 156-token overflow.
- [ ] Run budget and synthetic position exercise; distinguish assumptions from measurements.
- [ ] Design a fair real-model positional test.
