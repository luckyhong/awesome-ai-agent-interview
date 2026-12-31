<!-- question-metadata
---
id: FTN-004
volume: Role track
chapter: Fine-tuning and alignment
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/13-fine-tuning-alignment/04-full-finetune-vs-lora-vs-qlora.md
---
-->

# Q4. Full fine-tuning, LoRA and QLoRA: what should you choose?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/13-fine-tuning-alignment/04-full-finetune-vs-lora-vs-qlora.md)

## 30-second answer

> Full fine-tuning updates all target weights. LoRA freezes a generally higher-precision base and trains low-rank adapters. QLoRA retains a frozen low-bit base (NF4 in the original paper) with higher-precision compute and adapter training. Do not rank universal quality; choose using evaluation, resources, deployment and license.

## Principle

For 7B, raw BF16 weights are 14 GB, theoretical four-bit weights 3.5 GB. Actual QLoRA adds quantization metadata, dequantization, activations, adapter gradients and optimizer state. Full training adds base gradients, optimizer state, possible FP32 master copies and activations; exact amounts depend on precision, optimizer, checkpointing, sharding and batch size. Raw inference bytes cannot size training.

| Method | What to test |
|---|---|
| Full | Strong adaptation and sufficient resources; forgetting, cost and maintenance |
| LoRA | Small updates, multiple adapters/shared base; target modules, rank and quality |
| QLoRA | Base memory bottleneck; kernel support, stability and training/deployment compatibility |

The original QLoRA result uses specific hardware/configuration, not a promise for any 7B/65B model. Measure peak allocated/reserved memory, step throughput, gradients, held-out/general scores and license. Without a GPU, learn matrix and quantization mechanisms locally before spending money.

## Follow-ups

**L1 (concept)**：Does QLoRA train four-bit integer weights?
→ The quantized base is frozen; compute and adapter updates often use higher precision, depending on implementation.

**L2 (engineering)**：Must deployment stay four-bit?
→ No. Retain or merge adapters as supported, requantize and evaluate; verify compatibility.

**L3 (verification)**：How choose?
→ Same tasks, data, base and budget; report target/general quality, resource peak and migration cost.

## Common pitfalls

- Claiming full tuning always wins quality.
- Buying hardware based solely on weight bytes.
- Equating four-bit storage with all four-bit computation.

## Evidence and sources

- [Dettmers et al. — QLoRA](https://arxiv.org/abs/2305.14314) — Frozen quantized base, NF4 and low-rank adapters.
- [Hu et al. — LoRA](https://arxiv.org/abs/2106.09685) — Low-rank update and paper experiments.

## Pass criteria

- [ ] Calculate two raw 7B weight sizes.
- [ ] List additional training-memory components.
- [ ] Design fair resource/quality comparison and rollback.
