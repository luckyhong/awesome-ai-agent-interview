<!-- question-metadata
---
id: CTX-006
volume: Differentiators
chapter: Context engineering
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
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

# Q6. When does Prompt Caching actually save money?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-29

Chinese original: [questions/10-context-engineering/06-prompt-caching.md](../../questions/10-context-engineering/06-prompt-caching.md)

Frequently asked in China: medium · Common wording in China: How do you control token cost? Why do cache hit rates differ?

## 30-second answer

> What gets cached is **the unchanged prefix at the start of the prompt**, not the semantic similarity of the whole conversation. Put the system prompt, tool definitions, and fixed material at the front, and this turn's new user message at the back. If the prefix differs by one token, everything after it is computed again. On Anthropic, the default lifetime is about 5 minutes, a cache write costs noticeably more than ordinary input, and only a hit is cheap. If you turn caching on for something used only once, the bill may be higher. On OpenAI, supported models have it on by default, and the prefix must likewise match exactly.

## Principle

Look at the hit conditions first. The cache recognizes the unchanged prefix at the start, not whether two sentences mean similar things.

![When Prompt Caching hits](../../assets/diagrams/ctx-006-cache-hit.png)

Source: [ctx-006-cache-hit.excalidraw](../../assets/diagrams/ctx-006-cache-hit.excalidraw). The figure text is in Chinese.

Think of it like photocopying. Once the first page is set, later copies do not need to be laid out again, as long as the first page has not changed. Change one character, and that page is void.

A hit needs three things at once:

1. **The prefix is identical byte for byte.** If a timestamp, request ID, or user name is written into the system prompt, the cache almost never hits.
2. **The order is stable.** If the tool list is sorted alphabetically today and by the order tools were added tomorrow, the prefix has changed.
3. **It is still within its lifetime.** On Anthropic the default is 5 minutes, and each use extends it. You can also pay for 1 hour, with a more expensive write.

For pricing, go by the current docs. Do not memorize unit prices. When I checked the Anthropic docs on 2026-12-29, the multipliers were: a 5-minute write about 1.25 times ordinary input, a 1-hour write about 2 times, and a cache-hit read about 0.1 times. The OpenAI docs say cached input can cost as little as about 5% of the normal price, depending on the model's price list.

In engineering, I do three things first: move the unchanged content to the very front; move fields that change out of the prefix; and after launch, watch the hit rate, not whether the "caching on" switch is set.

It is not the same as semantic caching. Semantic caching says "these two sentences mean about the same, so reuse the last answer", and when it is wrong, the answer misses the question. When Prompt Caching goes wrong, it usually just misses, and the answer is still computed fresh.

## Runnable Lab

`labs/ctx-006/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** In a multi-turn conversation, why is the first turn sometimes slow and the later ones faster?
→ The first turn writes the cache. In the later turns the prefix is still there, so it is read directly. If someone changes the system prompt in between, it becomes slow again.

**L2 (engineering):** The cache hit rate is very low. What do you check first?
→ First print the prefixes of two requests and compare them. Do not blame the vendor first. The common causes are few: a time value mixed into the prefix, an unstable order of tool definitions, or two requests far enough apart that the cache expired.

**L3 (verification):** You said caching saved 40% of the cost. What is the denominator? What was the hit rate? Did you report quality as well?
→ You should be able to give the measurement window, the hit rate, how much was spent on writes and on reads, and whether answer quality suffered because you included less material for the sake of caching. Just saying "we turned caching on" does not count as having done it.

## Common pitfalls

- Assuming similar meaning is enough for a hit. The cache requires a byte-identical prefix.
- Writing a timestamp or request ID into the system prompt, so the cache almost never hits.
- Turning on long-lived caching for something used only once. The write costs more, and the bill goes up instead.

## Evidence and sources

- [Anthropic — Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — the 5-minute and 1-hour TTLs, and the write and read multipliers relative to ordinary input
- [OpenAI — Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) — prefix reuse, on by default, and caching the KV state rather than the raw text
- Evidence note: the mechanism and the multipliers are from official docs. Comparing prefixes before checking the vendor is my troubleshooting order.

## Pass criteria

- [ ] Explain, with the book closed, that what is cached is the prefix, not semantic similarity
- [ ] Give an example where turning caching on made things more expensive
- [ ] Answer L3 with the hit rate and measurement window of your own system
