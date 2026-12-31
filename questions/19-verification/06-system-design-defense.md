<!-- question-metadata
---
id: VER-006
volume: 验真卷
chapter: 验真卷
tracks: [agent, 应用, fde, 平台]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q6. 系统设计被挑战时，哪些应坚持、哪些应调整？

`验真卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/19-verification/06-system-design-defense.md)

## 30 秒速答

> 先确认约束是否变了，再区分不可让的安全与正确性边界、可调整的组件和参数。用量级、失败路径和验证计划解释取舍；对方给出更合适方案就修改，而不是固守原图。

## 原理图解

题设：企业知识助手，初始请求量小、权限严格，你选单 Agent 加固定检索工作流；面试官要求增加多 Agent。先问哪些任务确实可以并行、是否独立、成本和等待预算；若没有明确收益，不必增加。

接着换成高并发流量：可以队列化、限制生成、缓存允许共享的前缀，而不是放松 ACL。若缓存跨租户有风险，隔离优先。将「我认为」转成实验：同一批任务对比单/多执行器的成功、p95、资源和权限错误。

## 追问链

**L1（概念）**：何时坚持？
→ 涉及授权、数据隔离、不可重复副作用等不变量。

**L2（工程）**：何时让步？
→ 新约束使组件、并行度或缓存策略不再最优。

**L3（验真）**：怎样验证？
→ 明确对照组、同题和量化指标，列出失败条件。

## 常见踩坑

- 用流行框架争胜
- 不接受需求改变
- 用吞吐换掉权限隔离。

## 证据与来源

- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

选 [一个系统设计题](../../docs/SYSTEM-ENGINEERING.md)，让同伴变更负载或故障条件；五分钟内修改方案、说明不变量、给出对照实验。
