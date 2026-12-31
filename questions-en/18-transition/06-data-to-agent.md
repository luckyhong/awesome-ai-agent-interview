<!-- question-metadata
---
id: TRN-006
volume: Career transition
chapter: Career transition
tracks: [agent, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/06-data-to-agent.md
---
-->

# Q6. Moving from data and applied ML to agent engineering

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/06-data-to-agent.md)

## 30-second answer

> Data, annotation, retrieval and ML experiments transfer well, but strong offline model scores do not imply a reliable agent. Add APIs, state, authorization, deployment and fallback; connect evaluation to a runnable task.

## Principle

Choose a familiar knowledge base; separate tuning, validation and holdout by document/source to avoid near-duplicate leakage. Record index version, retrieval recall and end-to-end answer quality; use error slices to choose chunking or model changes.

Serve through an API with provenance and tenant ACLs, and abstain when evidence is missing. Test index update, deletion and model timeout separately. Move beyond the notebook to a callable service. Synthetic dataset metrics do not represent real users.

## Follow-ups

**L1 (concept)**：What transfers?
→ Versioning, labels, data quality and error analysis.

**L2 (engineering)**：Why group splits?
→ Near duplicates leak test answers.

**L3 (verification)**：Prove deployment?
→ Delete a document and verify stale-version material is no longer returned.

## Common pitfalls

- Equating offline rank with user success
- tuning on the test set
- ignoring serving and authorization.

## Evidence and sources

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Complete [knowledge and memory](../../docs/KNOWLEDGE-MEMORY.en.md) and [index updates](../12-vector-db-embedding/05-index-incremental-update.md); deliver a service with a holdout set, deletion test and reproduction command.
