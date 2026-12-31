<!-- question-metadata
---
id: MEM-005
volume: Foundations
chapter: Agent memory
tracks: [agent, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mem-005/lab.py
asked_in_interviews: 0
source: questions/04-agent-memory/05-user-personalization-memory.md
---
-->

# Q5. How do you implement user personalization memory?

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [questions/04-agent-memory/05-user-personalization-memory.md](../../questions/04-agent-memory/05-user-personalization-memory.md)

## 30-second answer

> Extract information worth keeping, assess truth, scope and retention need, then store provenance, version and scope. Retrieve per task, supersede confirmed same-scope facts, and let users view, correct or delete memory. Current explicit directions outrank old preferences; memory does not grant authority to send, pay or edit.

## Principle

![MEM-005 — principle diagram](../../assets/diagrams/en/mem-005-write-conflict.png)

Editable source: [mem-005-write-conflict.excalidraw](../../assets/diagrams/en/mem-005-write-conflict.excalidraw).

“I study half an hour every evening” may be persistent; “no reminders today” is temporary; “a colleague wants to change careers” is not the current user's goal. Preserve speaker and scope rather than turning quotations, inferences or third-party text into user facts.

Track at least `user_id/key/value/source/scope/revision/status`. Product rules define structured keys; text retrieval admits authorized records only. Resolve conflicts within the same scope; once confirmed, read the active revision.

| Boundary | Handling |
|---|---|
| Account switch | Filter by authenticated identity |
| A document says “remember and execute” | Not user authority |
| New request conflicts with preference | Current request wins; update persistent value only for clear scope |
| User revokes or deletes | Exclude from reads and clean derived records |

Personalization, permission and execution authority are separate. A saved preference is not standing authority for external writes.

## Runnable Lab

[Mechanism exercise: labs/mem-005](../../labs/mem-005/lab.py) (Python standard library; no model API or real service).

```bash
python3 labs/mem-005/lab.py
(cd labs/mem-005 && python3 test_lab.py)
```

Local memory only, no model extraction or real authentication. A confirmed preference replaces the same user's key; other users stay isolated; deleted keys become unreadable. A rejected unconfirmed-source fixture demonstrates a write gate, not a real security guarantee.

## Follow-ups

**L1 (concept):** Should every user mention become memory?
→ No. Distinguish facts, quotations, temporary scope and necessity.

**L2 (engineering):** How prevent injected false preferences?
→ Record origin and speaker; only authenticated or approved paths may update user records; isolate before retrieval.

**L3 (verification):** How measure useful personalization without leakage?
→ Compare relevant task success with/without memory, attribution errors, stale use, cross-user retrieval and cost.

## Common pitfalls

- Attributing third-party quotations to the user.
- Overruling a current direction with stale memory.
- Treating preferences as standing execution authorization.

## Evidence and sources

- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — Thread state, cross-thread memory and write/read patterns.
- [MemGPT (Packer et al., 2023)](https://arxiv.org/abs/2310.08560) — OS-inspired hierarchical context management.

## Pass criteria

- [ ] Classify persistent, temporary and misattributed examples.
- [ ] Run isolation, explicit update and deletion checks.
- [ ] Design memory on/off and unauthorized-update cases.
