<!-- question-metadata
---
id: LLM-005
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
source: questions/01-llm-fundamentals/05-pretrain-sft-alignment.md
---
-->

# Q5. What stages does large-model training usually have, and what problem does each stage solve?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/05-pretrain-sft-alignment.md](../../questions/01-llm-fundamentals/05-pretrain-sft-alignment.md)

## 30-second answer

> Training a mainstream large model usually has three stages. **Pre-training**: self-supervised "predict the next token" on a huge, varied collection of unlabeled text, so the model learns the patterns of language and knowledge about the world. This stage uses the most compute and the most data. **Supervised fine-tuning (SFT)**: continue training on high-quality "instruction and answer" pairs, built by people or partly by people, so the model learns to understand and follow instructions instead of only continuing text. **Alignment (such as RLHF or DPO)**: adjust the model further with human preference data, so its output better matches the values and style people expect (helpful, harmless, honest), and produces fewer harmful or unwelcome outputs. The three stages run in order, and each builds on the one before.

## Principle

**Pre-training.** At this stage the model cannot yet "understand an instruction and answer as asked". The training goal is simply "given the text so far, predict the next token" (autoregressive language modeling). The data is a huge amount of unlabeled text: web pages, books, code. The main result is that the model broadly absorbs language structure, factual knowledge, and patterns of reasoning. But at this point the model is more like a text-continuation machine. Give it a question, and it may continue with more similar questions instead of answering, because "a question followed by another question" is also a common pattern in the training data. Pre-training uses the most compute and the largest data of the three stages. It usually needs a large distributed training cluster running for weeks to months.

**Supervised fine-tuning (SFT).** The pre-trained model is trained further on "instruction and high-quality answer" pairs, labeled by people (or generated with help from a stronger model and then reviewed by people). The scale is much smaller than pre-training, usually a few thousand to a few hundred thousand carefully built examples. The goal is to teach the model to recognize that this is an instruction or a question, and to give a direct, helpful answer as the instruction asks, instead of simply continuing the text. After SFT the model has a basic ability to follow instructions. Many early open models were released at the SFT stage.

**Alignment.** Even after SFT, the model may still produce output that is not safe enough, not helpful enough, or not in the style people prefer. The alignment stage uses human judgments about which model outputs are better ("answer A is better than answer B") to improve the model further. Common methods are RLHF (train a reward model, then optimize with reinforcement learning) or the simpler DPO (direct preference optimization). See the [fine-tuning and alignment category](../../questions/13-fine-tuning-alignment/). This stage makes the model's output better match the standards people expect, such as helpful, harmless, and honest.

**How the three stages relate.** Think of it as: first let a person read widely and build a base of knowledge (pre-training), then teach them how to answer specific questions as asked (SFT), and finally polish how they answer so people are more satisfied (alignment). A later stage does not overturn the earlier one. It shapes behavior further on top of it. If the model lacks knowledge or ability after pre-training, the later two stages cannot create it from nothing. Alignment changes how the model expresses itself and what it chooses. It cannot create knowledge the model did not learn in pre-training.

## Follow-ups

**L1 (concept):** Why not skip pre-training and train from scratch on instruction data?
→ The scale is wrong. Instruction data is usually a few thousand to a few hundred thousand examples. Pre-training text is on the order of trillions of tokens. Language ability and world knowledge grow during pre-training. SFT only teaches the model how to use that ability to answer questions. Without the foundation, the later two steps have nothing to work with.

**L2 (engineering):** How do RLHF and DPO differ? Which is popular now?
→ RLHF first trains a reward model, then optimizes with reinforcement learning (the PPO family). The pipeline is long and hard to tune. DPO writes the preference directly as a classification loss, with no reward model and no sampling, so it is simple and stable, and the open-source community uses it a lot. Later, reasoning models applied reinforcement learning to "learning to think in long chains", and RL now carries more weight in post-training than it did a few years ago. The three-stage skeleton has not changed. The methods in the third stage keep changing.

**L3 (verification):** Have you done fine-tuning? How much data? How did you prove it got better after training, and what was the baseline?
→ Key points: state the amount and source of the data clearly (labeled by you, distilled, or a public set). The evaluation has a fixed test set and a baseline version, and the metrics have concrete numbers. If you only say "it improved a lot after fine-tuning", the interviewer assumes you never measured it. If you never trained a model, say clearly which layer you worked on. Prompt engineering and fine-tuning are different things. Do not mix them up.

## Common pitfalls

- Saying the three stages can be reordered freely. SFT builds on the pre-trained ability to continue text, and alignment then changes how the model speaks.
- Describing alignment as "teaching knowledge again". This stage changes preferences and safety behavior. It does not pour a knowledge base in.
- Calling prompt engineering fine-tuning in an interview. If you did not train the parameters, do not say you did fine-tuning.

## Evidence and sources

- [Training language models to follow instructions with human feedback (Ouyang et al., 2022)](https://arxiv.org/abs/2203.02155) — official: the InstructGPT paper, the classic source for the three stages of SFT + RLHF. The figure that a 1.3B aligned model beat the 175B raw model in human evaluation comes from this paper
- [Direct Preference Optimization (Rafailov et al., 2023)](https://arxiv.org/abs/2305.18290v3) — official: the original DPO paper, preference optimization without a reward model
- Evidence note: the three-stage process and the RLHF/DPO difference are from official sources. "RL carries more weight" is my observation of the industry, and is the author's inference.

## Pass criteria

- [ ] Say, with the book closed, what problem each of the three stages solves
- [ ] Explain that RLHF and DPO differ in whether a separate reward model is needed
- [ ] Answer the L3 follow-up with your own data size and baseline, or say plainly that you have not trained a model
