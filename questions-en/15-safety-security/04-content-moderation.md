<!-- question-metadata
---
id: SEC-004
volume: Differentiators
chapter: Agent safety and security
tracks: [agent, application, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-004/lab.py
asked_in_interviews: 0
source: questions/15-safety-security/04-content-moderation.md
---
-->

# Q4. How do you design content moderation for a public AI service in mainland China?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` agent / application / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/15-safety-security/04-content-moderation.md](../../questions/15-safety-security/04-content-moderation.md)

## 30-second answer

> First establish service scope, users, content types and applicable rules. Build input risk assessment, buffering and checks during generation, release, incident handling and human review. Streaming output cannot be recalled by checking only afterwards. Design labeling, retention and privacy for the applicable obligations. Distinguish engineering controls from legal requirements.

## Principle

**Scope of two verified public rules (checked 2026-12-31):** Article 2 of the 2023 Interim Measures covers generative services provided to the public in mainland China; internal R&D not serving that public is outside that instrument's scope, though other laws may apply. Article 14 addresses handling/reporting unlawful content. Article 17 specifies security assessment and algorithm filing for services with public-opinion or social-mobilization capabilities, not an identical filing process for every app. The AI-generated/synthetic content labeling measures effective September 1, 2025 distinguish explicit and implicit labels. This is not a complete compliance determination; qualified counsel should confirm the current obligations for deployment.

| Stage | Engineering design |
|---|---|
| Input | Tiered risk assessment, human review for boundary cases |
| Generation | Track risk and buffer semantically useful units before release |
| Presentation | Release checked portions, considering cross-boundary context |
| Exceptions | Stop generation/transmission, record necessary events, follow applicable response/reporting procedures |
| Labels/rights | User-perceptible explicit labels; implicit labels under applicable content/standards; complaint and correction channels |

Permanent raw-chat logging is not a compliance substitute. Article 11 addresses protection and necessity of inputs/records and data-subject requests. Define authorized scope and retention. Measure missed violations, benign false blocks, first-byte and end-to-end latency.

## Runnable Lab

[Mechanism exercise: labs/sec-004](../../labs/sec-004/lab.py) (Python standard library, fixed teaching fixtures; no model or real service).

```bash
python3 labs/sec-004/lab.py
(cd labs/sec-004 && python3 test_lab.py)
```

A fictional BLOCK marker simulates a review result, not a moderation classifier. Verify a split marker is checked before its complete review unit is released; contrast release-before-check behavior. The fixture covers splits inside one review unit; cross-unit risk needs separate tests.

## Follow-ups

**L1 (concept)**: Must every AI app follow the same filing?
→ No blanket conclusion; check scope, Article 17 conditions and current supporting rules.

**L2 (engineering)**: How handle already streamed text?
→ Hold unchecked units with necessary adjacent context; stop release on failure and test misses.

**L3 (verification)**: How verify labels and moderation?
→ Check rules by content type; simulate unreviewed units, missing labels and false positives with denominators and latency.

## Common pitfalls

- Applying one filing conclusion to all products.
- Assuming post-release checks undo disclosure.
- Treating permanent raw logs as compliance.

## Evidence and sources

- [国家网信办等 — 生成式人工智能服务管理暂行办法](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm) — Effective 2023-08-15; Articles 2, 11, 14 and 17.
- [国家网信办等 — 人工智能生成合成内容标识办法](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm) — Effective 2025-09-01; explicit/implicit labels and applicable duties.

## Pass criteria

- [ ] Draw input, generation, buffer, release and incident path.
- [ ] Separate legal provisions from engineering choices.
- [ ] Verify cross-chunk buffering, benign and blocked fixtures.
