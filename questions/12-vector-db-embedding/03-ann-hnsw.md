<!-- question-metadata
---
id: VDB-003
volume: 地基卷
chapter: 向量数据库与 Embedding
tracks: [agent, 应用]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 向量检索为什么要用近似最近邻（ANN）算法？HNSW 大致是怎么工作的？

`地基卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/12-vector-db-embedding/03-ann-hnsw.md)

## 30 秒速答

> 精确最近邻需要比较全部候选，近似最近邻（ANN）尝试少看一些数据，在召回与资源之间取舍。HNSW 构建多层邻接图：从较稀疏的上层进入附近区域，再下降到更密的底层扩大候选探索。M、ef_construction、ef_search 影响构建、内存和查询代价，真正效果要与相同过滤条件的精确结果比较。

## 原理图解

![VDB-003 — 原理图解](../../assets/diagrams/vdb-003-hnsw.png)

源文件: [vdb-003-hnsw.excalidraw](../../assets/diagrams/vdb-003-hnsw.excalidraw).

上层只有少量节点，边跨越较远距离；底层包含所有数据点及邻接关系。查询从入口节点开始，沿改善距离的路径向前；层间下降，底层以候选队列扩大探索范围。不是简单先分簇再逐个扫描，也不是严格 O(log N) 保证。

| 参数 | 直觉 |
|---|---|
| M | 邻接连接数量相关，增大一般需要更多内存和构建工作 |
| ef_construction | 建库时考虑的候选范围，提高通常增加构建代价 |
| ef_search | 查询时探索候选的范围，提高通常增加成本和可能的召回 |
| K | 请求返回的近邻数量，不是搜索候选预算 |

若精确 Top-5 为 [A,B,C,D,E]、ANN 返回 [A,B,C,F,G]，两者交集 3 个，ANN Recall@5 为 3/5=60%。这里是相对于精确向量近邻的召回，不等于对业务正确证据的召回。改变过滤、距离度量或归一化会改变基准。

小库或极强过滤下精确扫描可能更快；图索引的磁盘、构建时间与增删行为也要测。

## 可运行 Lab

[原理实验 labs/vdb-003](../../labs/vdb-003/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/vdb-003/lab.py
(cd labs/vdb-003 && python3 test_lab.py)
```

玩具分层路由用预先确定入口邻域，并非 HNSW 实现或速度测试。既保留与精确结果一致的查询，也增加一个近似漏检查询。

## 追问链

**L1（概念层）**：近似搜索一定会返回真实最近邻吗？
→ 不保证；召回与探索预算相关。

**L2（工程层）**：ef_search 调大仍漏检？
→ 检查过滤、索引内容、距离度量和查询模型；与精确近邻逐条对照。

**L3（验真层）**：怎么找参数？
→ 同一数据集扫描参数，报告相对 exact 的 Recall@K、P95、构建时间和存储。另测业务证据召回。

## 常见踩坑

- 把玩具分层搜索当真正 HNSW。
- 将 ANN Recall 当业务证据 Recall。
- 宣称某一参数必然更快更准。

## 证据与来源

- [HNSW (Malkov & Yashunin, 2018)](https://arxiv.org/abs/1603.09320) — 图层导航、邻居选择和候选探索的原始算法。
- [pgvector — documentation](https://github.com/pgvector/pgvector) — 精确检索、HNSW/IVFFlat、过滤与索引设置。

## 过关标准（掌握门禁）

- [ ] 画出上层到下层的导航。
- [ ] 手算 3/5 并跑近似遗漏反例。
- [ ] 说明两种召回指标为何不同。
