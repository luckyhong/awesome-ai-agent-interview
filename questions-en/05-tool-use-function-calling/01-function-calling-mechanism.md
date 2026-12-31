---
id: TOL-001
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：14 位作者 / 14 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/05-tool-use-function-calling/01-function-calling-mechanism.md
---

# Q1. How does Function Calling actually work?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-18

Chinese original: [questions/05-tool-use-function-calling/01-function-calling-mechanism.md](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md)

Frequently asked in China: low · Common wording in China: How does the model decide which tool to call? Does the model run the tool itself, or does the runtime outside it?

## 30-second answer

> You describe each tool as structured data: name, what it does, and a JSON Schema for the arguments. That description goes to the model with the request. If the model decides the task needs a tool, it does not write a normal sentence. It writes a structured call that matches the schema: which tool, which arguments. **Your application code** parses that call and runs it. The model itself does not go on the network or execute code. The result comes back as the next input, and the model decides again. From start to finish the model only chooses the tool and the arguments. Execution and side effects happen outside the model.

## Principle

Look at the figure first. Four steps. If the task is not done, the result goes back to step 2. Step 3 is the one that matters: your code runs the tool, not the model.

![Function Calling, four-step round trip](../../assets/diagrams/tol-001-function-calling.png)

Source: [tol-001-function-calling.excalidraw](../../assets/diagrams/tol-001-function-calling.excalidraw). The figure text is in Chinese.

**The four steps:**

1. **Register the tools.** Describe each tool in a standard format, usually JSON Schema: name, a short description of what it does and when to use it, and the arguments (name, type, required or not, range or enum).
2. **The model decides.** Those definitions are placed in the model's input. APIs use different fields, but the model sees the structured description. From the task and the descriptions, it decides whether to call a tool, which one, and with which argument values. It uses structured output / constrained decoding (see [structured output](../../questions/02-prompt-engineering/03-structured-output.md)) to emit a valid call.
3. **The application runs it.** The model's output **does not run by itself**. Application code reads the tool name and arguments, finds the real function or API, and calls it. The model does not see that implementation. The same tool description might hit a database, send HTTP, or only print a log line.
4. **The result comes back.** The observation is formatted and added to the next input. The model may answer, or it may call another tool.

**Why the model decides and does not execute.** This is a safety and architecture boundary. **Every operation with a side effect stays in application code you control.** You can add validation, permission checks, or a human confirmation before anything runs. You do not have to trust the model to "not do the wrong thing". That is also why schema checks before a call, in [avoiding loops and hallucinated tools](../../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md), are possible: the check sits after the model output and before execution, in code you own.

## Follow-ups

**L1 (concept):** Is the model really "calling" a function?
→ No. The model only emits structured text that names a tool and arguments. Your code executes it. Once that sentence is clear, a lot of safety questions get easier.

**L2 (engineering):** One response asks for three tools. How do you run them, and how do the results go back?
→ Check dependencies first. Independent calls can run in parallel. Dependent calls run in order. Every result must come back, matched to its call. Miss one, and the next request errors. I do not parallelize writes with side effects. If the order is wrong, debugging gets ugly.

**L3 (verification):** In your project, what was the argument-error rate for tool calls? How did you bring it down? Did you turn on strict mode?
→ If you cannot give an error rate, you did not measure it. If strict mode is on, say what it fixes and what it does not: it fixes format. It does not fix choosing the wrong tool or filling the wrong value.

## Common pitfalls

- Saying the model "called the function". The model only writes the call request. Execution happens in application code.
- Leaving out one result after parallel calls, so the next request does not match up.
- Assuming strict mode means the model will not pick the wrong tool. Strict mode controls format, not whether the right tool was chosen.

## Evidence and sources

- [Claude docs — How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) — official: the tool_use / tool_result round trip, and the rule for returning parallel calls
- [OpenAI docs — Function calling](https://developers.openai.com/api/docs/guides/function-calling) — official: tool definitions, strict mode, parallel calls, and tool_choice
- Evidence note: the mechanism and the return rules are from official docs. Not parallelizing writes is my conservative choice.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Draw one full round trip on a whiteboard: define, decide, execute, return
- [ ] Answer the L3 follow-up with numbers from your own project
