<!-- question-metadata
---
id: AGT-008
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/agt-008/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：26 位作者 / 29 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/08-intent-recognition-and-routing.md
---
-->

# Q7. How do you do intent recognition and routing? What if a request falls outside the preset intents?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/03-agent-fundamentals/08-intent-recognition-and-routing.md](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md)

Frequently asked in China: medium · Common wording in China: How do you classify intents? What if one sentence has two intents? What if a request falls outside the preset intents?

## 30-second answer

> First decide which kind of task the user wants done, then send the request to the matching path. Use rules first where rules can decide correctly. Where rules cannot tell, use a small model to classify. The classification result must be one of the intents in a table written in advance. If one sentence has two intents, split them or ask a follow-up question first. Do not push them into the same path. If a request falls outside the table, ask for clarification or hand it to a person. Do not let the model invent a new intent on the spot. Routing decides "who handles this". It does not mean "hand the whole job to one big Agent".

## Principle

Look at the split first. A sentence comes in. First decide which kind of task it is, then decide which processing chain it goes to.

![Intent recognition and routing](../../assets/diagrams/agt-008-intent-routing.png)

Source: [agt-008-intent-routing.excalidraw](../../assets/diagrams/agt-008-intent-routing.excalidraw). The figure text is in Chinese.

Intent recognition means putting a label on the user's sentence. Routing means choosing, by that label, which processing chain comes next. Anthropic describes Routing as a kind of Workflow: classify first, then hand off to a more specialized next step. Without this step, a prompt tuned for refunds would be used to answer completely unrelated questions.

```mermaid
flowchart LR
    U[User sentence] --> R{Can rules decide correctly?}
    R -->|yes| T[Intent table]
    R -->|no| M[Small-model classification]
    M --> T
    T -->|matches one intent| P[Matching processing chain]
    T -->|several intents| C[Split or ask a follow-up]
    T -->|outside the table| H[Clarify or hand to a person]
```

Three common layers, from lowest cost to highest:

1. **Rules.** Keywords, the format of an order number, the button the user clicked to get here. Fast, and easy to inspect. They easily miss colloquial phrasing and typos.
2. **Small-model classification.** Used when the rules are not confident. The output must be a label from the intent table, plus an "unsure" option.
3. **Large model.** Kept for understanding and generation after classification. Do not have a large model classify, do the task, and explain all at once from the start. When something goes wrong, you cannot tell which layer failed.

How to know the classification is right: take a batch of sentences with labeled intents, look at the share classified correctly, and look separately at two kinds of error. One is a request that should have gone to a person but was sent into the automated flow. The other is two intents merged into one. Reporting only one overall accuracy hides both kinds.

When the user's wording is outside the preset range, the system needs a way out. It can ask a follow-up such as "Do you want a refund, or to check the delivery?", or hand the request to a person. Do not force an unseen request into the closest intent just to look smart.

The boundary with an Agent: if the path after classification is fixed, this is a Workflow. If after classification the model still decides for itself what to look up next and what to call, that part is an Agent. See [AGT-004](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md).

## Runnable Lab

`labs/agt-008/lab.py` has no dependencies. The rules recognize only refunds and delivery. When two intents appear together, it does not pick a side. It requires a follow-up question first. Sentences outside the table go to a person.

Guess first: where does `退款之后快递到哪了` ("After the refund, where is my package?") end up? Guess, then run.

## Follow-ups

**L1 (concept):** Does intent recognition have to use a large model?
→ No. If the entry points are clear and there are few categories, rules are enough. A large model suits wording that rules cannot cover. Explain how you layer the system first, then talk about the model.

**L2 (engineering):** What do you do with colloquial phrasing, typos, or an unclear intent?
→ First do very light cleanup, such as removing extra spaces. If it is still unclear, ask a follow-up question. Do not guess. With several intents, either split them into two separate handlings, or ask the user which one to handle first. The classification model must be allowed to output "unsure".

**L3 (verification):** What share of intents does your live system classify correctly? What is the denominator? What share of requests falls outside the table? After a misclassification, how is the user put right?
→ Only if you can give the sample size, the labeling method, the share outside the table, and how one misclassification was handled, have you done this. If you only say "we used a large model for intent recognition", the next question will be what happens when it classifies wrong.

## Common pitfalls

- Sending every request to a large model for classification first, including the ones rules can decide. It is slower and harder to inspect.
- One sentence has two intents, and the system handles only one. The user assumes the other was handled too.
- No "unsure" option and no handoff to a person. Requests outside the table are pushed into the closest intent.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — official: Routing classifies first, then hands off to specialized next steps; in customer service, refunds, technical support, and so on go to different flows
- [LangChain4j introduction](https://docs.langchain4j.dev/intro/) — official: classification and routing are common building blocks for sending tickets or requests to different processing paths
- The frequency basis for the Chinese interview wording is in [interviews/china-hot/SOURCES.md](../../interviews/china-hot/SOURCES.md). The wording is a paraphrase, not a verbatim interview report
- Evidence note: classifying first and then routing has official sources. Layering rules, a small model, and a large model is common engineering practice. The specific thresholds should be set from your own labeled set.

## Pass criteria

- [ ] Say, with the book closed, the three layers: rules, small model, and the way out for requests outside the table
- [ ] Explain how several intents and requests outside the table are each handled
- [ ] Run the Lab, and explain why it does not pick a side when two intents appear together
- [ ] Answer L3 with numbers from your own labeled set, or say honestly that you have not measured it yet
