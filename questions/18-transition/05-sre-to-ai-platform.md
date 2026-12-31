<!-- question-metadata
---
id: TRN-005
volume: 转型卷
chapter: 转型卷
tracks: [平台]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q5. 运维 / SRE 如何转向 AI 平台？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` 平台 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/05-sre-to-ai-platform.md)

## 30 秒速答

> SRE 能带来容量、SLO、故障响应和成本控制；AI 平台还要掌握 token 级负载、推理调度和质量约束。先做可观测的网关，而不是把所有指标变成 HTTP 延迟。

## 原理图解

模拟两个租户与两种模型部署：记录排队、首 token、生成间隔、端到端分位数、输入输出 token、失败率、费用。设置每租户预算及并发上限，压测时观察一个租户的长任务是否影响另一个。

路由切换除了可用性，还需检查工具能力、上下文与数据区域约束；廉价模型只有在质量达到门槛时才可降级。GPU 调度部分参照 vLLM 指标；没有 GPU 可用时先做离散事件模拟，明确它不是吞吐实测。

## 追问链

**L1（概念）**：SLO 怎么定？
→ 按业务定义质量与延迟分位，明确分母。

**L2（工程）**：模型挂了怎么切？
→ 先能力和权限筛选再看健康度，记录原因。

**L3（验真）**：如何证明公平？
→ 构造长短混合负载，比较两个租户队列等待和拒绝率。

## 常见踩坑

- 只报平均延迟
- 把模拟当 GPU benchmark
- 回退绕过租户约束。

## 证据与来源

- [vLLM Production Metrics](https://docs.vllm.ai/en/latest/design/metrics/)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

用 [平台专项](../20-role-tracks/05-model-gateway.md) 设计限额、成本台账和告警；给出一次过载的复现与修正前后指标。
