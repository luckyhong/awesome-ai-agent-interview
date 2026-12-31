<!-- question-metadata
---
id: TOL-001
volume: Foundations
chapter: Tool use / Function Calling
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/tol-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：14 位作者 / 14 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/05-tool-use-function-calling/01-function-calling-mechanism.md
---
-->

# Q1. How does Function Calling actually work?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/05-tool-use-function-calling/01-function-calling-mechanism.md](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md)

Frequently asked in China: low · Common wording in China: How does the model decide which tool to call? Does the model run the tool itself, or does the runtime outside it?

## 30-second answer

> Function calling is a structured interface between a model and application tools. Developers describe a tool and its argument schema. The model proposes a call; the application validates the arguments and authorization, executes the tool, and returns the real result associated with its call ID. A valid schema does not prove the arguments are correct, the user is authorized, or the action succeeded.

## Principle

![Function calling: boundary between proposal and execution](../../assets/diagrams/en/tol-001-function-calling.png)

Editable source: [tol-001-function-calling.excalidraw](../../assets/diagrams/en/tol-001-function-calling.excalidraw).

Suppose a user asks for order 7's status. Instead of asking the model to write a database query, expose a narrow interface:

```json
{
  "name": "lookup_order",
  "description": "Look up one order the user is authorized to access",
  "parameters": {
    "type": "object",
    "properties": {"order_id": {"type": "integer"}},
    "required": ["order_id"],
    "additionalProperties": false
  }
}
```

This is an illustrative schema, a definition of the data shape, not a complete request body for a specific API. Consult your provider for wrappers, strict-mode limits and response fields.

The model may propose `call_a: lookup_order({"order_id":7})`. The application then:

1. Recognizes the call. Validate the ID, tool name and argument shape. The model may ask for no tools or several.
2. Validates business rules. Does the order exist? Can this user read it? A well-typed ID can still be wrong.
3. Executes a bounded interface with a timeout, returning success, error or approval-required status.
4. Sends the real result back with its original call ID. The model can adjust the next action or report failure.

Independent reads may run concurrently. Dependent operations need ordering. Writes require particular care around transactions and idempotency. Return each result using the provider's correlation contract; a function name alone cannot distinguish multiple calls to the same tool.

### What does strict mode solve?

A supported schema in strict structured output can constrain output form. Business validity needs separate checks.

| Issue | Where to handle it |
|---|---|
| order_id is an object | Schema and application validation |
| Valid ID belongs to someone else | Identity and resource authorization |
| Model requests a sensitive write | Application approval bound to the action |
| Success followed by a timeout | Reconcile external state; use an idempotency key |
| Unnecessary or questionable tool data | Validate and limit disclosure |

Keep the execution boundary in application code. A model cannot grant itself approval.

## Runnable Lab

[Engineering exercise labs/tol-001](../../labs/tol-001/lab.py) simulates a write using an in-memory list. No real tool or API is invoked.

```bash
python3 labs/tol-001/lab.py
cd labs/tol-001 && python3 test_lab.py
```

The model proposes a lookup and a save. The application returns results with both IDs, but the save requires approval and performs no write until it is approved. Changing order 1 to order 2 invalidates approval of the first payload. Replaying the same completed call ID simulates one write, not two.

Predict whether these are format or permission failures: using true for an order ID, lacking write permission, reusing an ID with changed arguments. Then run the tests.

**Limit:** this is hand-written validation for a fixed interface, not a general JSON Schema validator or real authorization system. In-memory receipts are not cross-process or distributed idempotency. Real systems need trusted identity, persistent receipts, and the tool's own idempotency contract.

## Follow-ups

**L1 (concept):** Does the model actually execute a function?
→ It proposes a call. For application-defined tools, the application or its executor runs the function and returns the result. Hosted tools run in the provider's service. In either case, generating a request does not prove an operation happened.

**L2 (engineering):** Three requests come back, two called lookup_order. How do you send the results?
→ Associate each result with the unique call ID, not the tool name. Evaluate dependencies and risk before using parallel execution. Return errors according to the provider contract; don't silently lose a result.

**L2 (engineering):** Why validate again if strict mode is enabled?
→ A schema constrains structure. It does not verify account ownership, current price, user intent or approval. The application decides whether the action may execute.

**L3 (verification):** How would you measure tool-calling accuracy?
→ Separately record appropriate tool selection, business-valid arguments, authorization and execution success. Define whether denominators are proposed calls or tasks. Track false calls, misses, blocked unauthorized operations and retries. Report baselines and failures. A passing synthetic Lab is not a production accuracy number.

## Common pitfalls

- Reporting success based on the request rather than actual tool output.
- Correlating calls by name when the response contains two calls to the same function.
- Validating JSON but ignoring resource authorization.
- Blindly retrying writes after a timeout or trusting an approval flag supplied by the model.

## Evidence and sources

- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling): custom tool round trip, correlation IDs, strict mode and multiple calls.
- [Claude — How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works): exchange of tool requests and results.
- The order examples, approval policy and exercise interface are instructional; actual fields, concurrency semantics and permissions depend on your application and provider contract.

## Pass criteria

- [ ] Draw the definition, request, pre-execution gate, execution and correlated result exchange.
- [ ] Run the Lab; explain zero writes before approval, changed arguments, and call replay.
- [ ] Give three business risks that strict output cannot solve.
- [ ] Design tests for success, bad parameters, unauthorized access and repeated requests on a tool of your choice.
