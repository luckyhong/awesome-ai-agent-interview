<!-- question-metadata
---
id: PLT-002
volume: Specialist tracks
chapter: Specialist tracks
tracks: [platform]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/20-role-tracks/06-inference-optimization.md
---
-->

# Q6. Inference optimization: batching, speculation and prefix caching

`Specialist tracks` · `Difficulty` ⭐⭐⭐⭐ · `Track` platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/20-role-tracks/06-inference-optimization.md)

## 30-second answer

> Prefill processes input, decode generates token by token; bottlenecks depend on hardware and workload. Continuous batching improves scheduling utilization, speculative decoding uses draft and verification to reduce target-model steps, and prefix caching reuses KV. Measure first token, token intervals, throughput, memory and quality separately; no fixed speedup is guaranteed.

## Principle

Batching example: outputs of 2 and 6 tokens occupy 12 slot-steps under a fixed two-slot batch of six steps; eight are useful. Continuous scheduling can admit new work when the short request ends; real throughput also depends on prefill, KV, memory and fairness.

Speculative decoding needs correct acceptance/rejection sampling or deterministic verification; similar-looking guesses do not preserve distribution. The original paper reports a specific setup, not a universal speedup. Prefix caching avoids prefill for cached input blocks, with tenant isolation and model version as cache boundaries. Changed prefixes reduce reusable blocks; no guaranteed cost reduction.

## Follow-ups

**L1 (concept)**：TTFT vs token interval?
→ First includes queueing/prefill; intervals reflect decoding.

**L2 (engineering)**：When speculation loses?
→ Low acceptance or draft overhead exceeds gains; measure it.

**L3 (verification)**：Compare optimizations how?
→ Same model, workload and quality; toggle one at a time and report resource use and tail latency.

## Common pitfalls

- Bigger batches always better
- paper speedups as production promises
- unisolated cross-tenant prefix sharing.

## Evidence and sources

- [Speculative decoding paper](https://arxiv.org/abs/2211.17192)
- [vLLM Automatic Prefix Caching](https://docs.vllm.ai/en/stable/features/automatic_prefix_caching/)
- [vLLM security and prefix cache isolation](https://docs.vllm.ai/en/stable/usage/security/)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180)

## Pass criteria

Recompute 8/12 slot utilization. Design a matrix with mixed lengths, cold/warm prefixes and acceptance rates; without a GPU, label it as arithmetic only.
