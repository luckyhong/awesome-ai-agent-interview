<!-- question-metadata
---
id: VDB-004
volume: 地基卷
chapter: 向量数据库与 Embedding
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-004/lab.py
asked_in_interviews: 0
---
-->

# Q4. 向量相似度常见的计算方法有哪些？余弦相似度、欧氏距离、点积怎么选？

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/12-vector-db-embedding/04-similarity-metrics.md)

## 30 秒速答

> 余弦看方向：点积除以两个非零向量模长；点积同时受方向与长度影响；欧氏距离看空间距离。更大余弦或点积表示更相似，欧氏距离越小越近。对同样的单位向量，它们的排序等价；未归一化则可能不同。选择模型规定的度量并保证索引和查询一致。

## 原理图解

设查询 q=(1,0)，候选 A=(3,0)，B=(1,1)。

| 公式 | A | B |
|---|---:|---:|
| 点积 q·x | 3 | 1 |
| 余弦 q·x/(‖q‖‖x‖) | 1 | 0.707… |
| 欧氏距离 ‖q−x‖ | 2 | 1 |

所以按方向 A 更近，欧氏距离却选 B。若 q 和所有 x 都归一化为单位向量，则 `cos(q,x)=q·x`，并且 `‖q−x‖²=2−2(q·x)`，排序一致（并列除外，具体实现的并列规则可能不同）。

零向量没有定义好的余弦方向；维度不同不能直接比较，非有限数值也不能当作合法输入。向量库可能返回 cosine distance 而非 similarity，注意分数方向。模型版本或归一化方式变更后需要重新验证阈值。余弦 0.8 没有统一的业务含义，阈值用本任务正负样本标定。

## 可运行 Lab

[原理实验 labs/vdb-004](../../labs/vdb-004/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/vdb-004/lab.py
(cd labs/vdb-004 && python3 test_lab.py)
```

手算 A/B 的三种度量，再验证单位化后的排序。新增零向量、维度不一致、非有限数值的错误用例。

## 追问链

**L1（概念层）**：单位向量为什么排序一致？
→ 用平方距离公式推出单调对应。

**L2（工程层）**：零向量怎么处理？
→ 拒绝该余弦计算、记录异常并检查编码与输入，不静默返回高分。

**L3（验真层）**：阈值为什么不能照抄？
→ 同模型、同数据的已标注正负样本选阈值；同时看漏检与误召回。

## 常见踩坑

- 用 zip 静默截断不同维度向量。
- 零向量除零。
- 把 cosine distance 从大到小排序。

## 证据与来源

- [OpenAI — Vector embeddings](https://developers.openai.com/api/docs/guides/embeddings) — 向量维度、归一化和语义检索示例。
- [pgvector — documentation](https://github.com/pgvector/pgvector) — 精确检索、HNSW/IVFFlat、过滤与索引设置。

## 过关标准（掌握门禁）

- [ ] 闭卷手算 q、A、B 三个分数。
- [ ] 跑出归一化排序一致及三个非法输入。
- [ ] 写出阈值选择的正负样本标准。
