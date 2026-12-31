<!-- question-metadata
---
id: CTX-006
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：30 位作者 / 33 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/10-context-engineering/06-prompt-caching.md
---
-->

# Q6. When does prompt caching really save money?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/10-context-engineering/06-prompt-caching.md](../../questions/10-context-engineering/06-prompt-caching.md)

Frequently asked in China: medium · How do you control token costs and cache hit rates?

## 30-second answer

> Prompt caching usually reuses eligible identical input-prefix computation, not semantically similar answers. Put stable instructions/tools in reusable prefixes and changing content later; supported models, settings, lifetime and minimum length affect eligibility. Savings depend on write/read/miss and output pricing; calculate from actual usage.

## Principle

![CTX-006 — principle diagram](../../assets/diagrams/en/ctx-006-cache-hit.png)

Editable source: [ctx-006-cache-hit.excalidraw](../../assets/diagrams/en/ctx-006-cache-hit.excalidraw)

Use a hypothetical unit-price model: ordinary input 1, cache write 1.25, read 0.10. A fixed 1,000-token prefix used four times:

- No caching: 4,000 units.
- One write and three reads: 1,250 + 3×100 = 1,550 (61.25% less).
- One use: 1,250 versus 1,000, 25% more.

Only prefix charges are modeled, with complete hits within lifetime; suffix/output excluded. Real APIs may have no separate write fee or different billing. Matching, breakpoints, minimum length and retention vary; this is not a pricing table.

Track actual cached, uncached and output tokens by version, tenant and time period. Never mix user data or freeze stale policies merely to improve hits. A changed prefix can miss later portions, while an eligible shorter common prefix may still hit depending on implementation.

## Runnable Lab

[Mechanism exercise: labs/ctx-006](../../labs/ctx-006/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/ctx-006/lab.py
(cd labs/ctx-006 && python3 test_lab.py)
```

Illustrative rates and counted units, not vendor billing. Run stable, drifting, single-use, expired and separate-scope cases. This toy does not simulate provider partial-prefix hits.

## Follow-ups

**L1 (concept)**: How does semantic caching differ?
→ It may reuse an answer; prefix caching reuses computation and still produces new output.

**L2 (engineering)**: Can a changed prefix partially hit?
→ If the service retains an eligible shorter matching boundary, yes.

**L3 (verification)**: How measure real savings?
→ Use billed token classes and actual requests/output; report token hit share as well as request hits.

## Common pitfalls

- Treating illustrative prices as current rates.
- Equating cache hits with correct answers.
- Mixing users to maximize reuse.

## Evidence and sources

- [OpenAI — Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) — Prefix eligibility and accounting.
- [Anthropic — Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — Breakpoints, lifetime and billing; consult actual rates.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; wording is paraphrased.

## Pass criteria

- [ ] Calculate one-use and four-use fixture cost.
- [ ] Explain access-scope boundaries even for identical text.
- [ ] Run the lab and distinguish request hits from token share.
