---
id: AGT-007
volume: Foundations
chapter: Agent fundamentals
tracks: [agent, application]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：20 位作者 / 23 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/03-agent-fundamentals/07-what-is-an-agent.md
---

# Q7. What is an AI Agent, really? How is it different from a chatbot or RPA?

`Foundations` · `Difficulty` ⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/03-agent-fundamentals/07-what-is-an-agent.md](../../questions/03-agent-fundamentals/07-what-is-an-agent.md)

Frequently asked in China: medium · Common wording in China: How do you understand an Agent? How is it different from one ordinary model call?

## 30-second answer

> An AI Agent is a system that **senses the environment, decides, and acts** to finish a goal. The key trait is autonomous decision: it does not follow a script written in advance. At runtime it decides the next step — whether to use a tool, which one, whether to ask one more question. A chatbot usually does one question and one answer: it generates text. An Agent can **take a real action** (call a tool, operate a system, run code) and change the outside world. RPA (robotic process automation) replays a **fixed flow a person recorded**. An Agent's path is **chosen by the model at runtime**, so it can handle open tasks whose path is not known in advance.

## Principle

Two words first. An LLM, a large language model, continues text from what came before. An API is an entry point one program leaves for another program to call.

**Autonomy is the core of the word.** The test is not "does it use a large model". The test is "who decides the next step at runtime". A program that always calls a few APIs in a fixed order is still a Workflow, even if an LLM writes one of the strings. See [04-agent-vs-workflow.md](../../questions/03-agent-fundamentals/04-agent-vs-workflow.md). When not to use an Agent is in that same question. The other way around: a small system that changes strategy from feedback — search missed, so it retries with another keyword; one plan failed, so it tries another — already has the core Agent trait.

**Chatbot vs Agent: can it do the thing?** A chatbot's output stops at **generated text**. It can answer and advise. It cannot book the ticket or change the database row for you. An Agent's output includes **action**, through tool calling (Function Calling; see the [tool-use category](../../questions/05-tool-use-function-calling/)). A chatbot talks. An Agent talks and acts, and it decides what to do.

**RPA vs Agent: recorded path, or a path chosen at runtime?** Classic RPA records a person's steps — click this button, fill this field, submit — then replays them byte for byte. A small UI change can break the script. It is fixed automation without understanding. An Agent uses the model's reading of the current situation to choose the next operation, so it can adapt when a page changes. The cost is that it is usually less predictable than a deterministic script. RPA fits flows that barely change, such as reconciliation or bulk data entry. An Agent fits flows that need judgment.

**A three-part check I use in interviews.** When someone asks "is this an Agent?", check three things: (1) is the next step decided at runtime; (2) can it act, not only generate text; (3) is the decision based on the current state, rather than a recorded script. All three: a full Agent. Only some of them: call it a Workflow, a chatbot, or ordinary automation. Do not force the word Agent onto everything.

## Follow-ups

**L1 (concept):** A system that always calls one fixed tool, with no branch. Is that an Agent?
→ No. That is a function with a wrapper. It starts to look like an Agent when it decides whether to call, how many times, and what to do on failure.

**L2 (engineering):** An RPA vendor says they added a large model, so now it is an Agent. How do you push back?
→ Ask who owns the path. If a recorded script still replays and the model only reads a field, the path is still human-made. That is RPA with a model attached. If the model can change the operation order when the page changes, then you can talk about an Agent. Do not argue the label. Ask one question: when the flow changes, does a person have to re-record it?

**L3 (verification):** On your resume this is an "Agent". Where does the autonomy show up? Give one time it took a path you did not expect.
→ This is a verification question. Someone who built it can name the unexpected path and how they contained it. Someone who only memorized the definition gets stuck. Prepare a real case.

## Common pitfalls

- Treating "it uses a large model" as enough to be an Agent. If the path is fixed and the model only fills in a sentence, it is a Workflow.
- Calling a chatbot an Agent. If it calls no tools and changes no outside state, it is still a chatbot.
- Writing Agent on the resume, then being unable to describe one time it changed course on its own.

## Evidence and sources

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — official: an Agent is a system where the model dynamically directs its own process and tool use
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — official: a system that completes tasks for the user, and can stop and hand control back when it fails
- Evidence note: the definition has two official sources. The RPA contrast is my own interview wording.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Use the three-part check on any system, and name the missing part
- [ ] Answer the L3 follow-up with numbers from your own project
