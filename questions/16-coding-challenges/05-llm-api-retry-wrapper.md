<!-- question-metadata
---
id: COD-005
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. 手写有界指数退避重试封装

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/16-coding-challenges/05-llm-api-retry-wrapper.md)

## 30 秒速答

> 先分类：临时限流和可安全重试的瞬时故障才进入退避；认证、参数或不可恢复额度错误直接失败。指数退避加随机抖动，有次数、等待预算和端到端截止时间；尊重 Retry-After，预算不足就停止。写操作不明时先查状态。

## 原理图解

本题传入 call_fn、sleep_fn 和随机函数；适配器把供应商错误翻译成 RetryableError 或 NonRetryableError。连续三次失败，基数 1 秒、上限 2 秒，取抖动上界时等待 1、2、2 秒，再尝试一次便结束。服务器要求等待 20 秒而只剩 10 秒等待预算时不提前重试，而是返回失败。

等待预算只计算 sleep，不是网络总截止时间；真实请求还需 monotonic deadline、每次 timeout、取消和幂等键。SDK 已经自动重试时，外层不要无意叠加。Retry-After 可能是 HTTP 日期，适配器应转换成非负秒数。

## 可运行 Lab

先独立实现，再和本地参考代码及测试对照。

[参考实现](../../labs/cod-005/lab.py)

```bash
python3 labs/cod-005/lab.py
(cd labs/cod-005 && python3 test_lab.py)
```

注入 sleep 和随机数验证退避，不请求 API；等待预算不含调用耗时。

## 追问链

**L1（概念）**：为何抖动？
→ 分散客户端同时重试的高峰。

**L2（工程）**：429 都重试？
→ 不，区分临时速率限制和硬额度。

**L3（验真）**：写操作超时？
→ 结果可能已提交，先查幂等回执。

## 常见踩坑

- 忽略服务端等待
- 把 sleep 预算说成总 deadline
- 多层重复重试。

## 证据与来源

- [AWS backoff and jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
- [OpenAI error codes](https://developers.openai.com/api/docs/guides/error-codes)
- [AWS retry and idempotency](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html)

## 过关标准（掌握门禁）

不连 API，用故障桩验证成功、确定性失败、耗尽、等待预算和抖动范围；解释哪些请求可重试、哪些需要状态查询。
