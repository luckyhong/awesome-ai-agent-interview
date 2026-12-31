<!-- question-metadata
---
id: LLM-004
volume: Foundations
chapter: LLM fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-004/lab.py
asked_in_interviews: 0
source: questions/01-llm-fundamentals/04-tokenization-bpe.md
---
-->

# Q4. How does tokenization work, and is Chinese always more expensive?

`Foundations` · `Difficulty` ⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/01-llm-fundamentals/04-tokenization-bpe.md)

## 30-second answer

> Tokenizers encode text as token IDs. BPE starts from base symbols and repeatedly merges frequent adjacent pairs; inference applies learned merges. Chinese/English efficiency depends on vocabulary, corpus, model and text, so Chinese is not necessarily more expensive. Count with the target tokenizer.

## Principle

Toy corpus [abab, abab], base symbols a,b: adjacent ab occurs four times, ba twice. Merge ab into AB, each word becomes [AB,AB]; next merge yields one token per word. Training learns rules; encoding does not relearn frequencies on each sentence.

Byte-level BPE starts with bytes and can encode text losslessly. Some tokenizers add normalization, pretokenization and special tokens. Characters, UTF-8 bytes and tokens differ; emoji, code, digits and mixed text vary. Count the complete message envelope and actual tokenizer; API usage can include tools and system instructions beyond a bare string.

Compare many semantically comparable Chinese/English samples, code and tables. Record tokenizer version, tokens/character and tokens/sample rather than selecting one example.

## Runnable Lab

[Local exercise](../../labs/llm-004/lab.py)

```bash
python3 labs/llm-004/lab.py
(cd labs/llm-004 && python3 test_lab.py)
```

Standard-library byte-BPE teaching implementation with deterministic merge order and UTF-8 reconstruction, not any model vocabulary.

## Follow-ups

**L1 (concept)**：Does BPE split on spaces?
→ Not inherently. Pretokenization may use spaces; BPE learns symbol merges.

**L2 (engineering)**：How estimate context usage?
→ Encode actual input including schemas and message framing; reserve output and margin, reconcile API usage.

**L3 (verification)**：How verify Chinese efficiency?
→ Pin tokenizer, compare meaning-matched samples and report distribution/exceptions. A toy rule cannot establish it.

## Common pitfalls

- Equating UTF-8 bytes and tokens.
- Hardcoding English words and Chinese characters to prove a universal claim.
- Counting only user text.

## Evidence and sources

- [Sennrich et al. — Subword Units](https://arxiv.org/abs/1508.07909) — BPE subword approach.
- [Hugging Face — Tokenization algorithms](https://huggingface.co/docs/transformers/en/tokenizer_summary) — Algorithms and tokenization stages.

## Pass criteria

- [ ] Calculate two merges by hand.
- [ ] Run lossless byte-BPE experiment.
- [ ] Compare Chinese/English, code and emoji with a real tokenizer if available.
