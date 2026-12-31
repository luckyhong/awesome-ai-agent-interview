<!-- question-metadata
---
id: LLM-001
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
source: questions/01-llm-fundamentals/01-self-attention-mechanism.md
---
-->

# Q1. How does self-attention in a Transformer work?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/01-self-attention-mechanism.md](../../questions/01-llm-fundamentals/01-self-attention-mechanism.md)

## 30-second answer

> Self-attention lets each token look at every other token in the sequence and give them different weights. The model builds three vectors for each token: a Query (what I am looking for), a Key (what I am), and a Value (the information I carry). It dots the Query with every Key, turns those scores into weights with softmax, and takes a weighted sum of the Values. That is how the model can connect tokens that are far apart. An RNN has to pass information step by step, and the signal fades with distance. Attention can also run in parallel during training, because one token's score does not wait on the previous token's result.

## Principle

Three words first. A token is a piece of text the model reads and writes. It may be a word, a character, or half a word. The next lesson explains how text is split. Softmax turns a list of scores into weights that add up to 1. An RNN is an older model that reads text one step at a time.

**How it is computed:**

1. Each token is mapped to three vectors: a **Query** (asking: what information do I need), a **Key** (stating: what I can offer, for others to match against), and a **Value** (the information it actually carries).
2. Its Query is dotted with the Key of **every** token in the sequence, including itself. The result stands for how relevant they are.
3. Softmax turns those scores into weights that add up to 1. The weighted sum of all the Values is the new representation.

**Why it is called self-attention.** Query, Key, and Value all come from the same sequence. Cross-attention is different: the Query comes from one sequence, and the Key and Value come from another. In translation, the decoder attends to the encoder output.

**Two advantages over an RNN:**

- **Long-range dependencies.** An RNN passes information along the time axis one step at a time. Two tokens far apart influence each other only after many steps, and long-range dependencies tend to fade (vanishing gradients, diluted information). In self-attention, any two tokens are compared directly by one Query-Key dot product. It takes one step, distance in the sequence does not limit it, and it captures long-range dependencies better.
- **Parallelism.** Each token's computation does not wait for the previous token's result, unlike the recursive structure of an RNN, so it can be **parallelized**. That is one of the key reasons Transformers train far faster than RNNs.

**Multi-head attention.** Query, Key, and Value are split into several groups (several "heads"). Each head computes attention on its own, and the results are concatenated. This lets the model capture relations between tokens from several angles, or subspaces, at once. One head may lean toward syntax, another toward meaning.

**The cost.** Self-attention computes the relation between every pair of tokens, which is $O(n^2)$ for a sequence of length n. The longer the context window, the faster compute and memory grow. Long-context techniques such as sparse attention and KV Cache optimization exist to deal with this problem.

## Follow-ups

**L1 (concept):** Why divide by $\sqrt{d_k}$?
→ When $d_k$ is large, the dot products grow, and softmax saturates. Almost all the weight lands on one position, and the gradient on the other positions is near zero, so the model stops learning. Dividing by $\sqrt{d_k}$ brings the scores back to a normal range. The original paper writes this scale into the formula. It is not decoration.

**L2 (engineering):** Why did multi-head attention later get variants such as GQA, grouped-query attention?
→ The inference problem with many heads is the KV cache. Each head stores its own Keys and Values, so the cache grows with the number of heads. GQA lets several Query heads share one set of Keys and Values. Quality drops a little. Memory and bandwidth drop a lot. Most current open models use GQA or something close to it. Saying this shows you have looked at a real model config, not only the 2017 paper.

**L3 (verification):** You said you tuned something about attention. What did you change? What were memory or latency before and after? How did you measure it?
→ This question is about the mechanism, and the interviewer may also check a line on your resume about inference. Name the change, such as switching to GQA or turning on FlashAttention, the before and after numbers, and the conditions: sequence length, batch size, hardware. "I optimized attention" with no numbers means it was not done. If you only ran a small local experiment, say that.

## Common pitfalls

- Reciting Query, Key, and Value as three nouns, without saying who asks, who is matched, and whose content is taken.
- Forgetting the divide by the square root of $d_k$. If you cannot say why the scores are scaled down, the answer stops at vocabulary.
- Treating training-time parallelism as if generation also skips the history. Generation still writes one token at a time.

## Evidence and sources

- [Attention Is All You Need (Vaswani et al., 2017)](https://arxiv.org/abs/1706.03762v4) — official: Query, Key, Value, scaled dot-product attention, multi-head attention, and the mask
- Evidence note: the mechanism is from that paper. The GQA tradeoff in L2 is my reading of public model configs.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Explain why the scores are divided by the square root of $d_k$, and which part of memory GQA saves
- [ ] Answer the L3 follow-up with your own numbers, or say plainly that you have not done it
