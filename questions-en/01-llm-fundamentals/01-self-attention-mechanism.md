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

# Q1. How does self-attention in a Transformer work?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/01-self-attention-mechanism.md](../../questions/01-llm-fundamentals/01-self-attention-mechanism.md)

## 30-second answer

> Self-attention lets each token look at every other token in the sequence and give them different weights. The model builds three vectors for each token: a Query (what I am looking for), a Key (what I am), and a Value (the information I carry). It dots the Query with every Key, turns those scores into weights with softmax, and takes a weighted sum of the Values. That is how the model can connect tokens that are far apart. An RNN has to pass information step by step, and the signal fades with distance. Attention can also run in parallel during training, because one token's score does not wait on the previous token's result.

## Principle

Three words first. A token is a piece of text the model reads and writes. It may be a word, a character, or half a word. The next lesson explains how text is split. Softmax turns a list of scores into weights that add up to 1. An RNN is an older model that reads text one step at a time.

**Query, Key, and Value.** For each token, the model learns three vectors. The Query asks what this token needs. The Key says what this token can offer, so others can match against it. The Value is the content that gets pulled in if the match is strong. To build a token's new representation, the model dots its Query with the Key of every token, including itself. Softmax turns those dots into weights that add up to 1. The weighted sum of the Values is the new representation. In plain terms, each token absorbs information from the rest of the sequence, in proportion to how relevant each piece is.

**Why it is called self-attention.** Query, Key, and Value all come from the same sequence. Cross-attention is different: the Query comes from one sequence, and the Key and Value come from another. In translation, the decoder attends to the encoder output.

**Compared with an RNN.** An RNN passes information along the time axis one step at a time. Two distant tokens influence each other only after many steps, and the signal can fade. In self-attention, any two tokens are one dot product apart, so distance in the sequence is not a chain of steps. During training, each token's attention can be computed without waiting for the previous token. That parallelism is a large part of why Transformers train faster than RNNs. Generation is still one token at a time. Parallel training does not mean the model ignores history when it writes the next token.

**Multi-head attention.** The model does not compute one set of Query, Key, and Value. It splits them into several heads, runs attention in each head, and concatenates the results. Different heads can pick up different relations, such as syntax in one head and meaning in another, instead of using a single similarity score.

**The cost.** Self-attention compares every token with every other token, which is $O(n^2)$ in the sequence length. A longer context window makes both compute and memory grow quickly. Sparse attention and KV-cache work exist because of this cost. The $O(n^2)$ figure is the naive attention compute. The KV cache itself grows linearly with sequence length. Those are two different bills. See the context-window question.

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
