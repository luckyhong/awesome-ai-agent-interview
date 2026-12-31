<!-- question-metadata
---
id: TOL-002
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-30
half_life_days: 180
asked_in_interviews: 0
source: questions/05-tool-use-function-calling/02-tool-schema-design.md
---
-->

# Q2. How do you design a good tool schema, so the model does not pick the wrong tool or fill in wrong arguments?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-30

Chinese original: [questions/05-tool-use-function-calling/02-tool-schema-design.md](../../questions/05-tool-use-function-calling/02-tool-schema-design.md)

## 30-second answer

> The core principles are the same as writing good API docs for human developers. **The tool description should say clearly what it does and when to use it.** A description of the function is not enough. It also needs the boundaries of where it applies, especially how it differs from similar tools. **Argument names should be clear in meaning**, with no abbreviations or ambiguity. **Use an enum where an enum fits**, instead of letting the model write a free string, which cuts format errors and invalid values. **Keep the tool at a sensible size.** Do not build one all-purpose tool that tries to cover everything, because the model has trouble understanding what it will actually do. And do not split so finely that the model needs several calls to finish one simple intent, which raises both the chance of errors and the latency.

## Principle

Look at the figure first. The description should say when to use the tool and when not to. Do not make the model guess the arguments. Keep the size just right.

![A tool schema should state its boundaries](../../assets/diagrams/tol-002-schema.png)

Source: [tol-002-schema.excalidraw](../../assets/diagrams/tol-002-schema.excalidraw). The figure text is in Chinese.

**1. The description should say when to use the tool, not only what it can do.** Many tool descriptions only state the function ("look up a user's orders") and leave out the boundary ("only orders from the last 90 days; older orders need the separate archive lookup tool"). When the model chooses among several tools with similar functions, a missing boundary is a common reason it picks the wrong one. A good description answers two things clearly: what problem this tool solves, and when it applies compared with similar tools.

**2. Argument names and types should be precise.** Use full, unambiguous words for argument names (`start_date` is better than `sd`). Define types precisely: for dates, state one format, such as ISO 8601, instead of letting the model guess. Wherever an enum can limit the allowed values, use one. For example, a status field can be `["pending", "completed", "cancelled"]` instead of a free string. This is not only about helping the model make fewer mistakes. It is also where constrained decoding can take effect directly: an enum field can be enforced at the structured-output level, while a free string field depends entirely on the model filling it in correctly.

**3. Keep the tool at a sensible size:**

- **Too coarse** (one tool packed with many optional arguments to cover every case): the model has trouble deciding which arguments to fill and which to leave empty, so it makes mistakes more easily. It also gets in the way of fine-grained permission control. When one tool can do too many things, it is hard to open only part of it.
- **Too fine** (one natural user intent split into several separate tools that must be called in order): the model needs several calls and several decisions to finish one simple intent. Each one is a chance to go wrong, so the accumulated error rate goes up, and latency grows for no good reason.

My test: **one tool should match one independent operation that a developer can describe in one sentence.** If explaining the tool takes a complicated conditional sentence like "first… then… if…", the size usually needs to be redesigned.

**4. The format of the return value needs design too.** The Observation a tool returns to the model also deserves care in format and level of detail. If the return is too wordy, for example the full raw API response passed back untouched, it takes up a lot of context, and the model has to pull the useful information out of the noise itself. The return should contain the key fields the model actually needs for its next decision, in a structured, concise format.

**5. Keep improving it from real call logs.** Look at real cases where the model picked the wrong tool or filled in wrong arguments. Work back to whether the description was unclear, or the boundaries between similar tools were not drawn. Then fix the schema where it matters. This is the same engineering method as iterating on a system prompt (see [system prompt design](../../questions/02-prompt-engineering/04-system-prompt-design.md)).

## Follow-ups

**L1 (concept):** How long should a tool description be?
→ Long enough that a new colleague who reads it knows when to use the tool. Too short, and the model guesses. Too long, and it burns tokens and buries the point. I usually keep it to three to five sentences: what it does, when to use it, when not to use it, and what it returns.

**L2 (engineering):** Two tools overlap, and the model keeps picking the wrong one. What do you change first?
→ First see whether they can be merged, with an argument to tell the cases apart. If they cannot be merged, have the descriptions name each other: "for the last 90 days use me; for anything older, use the archive lookup". Adding examples comes last. If you reverse that order, the examples pile up and the boundary stays blurry.

**L3 (verification):** Which tool description did you change? What was the wrong-tool rate before, and after? How did you measure it?
→ This checks whether you have a habit of evaluating. If you can give the numbers before and after, and the size of the test set, you really iterated. If you can only say "descriptions should be clear", that is memorized.

## Common pitfalls

- The description states the function but not when not to use the tool. Two similar tools then compete.
- Argument names use abbreviations, dates have no stated format, and status fields are left as free strings.
- One all-purpose tool with a dozen optional arguments, or one action split into three steps that must be called in a row.
- Passing the downstream raw response back into context as a whole. The model has to find the fields in the noise itself.
- When the model picks wrong, only adding examples instead of fixing the boundary first. The examples pile up and the boundary stays blurry.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — official: the tool interface (ACI) deserves as much care as a human-computer interface; design that prevents mistakes
- [Anthropic — Introducing advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use) — official: Tool Use Examples, the official way to add call examples for complex arguments
- Evidence note: the principles for descriptions and examples have official sources. Putting merging ahead of adding examples is my own experience.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Take a bad schema and fix it on the spot, explaining the reason for each change
- [ ] Answer the L3 follow-up with numbers from your own project
