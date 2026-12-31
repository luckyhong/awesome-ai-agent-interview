<!-- question-metadata
---
id: BKE-004
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/17-backend-foundations/04-cache-and-redis.md
---
-->

# Q4. Redis caching: misses, hot keys and safe LLM response caching

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/04-cache-and-redis.md)

## 30-second answer

> Cache trades consistency for latency and cost. Repeated misses hit the origin, hot-key expiry can cause concurrent rebuilds, and mass expiry or cache outages can overload sources. Even exact LLM response caching can leak across identities or revisions; semantic caching adds incorrect reuse risk. Authorize independently on reads.

## Principle

| Failure | Handling |
|---|---|
| Nonexistent values repeatedly hit origin | Bounded negative cache, validation; Bloom filters have false positives and need maintenance |
| Hot key expires | Single-flight or bounded lock; serve stale only if business permits |
| Mass expiry/outage | TTL jitter, bounded origin traffic, circuit breakers and degradation |
| Data/access changes | Version invalidation and read authorization, not waiting for TTL |

Response keys may include principal/tenant, ACL and data revisions, model, prompt and parameters. Identical questions from different accounts cannot share private results. Limit semantic caching to evaluated low-risk cases; never use similarity as authorization or cache personalized writes.

With 1,000 requests and 70% hit rate, ideal origin calls are 300; stampedes can add work. Redis eviction differs from TTL and depends on configured maxmemory-policy, not always LRU.

## Follow-ups

**L1 (concept)**：Is an identical input safe?
→ No. Identity, privileges, data revision and context may differ.

**L2 (engineering)**：What if a rebuild lock expires?
→ Bound leases, verify ownership, reject or control fallback; a lock alone does not guarantee exactly-once writes.

**L3 (verification)**：How to test?
→ Measure hits, origin calls, stale errors and revocation/tenant denials; inspect burst origin traffic, not just averages.

## Common pitfalls

- Cross-tenant semantic caches.
- Serving invalidated policy as current.
- Unlimited rebuilds.

## Evidence and sources

- [Redis — Keyspace](https://redis.io/docs/latest/develop/use/keyspace/) — Keys and expiry.
- [Redis — Key eviction](https://redis.io/docs/latest/develop/reference/eviction/) — Eviction policies.
- [Redis — Bloom filter](https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/) — Probabilistic structure and false positives.

## Pass criteria

- [ ] Distinguish repeated misses, hot-key and mass-expiry overload.
- [ ] Design a scoped key and revocation path.
- [ ] Explain why cached reads still require authorization.
