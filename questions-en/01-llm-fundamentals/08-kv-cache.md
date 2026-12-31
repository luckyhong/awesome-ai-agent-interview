<!-- question-metadata
---
id: LLM-008
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
lab: labs/llm-008/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/08-kv-cache.md
---
-->

# Q8. What is the KV Cache, and why does it speed up autoregressive generation?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/01-llm-fundamentals/08-kv-cache.md](../../questions/01-llm-fundamentals/08-kv-cache.md)

## 30-second answer

> In autoregressive generation, every time the model produces a new token, it computes attention again based on "all the previous tokens". If it recomputed the Key and Value vectors of all earlier tokens from scratch each time, a lot of computation would be repeated. The KV Cache stores the Key and Value vectors that have already been computed. When a new token is generated, only that new token's own Key and Value need to be computed, and the history already computed in the cache is reused directly. This avoids repeated computation, and autoregressive generation becomes much faster. The cost is that **extra memory is needed to store this cache**, and the cache grows linearly as the generated sequence gets longer. It is one of the main sources of memory use when serving long sequences.

## Principle

Look first at what the cache saves: the Keys and Values of the history do not need to be recomputed. Attention over the history in this step still gets more expensive with length.

![The KV Cache saves recomputation, at the cost of memory](../../assets/diagrams/llm-008-kv-cache.png)

Source: [llm-008-kv-cache.excalidraw](../../assets/diagrams/llm-008-kv-cache.excalidraw). The figure text is in Chinese.

**What happens without a KV Cache.** When autoregressive generation produces the n-th token, the model takes the Query vector at position n, computes attention against all the Key vectors from position 1 to position n, and takes a weighted sum of all the Value vectors. With no cache, every new token means recomputing **all** the Keys and Values from the first token to the current position. But the Keys and Values of the earlier n-1 tokens are exactly the same as when they were computed in the previous step, because the content of those tokens has not changed. Recomputing them is entirely redundant.

**What the KV Cache does.** It stores the Key and Value vectors computed at each step. When the next token is generated, only the Key and Value of **this one new token** need to be computed. The Keys and Values of all earlier tokens are read from the cache and joined with it. What is saved is the recomputation of the historical K/V. The attention in this step still takes the new Query and compares it with all the historical Keys, and the longer the sequence, the more expensive that is. Do not turn "no need to recompute historical K/V" into "this step now handles only one token". The cache greatly reduces redundant computation in autoregressive generation, and it is a standard optimization in almost every production LLM serving system.

**The memory cost of the KV Cache.** The cache itself takes memory, and **its size grows linearly with the length of the generated sequence**. The longer the sequence, the more historical Keys and Values must be cached. For a serving system that supports long context and many concurrent requests, the memory used by the KV Cache can even exceed the memory used by the model parameters themselves. It becomes a key bottleneck on how many requests can be handled at once and how long a context can be handled. This is why memory optimizations around the KV Cache (quantizing the KV Cache, sharing KV across attention heads, paged memory management such as PagedAttention) are an important, dedicated research area in LLM inference engineering.

**The link to context engineering.** This also explains, from the inference side, why "the longer the context, the higher the inference cost" is not just an abstract statement. Every token in the context takes its share of KV Cache memory. The context compression and on-demand retrieval discussed in the [context engineering category](../../questions/10-context-engineering/) reduce unnecessary context length at the application level. That directly means less KV Cache memory and faster responses at the inference level. The two are the same problem seen at different levels.

## Runnable Lab

`labs/llm-008/lab.py` has no dependencies and runs directly. It is a KV Cache memory estimator.

**Guess, then run.** With 32 layers, 32 KV heads, head dimension 128, and fp16, how much memory does the KV Cache of one request take at an 8K context? 1GB, 4GB, or 16GB?

The result is **4GiB per request** (512KB per token). With 60GiB left for the KV Cache, concurrency can only go up to 15. Cut the KV heads to 8 (GQA), and each request drops to 1GiB, while concurrency rises to 60. New models widely use GQA, and this is the reason. Double the context to 16K, and GQA concurrency halves back to 30. Quantize the KV to int8, and it doubles again to 120. Long context and concurrency compete for the same memory. In an interview you should be able to work out this calculation on the spot.

## Follow-ups

**L1 (concept):** Which part of the computation does the KV Cache actually save?
→ The K and V of historical tokens. When generating the n-th token, the K and V of the earlier n-1 tokens are exactly the same as in the previous step, so recomputing them is pure waste. With the cache, each step computes only the new token's own Q, K, and V, then does attention with the historical K and V in the cache. Note that Q is not cached. The Query is new at every step.

**L2 (engineering):** What problem does PagedAttention solve? And what is prefix caching?
→ Traditional implementations reserve one contiguous block of memory for each request, sized for the maximum length. It is not fully used in practice, so fragmentation and waste are serious. PagedAttention borrows paging from operating systems: it cuts the KV Cache into fixed-size blocks and allocates them on demand, so the only waste is in the last block. Prefix caching is a different move. When several requests share the same beginning, such as the same system prompt, that part of the KV is stored once and shared by all of them. Both are about memory efficiency, not about model quality.

**L3 (verification):** In a service you deployed, how much memory did the KV Cache take? How high could concurrency go? How did you calculate it?
→ Key points: name the inputs of the estimate: number of layers, number of KV heads, head dimension, sequence length, and bytes per value at that precision. Multiply them to get KB per token, then multiply by concurrency and context length. If you can give this calculation, you have really deployed a service. If you can only say "the KV Cache uses a lot of memory", that is memorized.

## Common pitfalls

- Describing the KV Cache as "recomputing the whole history". It stores the Keys and Values already computed, and the new token computes only its own.
- Assuming the cache uses no memory. The longer the sequence and the higher the concurrency, the more this cache grows, linearly. With long context it often fills memory before the weights do.
- Only saying "it is faster with the cache on", without giving the per-token memory worked out from layers, heads, and sequence length.

## Evidence and sources

- [Efficient Memory Management for Large Language Model Serving with PagedAttention (Kwon et al., 2023)](https://arxiv.org/abs/2309.06180) — official: the vLLM paper. PagedAttention and the measured waste of KV Cache memory are both here
- Evidence note: the PagedAttention mechanism is from the official source. The judgment about when prefix caching applies is my engineering experience, and is the author's inference.

## Pass criteria

- [ ] Explain, with the book closed, which repeated computation the KV Cache saves
- [ ] Say that the cache grows linearly with sequence length, and work out a memory estimate
- [ ] Answer the L3 follow-up with numbers from your own deployment, or say plainly that you have not deployed one
