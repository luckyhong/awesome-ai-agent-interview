<!-- question-metadata
---
id: BKE-001
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-001/lab.py
asked_in_interviews: 0
---
-->

# Q1. HTTP 与 API 设计：状态码、幂等、版本、错误格式怎么定？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/01-http-and-api-design.md)

## 30 秒速答

> HTTP 描述请求与响应的语义。幂等是同一请求重复执行的预期服务端效果相同，而非响应相同。只重试安全可重复的失败；创建任务用用户范围内的幂等键、参数指纹和持久化回执。错误统一机器可读，版本兼容由契约测试保证。

## 原理图解

| 请求 | 建议契约 |
|---|---|
| GET /tasks/{id} | 读取已认证用户的状态 |
| POST /tasks | 创建异步任务，返回 202 与任务 ID；不代表完成 |
| POST /tasks/{id}/cancel | 申请取消，实际终态另查询 |
| 400/422 | 输入或语义错误；修正再试 |
| 401/403 | 认证/权限问题，不盲重试 |
| 429/503 | 若可安全重试，尊重 Retry-After 与总截止时间 |

RFC 9110 中 PUT、DELETE 与安全方法是幂等的；不是任何名为 GET 的实现都安全。POST 可由业务实现幂等。用 (tenant, method/operation, key) 约束唯一；同键同参数返回原回执，不同参数拒绝；区分过期和未知结果。并发与持久化必须靠事务/唯一约束，不是内存字典。API 错误可采用 RFC 9457 problem+json，扩展业务 code，不暴露堆栈；通过稳定契约支持旧客户端，版本路径或 header 均可。

## 可运行 Lab

[本地实验](../../labs/bke-001/lab.py)

```bash
python3 labs/bke-001/lab.py
(cd labs/bke-001 && python3 test_lab.py)
```

本地内存模拟幂等键和租户，单进程顺序；不实现 HTTP 或分布式锁。

## 追问链

**L1 (概念层)**：DELETE 第二次返回 404，还幂等吗？
→ 预期删除效果仍相同，所以可以幂等；响应不必相同。

**L2 (工程层)**：创建后返回丢失怎么办？
→ 使用原键查询或安全重放，不能换新键重建。

**L3 (验真层)**：如何验收？
→ 两身份、同键不同参数、并发、重启、键过期、403 等；比较真实任务数量与回执。

## 常见踩坑

- 把所有 5xx 自动重试。
- 全局共享键导致跨租户回执。
- 202 当成最终成功。

## 证据与来源

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — HTTP 方法、状态码和幂等语义。
- [RFC 9457 — Problem Details](https://www.rfc-editor.org/rfc/rfc9457.html) — 机器可读错误。
- [Stripe — Idempotent requests](https://docs.stripe.com/api/idempotent_requests) — 特定服务的指纹和键保留示例，非通用规定。

## 过关标准（掌握门禁）

- [ ] 为任务创建、查询、取消设计状态码。
- [ ] 跑本地幂等反例，区分模拟和生产事务。
- [ ] 说明旧版客户端兼容策略。
