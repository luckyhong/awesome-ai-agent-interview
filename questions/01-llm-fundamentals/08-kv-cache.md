<!-- question-metadata
---
id: LLM-008
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-008/lab.py
asked_in_interviews: 0
---
-->

# Q8. KV Cache 是什么？为什么能加速自回归生成？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/08-kv-cache.md)

## 30 秒速答

> KV Cache 缓存各层历史 Key 和 Value，生成新 token 时只计算新增位置的投影并复用历史 KV。新 Query 仍要关注有效历史，缓存不消除注意力计算。保留长度和 KV 头数决定显存；GQA、分页与量化改变内存成本但要实测。

## 原理图解

对标准因果注意力且每层头维相同，裸 KV 字节/token ≈ 2 × layers × kv_heads × head_dim × bytes_per_element（K/V 两份）。32 层、32 KV 头、维度 128、FP16 2 字节：524288 B=512 KiB/token；8192 token 即 4 GiB。GQA 8 KV 头对应 1 GiB；60 GiB 仅 KV 预算的理想上限分别 15 与 60 个等长请求。

这不是设备实际并发：模型权重、GPU 分片、块分配、碎片、临时缓冲、混合层结构、滑窗注意力和长度分布另计。prefill（一次处理输入）和 decode（逐 token 生成）都消耗资源；KV 缓存降低重复投影，decode 仍有历史读取成本。PagedAttention 减少内存分配浪费并支持块管理；前缀缓存复用相同前缀已有 KV，是额外优化，不等同所有请求共用缓存。跨用户必须遵守隔离策略。

![Q8. KV Cache 是什么？为什么能加速自回归生成？](../../assets/diagrams/llm-008-kv-cache.png)

[可编辑源文件](../../assets/diagrams/llm-008-kv-cache.excalidraw)

## 可运行 Lab

[本地实验](../../labs/llm-008/lab.py)

```bash
python3 labs/llm-008/lab.py
(cd labs/llm-008 && python3 test_lab.py)
```

标准库计算裸 KV 量和固定预算理想上限；不模拟 GPU。

## 追问链

**L1 (概念层)**：有 KV Cache 就能生成无限长？
→ 不能。窗口、显存、计算、策略与位置编码仍有限。

**L2 (工程层)**：为什么 GQA 更省缓存？
→ Query 头组共享 K/V，公式用 KV 头数而非 Query 头。

**L3 (验真层)**：如何评估实际并发？
→ 测模型权重、KV 预算、序列长度分布、调度和吞吐；理想上限不能当 SLA。

## 常见踩坑

- 公式使用错误的 Query 头数。
- 把 KV 预算当总 GPU 内存。
- 说历史注意力全不需要计算。

## 证据与来源

- [Kwon et al. — PagedAttention](https://arxiv.org/abs/2309.06180) — 块管理与服务内存。
- [Ainslie et al. — GQA](https://arxiv.org/abs/2305.13245) — 共享 KV 头的设计与验证。

## 过关标准（掌握门禁）

- [ ] 手算 4 GiB 与 1 GiB。
- [ ] 改变长度及 KV 精度，预测缓存量。
- [ ] 明确理想并发与实际压测差异。
