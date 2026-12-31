<!-- question-metadata
---
id: DEV-001
volume: Specialist tracks
chapter: Specialist tracks
tracks: [on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/dev-001/lab.py
asked_in_interviews: 0
source: questions/20-role-tracks/03-on-device-llm.md
---
-->

# Q3. On-device LLMs: how do you estimate memory, speed and energy?

`Specialist tracks` · `Difficulty` ⭐⭐⭐⭐ · `Track` on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/20-role-tracks/03-on-device-llm.md)

## 30-second answer

> Estimate weights, KV cache, activations and runtime overhead, then measure peak memory, time to first token, decoding speed and thermal state on the target device. Route by privacy, device capability and quality rather than parameter count alone.

## Principle

3B parameters × 4 bits ÷ 8 = 1.5 GB raw weights (decimal), excluding scales, metadata and temporary buffers. With 24 layers, 8 KV heads, dimension 128, 2048 tokens and FP16 KV, 2×24×8×128×2048×2=201,326,592 bytes ≈192 MiB for one sequence before allocation overhead.

For a dense single-sequence decode reading ~1.5 GB weights per token, ideal 50 GB/s suggests ~33 tokens/s as an order-of-magnitude estimate, not measured throughput (caches, sparsity, batching and kernels alter traffic). Apple's 2025 report describes a specific model's quantization and KV sharing, not every device. Measure short/long context, cold/warm startup and sustained generation.

![On-device LLMs: how do you estimate memory, speed and energy?](../../assets/diagrams/en/dev-001-memory.png)

[Editable source](../../assets/diagrams/en/dev-001-memory.excalidraw)

## Runnable Lab

Actual integer arithmetic for raw weight/KV bytes; no model or hardware timing.

[Reference implementation](../../labs/dev-001/lab.py)

```bash
python3 labs/dev-001/lab.py
(cd labs/dev-001 && python3 test_lab.py)
```

## Follow-ups

**L1 (concept)**：Double context?
→ Approximately double KV at fixed configuration unless compression/windowing applies.

**L2 (engineering)**：Why not always faster after quantization?
→ Dequantization and kernel support matter.

**L3 (verification)**：Insufficient device resources?
→ Reduce context/output or disable; move to cloud only under privacy and quality constraints.

## Common pitfalls

- Treating total RAM as app budget
- confusing GB and MiB
- presenting theoretical speed as measured.

## Evidence and sources

- [Apple 2025 foundation model report](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)
- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)
- [Apple model availability](https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models)

## Pass criteria

Recompute KV at 4096 tokens (384 MiB). Design a measurement sheet for device, model version, thermals, quality and offline fallback; label calculations if no device is available.
