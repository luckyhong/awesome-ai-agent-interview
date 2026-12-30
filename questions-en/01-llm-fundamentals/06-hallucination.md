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
source: questions/01-llm-fundamentals/06-hallucination.md
---

# Q6. Why do large models hallucinate, and what actually reduces it?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/06-hallucination.md](../../questions/01-llm-fundamentals/06-hallucination.md)

## 30-second answer

> A hallucination is fluent, confident text that does not match the facts or the given material. The training goal is to predict the next likely token. That rewards fluent, statistically plausible language, not a built-in check that a sentence is true. Nothing removes it completely. The practical mix is RAG, so the answer can rest on retrieved material; a lower temperature, which reduces wild sampling but not a confident wrong belief; asking for citations; and alignment that rewards saying "I don't know". High-stakes use still needs a human check.

## Principle

**The cause.** An autoregressive model is trained to raise the probability of the next token given the previous text. That learns which word patterns are common. It is not a fact checker. When the question is thin, contradictory, or outside what the model saw, it still produces a fluent answer. Details such as a paper that does not exist, or a number that was never measured, can be invented because they sound right. The model does not reliably separate "I know this" from "I am continuing a plausible pattern".

**Three common shapes:**

- **Factual hallucination**: invented facts, people, events, or citations
- **Faithfulness hallucination**: material was provided, and the answer still contradicts it or stretches past it. This matters in RAG, because there is a source to check against
- **Logical hallucination**: the steps contradict each other, while the prose still sounds smooth

**What helps, and what it does not do:**

1. **RAG.** Give the model retrieved material and ask it to reason from that material. This is one of the stronger engineering tools for factual hallucination. It does not remove faithfulness errors, and a bad retrieval can make a wrong answer look sourced. See the [RAG category](../../questions/07-rag/).
2. **Lower temperature.** The model sticks closer to high-probability tokens, so wild invention drops somewhat. If the model is already confident in a wrong fact, temperature does not fix it.
3. **Citations and stated uncertainty.** Ask the model to mark sources, or to say when it is unsure. This depends on the model having been trained to admit uncertainty. Results vary.
4. **Alignment.** Reward honest uncertainty and penalize confident fabrication. This changes the model's habits more than a prompt does, and it is harder to get fully right.

**The practical target.** Hallucination is part of this training setup, not a bug in one product. The engineering goal is to push the rate and the damage down to what the use case can accept. Medical, legal, and financial decisions still need human review.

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
