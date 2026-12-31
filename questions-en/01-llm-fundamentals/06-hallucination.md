<!-- question-metadata
---
id: LLM-006
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：24 位作者 / 28 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/01-llm-fundamentals/06-hallucination.md
---
-->

# Q6. Why do large models hallucinate, and what actually reduces it?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/06-hallucination.md](../../questions/01-llm-fundamentals/06-hallucination.md)

Frequently asked in China: medium · Common wording in China: How do you reduce hallucination? When the conclusion must rest on facts, how do you stop the model from making things up?

## 30-second answer

> A hallucination is fluent, confident text that does not match the facts or the given material. The training goal is to predict the next likely token. That rewards fluent, statistically plausible language, not a built-in check that a sentence is true. Nothing removes it completely. The practical mix is RAG, so the answer can rest on retrieved material; a lower temperature, which reduces wild sampling but not a confident wrong belief; asking for citations; and alignment that rewards saying "I don't know". High-stakes use still needs a human check.

## Principle

**In one sentence.** The training goal is to predict the next token in a way that sounds right, not to guarantee that the content is true. So the model can fluently make up things that sound plausible.

**Why.** When an autoregressive language model is trained, it maximizes the probability of predicting the correct next token given the text so far. That goal learns **statistical patterns of language**: which word combinations and sentence structures are reasonable and common in the training text. It is not an explicit fact check.

So when a question was not well covered in training, or is vague or contradictory to begin with, the model still follows those patterns and writes an answer that reads fluently. Details in it, such as a citation that does not exist or a made-up number, may be invented. **The model cannot tell "I really know this" apart from "I am generating plausible-sounding content from a pattern".**

**Three common shapes:**

- **Factual hallucination**: invented facts, people, events, or citations.
- **Faithfulness hallucination**: when clear reference material exists, such as documents retrieved by RAG, the answer contradicts it or stretches past it. This matters especially in RAG, because there is a "standard answer" to check against.
- **Logical hallucination**: the reasoning contradicts itself or jumps without logic, but the wording is smooth, so it is hard to spot.

**What helps, and what it does not do:**

1. **RAG (retrieval-augmented generation).** Give the model real external material it can retrieve, so it summarizes and reasons from that material instead of relying only on knowledge stored in its parameters, which may be wrong or out of date. See the [RAG category](../../questions/07-rag/). This is one of the most effective engineering tools against **factual hallucination**, but it does not stop faithfulness hallucination.
2. **Lower the sampling temperature.** A lower temperature makes the model more likely to pick the highest-probability, more conservative output, which reduces wild invention. But when the model is already "sure" (high probability) of something wrong, lowering the temperature does not help.
3. **Ask for citations or stated uncertainty.** In the prompt, ask the model to cite a source for factual statements, and to say "not sure" when it is unsure. This depends on the model having alignment training that gives it some ability to know what it does not know. Results vary by model.
4. **Training-stage optimization.** In the alignment stage (see the [fine-tuning and alignment category](../../questions/13-fine-tuning-alignment/)), add training signals that reward honestly saying "not sure" and penalize fabrication and overconfident wrong answers. This goes deeper than a prompt-level instruction, and it is harder to get fully right.

**Conclusion.** Hallucination is an **inherent trait** of the current LLM approach, not a bug in one model, and no method can guarantee it is 100% gone. The engineering goal is to bring how often it happens, and how much damage it does, down to what a given scenario can accept. High-risk settings such as medical, legal, and financial decisions must add human review.

## Follow-ups

**L1 (concept):** If we add RAG, is hallucination solved?
→ No. RAG supplies evidence. The model can still misread or stretch that evidence. If retrieval brings back the wrong passage, the answer can be wrong and look cited. RAG lowers the rate. It does not zero it.

**L2 (engineering):** How do you measure a system's hallucination rate?
→ Build an eval set: factual questions with known answers, plus cases where you give material and check whether the answer stays inside it. Score with human labels or a calibrated LLM judge. See [LLM-as-Judge pitfalls](../../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md). A cheap extra check: sample the same question several times. If each run invents a different detail, the answer probably had no basis. A 2025 paper from OpenAI authors puts the incentive plainly: training and evals often reward guessing, and do not reward admitting uncertainty.

**L3 (verification):** What is your system's hallucination rate? On how many samples? How do you keep finding it after launch?
→ Give the eval-set size, the rate, the labeling rule, and the production backstop: citation checks, human spot checks, user reports. "We use RAG, so we basically do not hallucinate" means it was never measured.

## Common pitfalls

- Saying RAG removes hallucination. A bad retrieval can make the wrong answer look sourced.
- Treating a lower temperature as a cure. A confident wrong fact survives a lower temperature.
- Reporting that hallucination went down, without sample size, who labeled it, and what counted as a hallucination.

## Evidence and sources

- [Why Language Models Hallucinate (Kalai et al., 2025)](https://arxiv.org/abs/2509.04664) — official: hallucination is tied to training and evals that reward guessing over admitting uncertainty
- [Survey of Hallucination in Natural Language Generation (Ji et al., 2022)](https://arxiv.org/abs/2202.03629) — official: taxonomy, measurement, and mitigation
- Evidence note: the cause and the taxonomy are from those sources. The order of mitigations is my engineering judgment.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Separate factual hallucination from faithfulness hallucination
- [ ] Answer the L3 follow-up with eval-set size and the labeling rule
