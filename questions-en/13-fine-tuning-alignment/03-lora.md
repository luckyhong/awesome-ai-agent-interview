<!-- question-metadata
---
id: FTN-003
volume: Role track
chapter: Fine-tuning and alignment
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-003/lab.py
asked_in_interviews: 0
source: questions/13-fine-tuning-alignment/03-lora.md
---
-->

# Q3. How does LoRA reduce trainable parameters?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/13-fine-tuning-alignment/03-lora.md)

## 30-second answer

> LoRA freezes base W and learns low-rank ΔW=BA in selected linear layers, often scaled by α/r. With d_in, d_out and rank r, train r(d_in+d_out) parameters instead of d_in×d_out. Training memory typically drops, but base weights and activations remain; total cost/speed need not scale by parameter count.

## Principle

For W 4096×4096 and r=8, full weights contain 16,777,216 parameters, A=8×4096 and B=4096×8 total 65,536, about 1/256. This counts one matrix, not a whole model. Forward y=(W+sBA)x with configured scaling. Common initialization yields zero initial update while allowing learned changes.

Adapters reduce gradients and optimizer state, allow per-task storage and switching. Quality depends on rank, modules, data and hyperparameters; not guaranteed equal to full fine-tuning. Merge into W when implementation/precision support it, or keep separate; quantized merges can introduce error, and unmerged adapters add computation.

Calculate matrix dimensions/rank and verify a tiny forward equivalence, not LLM training quality.

![How does LoRA reduce trainable parameters?](../../assets/diagrams/en/ftn-003-lora.png)

[Editable source](../../assets/diagrams/en/ftn-003-lora.excalidraw)

## Runnable Lab

[Local exercise](../../labs/ftn-003/lab.py)

```bash
python3 labs/ftn-003/lab.py
(cd labs/ftn-003 && python3 test_lab.py)
```

Actual standard-library matrix computation and parameter count; no LLM training.

## Follow-ups

**L1 (concept)**：Why can low rank work?
→ An effective update may lie in a smaller subspace; experiments support some cases, not a universal theorem.

**L2 (engineering)**：How choose rank?
→ Target modules, data, compute and held-out tests; compare ranks and general capability.

**L3 (verification)**：How validate an adapter?
→ Pin base and adapter, compare merged/unmerged numerics, task/general performance, latency, memory and rollback.

## Common pitfalls

- Equating parameter ratio with entire training memory.
- Assuming every merge is exact.
- Believing frozen base guarantees no active-adapter forgetting.

## Evidence and sources

- [Hu et al. — LoRA](https://arxiv.org/abs/2106.09685) — Low-rank update and paper experiments.
- [Hugging Face PEFT — LoRA](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) — Adapter and merge concepts.

## Pass criteria

- [ ] Calculate 65,536 and 1/256.
- [ ] Explain A/B dimensions.
- [ ] Run small-matrix merge exercise.
