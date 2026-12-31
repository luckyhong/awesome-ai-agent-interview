<!-- question-metadata
---
id: EVL-004
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/11-evaluation-observability/04-traditional-nlp-metrics.md
---
-->

# Q4. What do BLEU, ROUGE and perplexity measure? Are they still useful?

`Differentiators` · `Difficulty` ⭐⭐ · `Track` agent / application / fde / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/04-traditional-nlp-metrics.md](../../questions/11-evaluation-observability/04-traditional-nlp-metrics.md)

## 30-second answer

> BLEU compares translation to references using clipped n-gram precision and brevity penalty. ROUGE is a summary-overlap family; ROUGE-N often reports reference coverage, along with precision/F1 variants. Perplexity measures model probability of observed token sequences. These are useful controlled regression signals, not substitutes for factual, evidence-based or task-outcome evaluation.

## Principle

“A certificate requires an exam” and “A certificate does not require an exam” overlap heavily yet disagree. Surface overlap is not semantic truth.

Let reference tokens be [complete, course, exam] and candidate [complete, course]. Two unigrams overlap: clipped precision 2/2=1 and ROUGE-1 recall 2/3. BLEU-1 additionally applies BP=exp(1−3/2)≈0.607. Standard BLEU combines multiple n-gram orders at corpus level; state smoothing and implementation for short sentences.

Perplexity = exp(−mean log p(token)) for comparable autoregressive scoring, tokenization and context. Two probabilities of 0.5 give PPL=2, not factual correctness. Different tokenizers and context/scoring choices prevent direct comparison.

Select metrics by task: overlap for translation/summary regressions, fields/rules for structured tasks, evidence fidelity for grounded QA and actual outcome/forbidden effects for agents.

## Follow-ups

**L1 (concept)**: How do denominators differ?
→ BLEU precision uses candidate n-grams; ROUGE-N recall uses reference n-grams, with precision/F1 variants.

**L2 (engineering)**: Why can a zero BLEU be semantically correct?
→ Paraphrases/short answers can have no higher-order overlap; state smoothing and task.

**L3 (verification)**: How report perplexity?
→ Fix tokenizer, corpus, scoring window and masks; don't claim task correctness.

## Common pitfalls

- Using ROUGE to establish truth.
- Comparing PPL across tokenizers.
- Omitting tokenization/smoothing details.

## Evidence and sources

- [BLEU (Papineni et al., 2002)](https://aclanthology.org/P02-1040/) — Clipped precision, brevity penalty and corpus measure.
- [ROUGE (Lin, 2004)](https://aclanthology.org/W04-1013/) — Original summarization overlap metrics.
- [Transformers — Perplexity](https://huggingface.co/docs/transformers/perplexity) — Autoregressive perplexity and fixed-window scoring.

## Pass criteria

- [ ] Calculate precision, recall, BLEU-1 and PPL.
- [ ] Give a high-overlap contradiction.
- [ ] Choose metrics for three task types.
