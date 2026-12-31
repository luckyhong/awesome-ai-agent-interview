<!-- question-metadata
---
id: LLM-008
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-008/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/08-kv-cache.md
---
-->

# Q8. How does KV cache accelerate autoregressive generation?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/08-kv-cache.md)

## 30-second answer

> KV cache retains historical key/value projections at each layer. New tokens compute new projections and reuse history. New queries still attend to permitted history; cache does not remove all attention. Retained sequence length and KV heads drive memory; GQA, paging and quantization affect cost and need testing.

## Principle

For uniform layers/head dimensions in dense causal attention, raw KV bytes/token ≈ 2 × layers × kv_heads × head_dim × bytes_per_element (K and V). 32 layers, 32 KV heads, dimension 128, FP16 two bytes: 524288 B = 512 KiB/token; 8192 tokens = 4 GiB. Eight KV heads yield 1 GiB. A hypothetical 60 GiB KV-only budget gives ideal equal-length bounds of 15 and 60 requests.

This is not device concurrency. Account for weights, sharding, block allocation, fragmentation, buffers, heterogeneous layers, sliding windows and length distribution. Prefill handles input, decode generates sequentially; cached projections avoid repeated work but history reads remain. PagedAttention manages blocks; prefix caching reuses existing KV of matching prefixes and is separate from general request-local cache. Enforce tenant isolation.

![How does KV cache accelerate autoregressive generation?](../../assets/diagrams/en/llm-008-kv-cache.png)

[Editable source](../../assets/diagrams/en/llm-008-kv-cache.excalidraw)

## Runnable Lab

[Local exercise](../../labs/llm-008/lab.py)

```bash
python3 labs/llm-008/lab.py
(cd labs/llm-008 && python3 test_lab.py)
```

Standard-library raw KV and ideal fixed-budget capacity calculator; no GPU simulation.

## Follow-ups

**L1 (concept)**：Does KV cache enable infinite output?
→ No. Window, memory, computation, policy and positional encoding remain finite.

**L2 (engineering)**：Why is GQA cheaper?
→ Groups share K/V. Formula uses KV-head count, not query-head count.

**L3 (verification)**：How assess real concurrency?
→ Measure model weight memory, KV budget, length distributions, scheduler and throughput. An ideal count is not an SLA.

## Common pitfalls

- Using query-head count by mistake.
- Confusing KV budget and total memory.
- Claiming no historical computation remains.

## Evidence and sources

- [Kwon et al. — PagedAttention](https://arxiv.org/abs/2309.06180) — Block management and serving memory.
- [Ainslie et al. — GQA](https://arxiv.org/abs/2305.13245) — Grouped KV heads and experiments.

## Pass criteria

- [ ] Compute 4 GiB and 1 GiB.
- [ ] Change sequence length and KV precision.
- [ ] Distinguish ideal capacity from real load tests.
