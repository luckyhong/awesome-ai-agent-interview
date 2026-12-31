<!-- question-metadata
---
id: VDB-001
volume: 地基卷
chapter: 向量数据库与 Embedding
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q1. 向量数据库怎么选型？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/12-vector-db-embedding/01-vector-db-selection.md)

## 30 秒速答

> 先从业务约束出发：向量数量与维度、更新频率、查询并发、过滤选择性、延迟和召回目标，再看团队现有数据库与运维能力。已有 PostgreSQL 可以优先验证 pgvector；规模、隔离、分片或托管需求复杂时再比较专用方案。不能用单一条数划分产品胜负。

## 原理图解

![VDB-001 — 原理图解](../../assets/diagrams/vdb-001-selection.png)

源文件: [vdb-001-selection.excalidraw](../../assets/diagrams/vdb-001-selection.excalidraw).

先估存储下限：100 万个 768 维 float32 向量原始数据为 1,000,000 × 768 × 4 字节，约 3.07 GB（2.86 GiB）。真实系统还要算元数据、图索引、WAL、复制和预留容量，不能只按原始向量买机器。

| 候选 | 优势 | 必测 |
|---|---|---|
| 精确扫描 | 可作为质量基线；小数据量可能够用 | 延迟与并发 |
| PostgreSQL + pgvector | 业务数据与向量事务可合并 | 过滤选择性、索引构建、负载干扰 |
| 专用向量库 | 可独立扩展与调整索引 | 一致性、更新删除、租户隔离 |
| 托管服务 | 减少部分运维工作 | 成本、限额、数据驻留与退出方案 |

同一查询在全库和限定某租户下的候选数可能迥异。过滤必须是实际查询约束，而不是拿到别人的数据再让模型拒答。不同引擎对过滤与 ANN 的结合方式不同；用同一过滤条件的精确扫描作参照，再测近似结果。

## 追问链

**L1（概念层）**：有百万条一定要专用库吗？
→ 不。先测已有库能否满足负载和服务目标。

**L2（工程层）**：过滤导致结果少于 K 怎么办？
→ 核对符合过滤条件的真实数量，再测近似检索漏检；可调整扫描预算、索引或分区，不能扩大权限。

**L3（验真层）**：如何向团队证明选型？
→ 固定同一数据和过滤分布，报告 Recall@K、P95/P99、写入延迟、成本与维护工作。

## 常见踩坑

- 只看条数不看查询和过滤。
- 用裸向量容量估总磁盘。
- 跨租户扩大候选以凑齐 K。

## 证据与来源

- [pgvector — documentation](https://github.com/pgvector/pgvector) — 精确检索、HNSW/IVFFlat、过滤与索引设置。
- [Qdrant — payload](https://qdrant.tech/documentation/concepts/payload/) — 结构化属性与过滤索引。

## 过关标准（掌握门禁）

- [ ] 手算存储下限并列出额外开销。
- [ ] 设计 3 种过滤选择性的压测。
- [ ] 说明 exact 和 ANN 比较口径。
