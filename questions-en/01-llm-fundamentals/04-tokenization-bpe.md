<!-- question-metadata
---
id: LLM-004
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
lab: labs/llm-004/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/04-tokenization-bpe.md
---
-->

# Q4. How does tokenization work, and why does the same content often use more tokens in Chinese than in English?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/01-llm-fundamentals/04-tokenization-bpe.md](../../questions/01-llm-fundamentals/04-tokenization-bpe.md)

## 30-second answer

> A model does not read characters directly. Text is first split into tokens, which may be a whole word, a piece of a word, or a single character. Each token is then mapped to an integer id. Most large models build that vocabulary with BPE, byte-pair encoding, or a close variant. They start from characters or bytes, count the most frequent adjacent pairs in the training text, and keep merging those pairs into new tokens until the vocabulary reaches the target size. Chinese often uses more tokens because the merge rules were learned mostly from English text. Common English words and roots become one token. Chinese is often split by character or by a short piece, so the same meaning produces a longer token sequence.

## Principle

**Why tokenize at all.** The model predicts the next token from the tokens before it. Raw text has to become a sequence from a finite vocabulary. Character-level modeling keeps the vocabulary small, but the sequence gets very long. Whole-word modeling makes the vocabulary huge, and a word the model never saw has no entry. Subword tokenization sits between the two. Common words stay whole. Rare or new words are broken into smaller pieces that the vocabulary already has. The vocabulary stays bounded, and the model can still represent text it did not see in training.

**How BPE builds the vocabulary:**

1. Start with the basic characters or bytes.
2. Count every adjacent pair in the training text. Merge the most frequent pair into a new token.
3. Repeat until the vocabulary reaches the chosen size, often tens of thousands to a bit over a hundred thousand.

The merges come from corpus statistics, not from hand-written grammar. The language mix of that corpus decides which languages tokenize efficiently.

**Why Chinese often costs more.** If the BPE training text is mostly English, which was true of many early open models, the frequent pairs that get merged into long tokens are English words and roots. Chinese character combinations show up less often, so they are less likely to be merged the same way. The same meaning then becomes a longer token sequence in Chinese. That hits two places: inference cost, when billing is by token, and effective context, because the same token window holds less Chinese text. Many later models, including a number of Chinese models, put more Chinese text into vocabulary training and added Chinese merges. The gap is smaller than it was. It is not gone. The only reliable number is the one you get by running your own text through the tokenizer of the model you will actually call.

## Runnable Lab

`labs/llm-004/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

The Lab is a toy counter: English by word, Chinese by character. It only shows that the same meaning, split differently, produces a different count. It is not any vendor's real BPE tokenizer. To estimate tokens for your own project, run real text through the target model's tokenizer.

## Follow-ups

**L1 (concept):** Besides BPE, what other tokenizers are there?
→ WordPiece, used by BERT, merges by likelihood gain rather than raw frequency. Unigram starts from a large vocabulary and deletes entries; SentencePiece often uses it for languages without spaces. Byte-level BPE works on bytes, so every character can be represented and there is no out-of-vocabulary character. The Hugging Face tokenizer summary compares these.

**L2 (engineering):** Is the Chinese token penalty still serious?
→ Less than a few years ago. Early tokenizers trained mostly on English often split Chinese into small pieces. Later models enlarged the vocabulary and raised the share of Chinese text, so a character or a common phrase more often fits in one token. The gap depends on the model. Do not recite a fixed ratio. Run your real text through that model's tokenizer.

**L3 (verification):** Have you estimated the token cost of your own project? Roughly how many Chinese characters make one token? How did you measure it?
→ Name the tokenizer, the sample, the average characters per token, and the monthly cost that follows. "One Chinese character is one token" is a slogan. "I ran 500 real tickets and got 1.6 characters per token" is a measurement. The 1.6 is an example of the shape of the answer, not a number to memorize.

## Common pitfalls

- Treating the toy Lab's character count as a real model's token count.
- Saying one Chinese character is one token. Tokenizers differ. Measure on the model you will use.
- Talking only about vocabulary size, and not about cost or how much text fits in the context window.

## Evidence and sources

- [Neural Machine Translation of Rare Words with Subword Units (Sennrich et al., 2016)](https://arxiv.org/pdf/1508.07909) — official: the paper that brought BPE into tokenization
- [Hugging Face docs: Tokenization algorithms](https://huggingface.co/docs/transformers/en/tokenizer_summary.md) — official: BPE, Unigram, WordPiece, and SentencePiece
- Evidence note: the algorithm definitions are from those sources. The note on Chinese token efficiency is my observation. Measure it on your model.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Explain why BPE merges the most frequent adjacent pair first
- [ ] Name the tokenizer and the sample you used to measure your own text
