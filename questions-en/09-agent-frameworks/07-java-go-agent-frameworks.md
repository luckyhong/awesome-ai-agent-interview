<!-- question-metadata
---
id: FRM-007
volume: Role track
chapter: Agent frameworks
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-10-19 至 12-20 统计：16 位作者 / 18 场。这段样本不和 8 月到 10 月的排名混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
source: questions/09-agent-frameworks/07-java-go-agent-frameworks.md
---
-->

# Q7. How should Java and Go teams choose agent frameworks?

`Role track` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/09-agent-frameworks/07-java-go-agent-frameworks.md)

China interview survey: low · See the source notes for sampling scope.

## 30-second answer

> Start with existing services, deployment and team expertise. Java/Spring teams can evaluate Spring AI, other Java teams LangChain4j, and Go teams Eino or direct SDKs. Python need not run every business service. Test tool contracts, cancellation, streaming, authorization and recovery.

## Principle

| Environment | Candidate | First checks |
|---|---|---|
| Java + Spring | Spring AI | Existing DI, auth, model and retrieval integration |
| Other Java | LangChain4j | Typed interfaces, tool calling, runtime |
| Go | Eino | Component/graph orchestration, context deadline, concurrency and cancellation |
| Mixed languages | HTTP or MCP/A2A | Versioning, serialization, identity and tracing |

Framework capability changes across releases; use pinned dependencies and tests. Python can prototype while Java/Go own production business. Do not move business transactions into model services merely to unify languages. Mobile and web own interaction, streaming display and cancellation feedback; the server owns identity, approval and data access.

A course assistant calls an existing Java catalog service and Go progress service. Begin with read-only contract tests; explicitly validate structured fields unsupported by a model adapter. Propagate request/task IDs and deadlines, not opaque framework objects.

![How should Java and Go teams choose agent frameworks?](../../assets/diagrams/en/frm-007-java-go-frameworks.png)

[Editable source](../../assets/diagrams/en/frm-007-java-go-frameworks.excalidraw)

## Follow-ups

**L1 (concept)**：Must an existing Java backend be rewritten?
→ No. Keep business services and constraints; add orchestration or same-language components.

**L2 (engineering)**：Does language performance decide agent latency?
→ Not by itself. Measure model, network, retrieval and tool latency separately.

**L3 (verification)**：What proves cross-language compatibility?
→ Shared request/result JSON fixtures, backward compatibility, timeout, cancellation, tenant isolation and recovery tests; record versions and deployment.

## Common pitfalls

- Rewriting production because tutorials use Python.
- Equating model adapter support with full tool compatibility.
- Dropping deadlines and identity across services.

## Evidence and sources

- [Spring AI reference](https://docs.spring.io/spring-ai/reference/) — Spring model, tool and retrieval integration.
- [LangChain4j — Introduction](https://docs.langchain4j.dev/intro/) — Java-native integration.
- [Eino repository](https://github.com/cloudwego/eino) — Go composition and graph orchestration.
- [China interview source notes](../../interviews/china-hot/SOURCES.md); sample counts are not this repository’s actual interview reports.

## Pass criteria

- [ ] Choose two candidates for your existing stack and plan a minimal PoC.
- [ ] Draw client, orchestration and service boundaries.
- [ ] List cross-language contract checks and migration rollback steps.
