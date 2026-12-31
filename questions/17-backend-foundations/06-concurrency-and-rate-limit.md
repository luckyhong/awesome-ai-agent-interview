<!-- question-metadata
---
id: BKE-006
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-006/lab.py
asked_in_interviews: 0
---
-->

# Q6. 并发与限流怎么做？线程池、令牌桶、熔断分别管什么？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/06-concurrency-and-rate-limit.md)

## 30 秒速答

> 并发上限限制同时进行的工作，限流控制单位时间准入，熔断在依赖持续失败时快速阻断。三个机制不能互换。LLM 服务需同时估算 RPM、输入/输出 TPM、在途、成本与等待预算；超过额度明确拒绝或排队。

## 原理图解

令牌桶：容量 10、每秒补 2。t=0 到来 15 请求放行 10；3 秒后补 6，新的 15 请求放行 6。稳定平均最多约 2/s，但短期允许突发。容量 20 万 token 的教学桶，一次 3 万可放行 6 次；不能等出一个超过桶容量的请求。

| 机制 | 保护什么 |
|---|---|
| Semaphore/worker slots | 最大在途，避免资源耗尽 |
| Token bucket | 请求或 token 的速率；按多个维度共同校验 |
| Deadline/queue | 有界等待，取消过期任务 |
| Circuit breaker | 持续故障快速失败，半开有限探测 |

多维预算预留应原子判断，不能先扣 RPM 后发现 TPM 不足却永久丢额度。模型实际 token 与预估不同需按供应商计量对账。不同实例要共享一致的配额机制；一个本地桶不能宣称全局限流。

## 可运行 Lab

[本地实验](../../labs/bke-006/lab.py)

```bash
python3 labs/bke-006/lab.py
(cd labs/bke-006 && python3 test_lab.py)
```

固定假时钟单桶模型，无真实并发或供应商调用。

## 追问链

**L1 (概念层)**：加线程能提高配额吗？
→ 不能。只增加在途，可能让上游 429 更多。

**L2 (工程层)**：超大请求超过桶容量怎么办？
→ 拒绝/拆分，不能返回有限等待时间假装能补足。

**L3 (验真层)**：怎么验收？
→ 用假时钟验证突发和回填；再用并发、跨实例、取消、半开与真实配额反馈测试。

## 常见踩坑

- 按请求数忽略 token。
- 负数 cost 给桶增额度。
- 每层独立重试放大流量。

## 证据与来源

- [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html) — 429 与 Retry-After。
- [Anthropic — Rate limits](https://platform.claude.com/docs/en/api/rate-limits) — 供应商配额示例，不代表所有平台。

## 过关标准（掌握门禁）

- [ ] 手算 10 与 6 的放行数。
- [ ] 运行非法成本、超容量与假时钟反例。
- [ ] 说明限流、并发和熔断的不同目标。
