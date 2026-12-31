<!-- question-metadata
---
id: BKE-004
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q4. 缓存与 Redis：穿透、击穿、雪崩，LLM 响应能缓存吗？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/04-cache-and-redis.md)

## 30 秒速答

> 缓存是速度、成本和一致性的取舍。穿透是无记录持续查源，击穿是热点过期引发并发重建，雪崩是大量过期或缓存故障。LLM 精确键缓存也可能跨租户或版本泄露，语义缓存还可能错误复用。关键权限仍在读路径独立检查。

## 原理图解

| 问题 | 处理 |
|---|---|
| 不存在的数据持续命中后端 | 有限负缓存、输入验证；Bloom filter 有假阳性，更新需要维护 |
| 单个热点过期 | single-flight 或带期限锁；过期数据只在业务允许时返回 |
| 批量到期或故障 | TTL 抖动、有界回源、熔断及降级 |
| 数据变化/撤权 | 按版本失效；读取前授权，不能等 TTL 才生效 |

任务状态/政策回答的缓存键考虑 principal/tenant、权限版本、数据版本、模型、提示版本、参数。同一句话在不同账户不应共用私有结果。语义缓存只针对评估过的低风险相似请求，不能缓存个性化写动作或把近似度当授权。

假设 1000 请求、命中 70%，理想源访问 300 次；但热点失效和并发重建可增加。缓存服务内存淘汰与 TTL 不同，Redis 的 maxmemory-policy 要按实际部署设置，不能假定总是 LRU。

## 追问链

**L1 (概念层)**：精确输入相同就安全？
→ 不。身份、权限、数据版本和上下文可能不同。

**L2 (工程层)**：缓存锁超时了怎么办？
→ 有期限、所有者校验，必要时拒绝或受控回源；不要把锁当唯一写保证。

**L3 (验真层)**：怎么验收？
→ 对照真实命中率、回源量、过期错误、不同租户和撤权拒绝；看高峰回源而不仅总体平均。

## 常见踩坑

- 全租户共享语义缓存。
- 默认允许已失效政策继续答。
- 无限回源重建。

## 证据与来源

- [Redis — Keyspace](https://redis.io/docs/latest/develop/use/keyspace/) — 键与过期。
- [Redis — Key eviction](https://redis.io/docs/latest/develop/reference/eviction/) — 淘汰策略。
- [Redis — Bloom filter](https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/) — 概率结构与假阳性。

## 过关标准（掌握门禁）

- [ ] 分别解释穿透、击穿、雪崩。
- [ ] 设计完整缓存键及撤权路径。
- [ ] 说明缓存命中为何仍需授权。
