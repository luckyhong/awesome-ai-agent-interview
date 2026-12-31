<!-- question-metadata
---
id: SYS-005
volume: 区分卷
chapter: 开放性系统设计题
tracks: [agent, 应用, fde, 平台, 端侧]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q5. 设计一个高并发的 LLM 服务，需要考虑哪些问题？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` agent / 应用 / fde / 平台 / 端侧 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/14-system-design/05-high-concurrency-llm-service.md)

## 30 秒速答

> 明确 QPS、token 吞吐、在途连接、供给配额和预算；网关鉴权限流，公平有界排队，执行池按可用配额调度，流式与任务状态分离。对服务过载快速拒绝或安全降级；自部署还需实测模型与 GPU 吞吐。

## 原理图解

假设稳定峰值 20 请求/s，每请求 3000 输入和 500 输出 token（含全部模型轮次），平均 15 秒在途。请求量需 1200 RPM，输入 360 万 TPM、输出 60 万 TPM；若一个任务多次模型调用，RPM 按调用数而非任务数另算。平均在途约 300（稳态 Little 定律）；不是瞬时峰值或队列上限。

上游仅允许输入 180 万 TPM，则该负载最多约 10 请求/s（其他约束未计）。持续输入 20/s 时积压约 10/s，每分钟 600；队列只是延缓崩溃，需 admission control、拒绝、等待上限或扩充真实供给。

| 层 | 设计 |
|---|---|
| 网关 | 每用户/租户配额，估算输入和预留输出、总预算 |
| 队列 | 有界、优先级与防饥饿、deadline |
| 执行池 | 并发上限，独立 RPM/TPM，按提供商反馈回收/对账 |
| 失败 | 429 尊重 Retry-After（若有）、退避、同一总预算 |
| 自部署 | 测吞吐与显存、KV Cache、批处理、TTFT/P95；不凭卡型号猜 |

每个流式连接需要资源，但异步 I/O 不占用一个专用线程并不等于没有内存/缓冲成本。取消要区分模型停止、任务终止和已执行外部效果。

![Q5. 设计一个高并发的 LLM 服务，需要考虑哪些问题？](../../assets/diagrams/sys-005-capacity.png)

[可编辑源文件](../../assets/diagrams/sys-005-capacity.excalidraw)

## 追问链

**L1 (概念层)**：QPS 不高为什么撑不住？
→ 长延迟使在途数量变大，长上下文消耗 token、显存和配额。

**L2 (工程层)**：队列越大越好吗？
→ 不能提升长期服务率；持续过载只增加等待与成本。拒绝和降级要明确。

**L3 (验真层)**：怎样压测？
→ 用代表性长度与到达分布，记录队列等待、拒绝、实际 token、根耗时、成本和完整成功，分别验证稳定与突发。

## 常见踩坑

- 把任务数当模型调用数。
- 把平均在途误称峰值容量。
- 无限排队或多层重试。

## 证据与来源

- [OpenAI — Rate limits](https://developers.openai.com/api/docs/guides/rate-limits) — 不同配额约束。
- [vLLM — Online serving](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) — 自部署服务入口。
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — 容量与约束的工程设计；本文为假设案例。

## 过关标准（掌握门禁）

- [ ] 计算 RPM/TPM 与 300 平均在途。
- [ ] 在供给 10/s 时估算一分钟积压。
- [ ] 设计压力测试与超载保护。
