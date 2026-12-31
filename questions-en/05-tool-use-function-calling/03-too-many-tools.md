<!-- question-metadata
---
id: TOL-003
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/tol-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：16 位作者 / 18 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/05-tool-use-function-calling/03-too-many-tools.md
---
-->


# Q3. What if an agent has too many tools to select reliably?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/05-tool-use-function-calling/03-too-many-tools.md](../../questions/05-tool-use-function-calling/03-too-many-tools.md)

Frequently asked in China: low · How do you manage dozens of similar tools?

## 30-second answer

> First filter tools by authorization, then by relevance. Smaller candidate sets may save context but can omit the right tool, so tokens are not enough. Use domain routing, description retrieval or scoped modules, with an uncertainty and re-search path. Multiple agents are justified only when independent boundaries help.

## Principle

A course service may offer progress, certificate, exam and access checks. Certificate questions often require exam information too.

| Approach | Use when | Added risk |
|---|---|---|
| Domain routing | Clear domains and entry points | Wrong route drops tools |
| Description retrieval | Large catalog and diverse phrasing | Top-K misses and similarity confusion |
| Separate module/agent | Access or specialist context needs isolation | Handoff errors, cost and observability |

Candidate selection and execution are different layers: retrieve candidates from the authorized registry; the model proposes a call; the application rechecks access and arguments. Retrieving a description grants no permission.

Measure candidate recall and end-to-end completion. For multi-tool tasks, also measure whether every necessary tool is available. Empty or tied candidates should lead to clarification or a broader authorized search.

Suppose 92 of 100 hypothetical single-tool tasks contain the correct tool in Top-3, and 85 select correctly overall. Recall is 92%; accuracy is 85%; conditional accuracy is 85/92. This illustration does not establish an optimal K.

## Runnable Lab

[Mechanism exercise: labs/tol-003](../../labs/tol-003/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/tol-003/lab.py
(cd labs/tol-003 && python3 test_lab.py)
```

A fixed keyword selector and small catalog, not an LLM benchmark. Compare all tools and the correct domain; deliberately use the wrong domain to drop the needed tool. Ties return clarify, zero matches return no_match, and unauthorized entries are excluded. No artificial penalty is introduced to fabricate a model effect.

## Follow-ups

**L1 (concept):** How many tools warrant filtering?
→ No universal threshold. Observe definition tokens, candidate recall, errors and latency.

**L2 (engineering):** What if the needed tool is missing?
→ Allow bounded wider retrieval or clarification and retain common authorized tools. Abstain rather than execute a merely similar option.

**L3 (verification):** How do you compare filtering?
→ Use the same labeled tasks and model. Report size, misses, selection, completion and input tokens; distinguish retrieval misses from selection errors.

## Common pitfalls

- Forcing the first candidate even when all scores are zero.
- Granting access to retrieved tools.
- Passing vendor token savings off as local measurements.

## Evidence and sources

- [Anthropic — Advanced tool use](https://www.anthropic.com/research/advanced-tool-use) — Case studies of deferred tool loading and usage examples.
- [Claude — Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — Official deferred discovery mechanism; metrics here are teaching recommendations.
- See the [China interview source notes](../../interviews/china-hot/SOURCES.md) for sample scope; question wording is paraphrased.

## Pass criteria

- [ ] Distinguish wrong selection from dropped candidates.
- [ ] Run normal, wrong-domain and unmatched lab cases.
- [ ] Design recall evaluation with multi-tool dependencies.
