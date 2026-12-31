<!-- question-metadata
---
id: LLM-007
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-007/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/07-quantization.md
---
-->

# Q7. What is quantization, and when does it save memory or speed?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/07-quantization.md)

## 30-second answer

> Quantization represents weights, activations or KV cache in fewer bits, reducing storage or memory traffic with numerical error. Speed depends on hardware, kernels, model and workload. Theoretical weight bytes are not entire inference memory.

## Principle

For values [-1,-0.3,0.2,1], use a symmetric subset [-7,7] of signed four-bit integers. scale=max|x|/7=1/7; round and clip x/scale, then multiply scale to reconstruct. -0.3 → -2/7≈-0.286; 0.2 → 1/7≈0.143. Real methods may use group scales, zero points, nonuniform codebooks or outlier handling.

7B parameters: FP16 raw weights 14 GB decimal, INT8 7 GB, 4-bit 3.5 GB. Excludes scales, padding, activations, KV, temporary buffers and framework/system memory. Weight and KV quantization differ; mixed precision may dequantize during compute. Post-training quantization and quantization-aware training are distinct.

For on-device use measure actual peak memory, TTFT, generation tokens/s, energy and task quality on target hardware. Fewer bits do not imply a more capable model.

## Runnable Lab

[Local exercise](../../labs/llm-007/lab.py)

```bash
python3 labs/llm-007/lab.py
(cd labs/llm-007 && python3 test_lab.py)
```

Standard-library symmetric quantization/dequantization; no production INT4 kernel or real model benchmark.

## Follow-ups

**L1 (concept)**：Does four times smaller weight mean four times faster?
→ No. Transfer, dequantization, kernels and compute bottlenecks determine speed.

**L2 (engineering)**：Why grouping and outlier handling?
→ Global scale can lose resolution for small values; grouping or mixed precision may reduce error with metadata overhead.

**L3 (verification)**：How evaluate?
→ Pin model, input length and hardware; measure prefill, decode, memory, business accuracy and critical failures.

## Common pitfalls

- Equating weight size with process memory.
- Assuming weight quantization also quantizes KV.
- Looking only at tokens/s.

## Evidence and sources

- [Dettmers et al. — LLM.int8()](https://arxiv.org/abs/2208.07339) — Outliers and mixed precision.
- [Frantar et al. — GPTQ](https://arxiv.org/abs/2210.17323) — Post-training quantization.

## Pass criteria

- [ ] Calculate reconstruction error in the toy example.
- [ ] Compute raw weight sizes for 7B.
- [ ] Run numerical lab and design device measurement.
