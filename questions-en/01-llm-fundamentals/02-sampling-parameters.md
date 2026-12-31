<!-- question-metadata
---
id: LLM-002
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
lab: labs/llm-002/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/02-sampling-parameters.md
---
-->

# Q2. What do temperature, top-p, and top-k do, and how do you set them?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/01-llm-fundamentals/02-sampling-parameters.md](../../questions/01-llm-fundamentals/02-sampling-parameters.md)

## 30-second answer

> At each step the model produces a probability distribution over the next token. Sampling parameters decide how a token is drawn from that distribution. **Temperature** changes how sharp the distribution is: lower is more peaked and conservative, higher is flatter and more varied, and also more likely to wander. **Top-k** keeps only the k highest-probability tokens. **Top-p**, or nucleus sampling, keeps the smallest set whose probabilities add up to p, so the candidate set changes with the shape of the distribution. They can be combined. Tool-calling and Agent decisions usually want a low temperature, because the same input should not choose a different tool on the next run.

## Principle

**Temperature** divides the logits before softmax. Near zero, the distribution becomes extremely peaked, close to always taking the single most likely token. The output is stable and can look repetitive. Raise the temperature and lower-probability tokens get a real chance. Too high, and the text starts to break.

**Top-k** keeps the k most likely tokens, zeros the rest, renormalizes, and samples. It cuts the long tail. The limit is that k is fixed, while the number of reasonable next tokens changes. When the model is sure, a large k lets in tokens that should not be considered. When several tokens are similarly likely, a small k cuts off reasonable variety.

**Top-p** does not fix the candidate count. It sorts tokens by probability and keeps adding until the cumulative probability reaches p. A sharp distribution yields a small nucleus. A flat distribution yields a larger one. That usually matches the goal better than a fixed k: drop the truly implausible tail, without crushing reasonable variety.

**Agent and tool use.** Many decisions in an Agent loop need to be stable: whether to call a tool, which one, and which arguments. A high temperature can make the same input choose differently across runs, or emit arguments that fail the schema. So these paths usually keep temperature low, sometimes near zero. Brainstorming and creative writing are the cases for a higher temperature.

## Runnable Lab

`labs/llm-002/lab.py` has no third-party dependencies. The toy vocabulary has 8 candidates, and the first one leads. Watch which cut temperature makes, and which cut top-p makes.

**Guess, then run.** If temperature drops from 1.0 to 0.2, what happens to the first token's probability? Guess, then run.

```
temperature 0.2  first-token probability 98.0%  entropy 0.11  top-p=0.9 pool size 1
temperature 1.0  first-token probability 47.9%  entropy 1.46  top-p=0.9 pool size 4
temperature 1.5  first-token probability 35.7%  entropy 1.74  top-p=0.9 pool size 5
```

At temperature 0.2 the first token already holds most of the probability, so top-p barely changes the pool. After the distribution flattens, top-p starts to matter. Do not twist both knobs at once. `labs/llm-002/test_lab.py` is the CI self-check.

## Follow-ups

**L1 (concept):** If temperature is 0, is the output fully deterministic?
→ Mathematically it approaches greedy decoding: always take the highest-probability token. In engineering, do not overclaim. Floating-point error, batching order, and server implementation can still make two calls differ. If you need strict reproducibility, also fix the seed when the API allows it, and check the result.

**L2 (engineering):** If all three are on, what is the order? How do you set them in a real project?
→ Common implementations, including Hugging Face and vLLM, scale logits by temperature first, then apply top-k, then top-p. Reverse that order, and top-p is looking at a different distribution from the one you think. My habit: push temperature near 0 for tool calls and structured output, and leave top-p alone. Raise temperature toward 0.7 only for copy. Some reasoning models restrict or hide these parameters. Read the API docs before assuming a setting takes effect.

**L3 (verification):** You said lowering temperature made tool calls more stable. How much more stable, on how many cases, and what did "stable" mean?
→ Give the sample size and the metric. For example, argument-format errors on 200 cases, before and after, and the share of 5 repeated runs that matched. Without the sample size and the definition, "more stable" is a feeling.

## Common pitfalls

- Reversing the order of temperature, top-k, and top-p. Common implementations apply temperature first, then top-k, then top-p.
- Leaving temperature high on tool calls, so the same input chooses differently on the next run.
- Setting temperature to 0 and claiming the output is fully reproducible. Server behavior and batching can still move the result.

## Evidence and sources

- [The Curious Case of Neural Text Degeneration (Holtzman et al., 2019)](https://arxiv.org/abs/1904.09751) — official: the top-p paper, and why the long tail should be cut
- [Hugging Face Transformers — generation utilities](https://github.com/huggingface/transformers/blob/main/src/transformers/generation/utils.py) — official implementation: in `_get_logits_processor`, temperature is applied before top-k and top-p
- Evidence note: the definition of top-p is from the paper. The order follows common inference libraries. The Agent settings are my own practice and need to be remeasured on another model.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Run the Lab and explain which cut temperature makes and which cut top-p makes
- [ ] Answer the L3 follow-up with error rates before and after the change
