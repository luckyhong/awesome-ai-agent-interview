<!-- question-metadata
---
id: RAG-003
volume: 地基卷
chapter: 检索增强生成 RAG
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 为什么很多 RAG 系统要做"混合检索"，只用向量检索不够吗？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/07-rag/03-hybrid-search.md)

## 30 秒速答

> 词法检索保留字面信号，例如错误码、编号、专名；稠密向量检索更适合改写与近义表达，但两者都会漏。混合检索把独立排名融合，再用固定检索预算评测。RRF 是一种按排名合并的方法，不保证每条问题都更好，精确标识符有时应优先走专门查询。

## 原理图解

![RAG-003 — 原理图解](../../assets/diagrams/rag-003-hybrid.png)

源文件: [rag-003-hybrid.excalidraw](../../assets/diagrams/rag-003-hybrid.excalidraw).

BM25 根据分词后的词匹配、词频、文档长度和逆文档频率打分；向量路按模型的相似度找候选。两路原始分数不在同一尺度，不能直接相加而不校准。

RRF 对文档 d 求 `score(d)=Σ 1/(k+rank_i(d))`；名次从 1 起，没出现的路贡献 0。原论文发现 k=60 在其试验中接近最优，并非通用阈值。若需要加权，可在每路贡献前乘权重，但要用标注集选择。

| 查询 | 候选路线 |
|---|---|
| ERR_504 | 精确字段/词法，向量补解释 |
| 怎么把买来的衣服退回去 | 语义路帮助找到同义退款文档 |
| 混合错误码和自然语言 | 分路召回与融合，再核验文档内容 |

反例：某正确证据在词法排名第一、向量排名靠后，其他文档在两路都靠前；融合后正确证据可能跌出 Top-2。要看查询类别和排序结果；权重和候选数也会改变结果。权限过滤、文档生效版本应早于把证据交给模型。

## 可运行 Lab

[原理实验 labs/rag-003](../../labs/rag-003/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/rag-003/lab.py
(cd labs/rag-003 && python3 test_lab.py)
```

排名列表是人工固定的，并未运行 Embedding 或 BM25。ERR_504 的融合改善只是一个夹具；第二个夹具中词法第 1 的 A 融合后跌出 Top-2。先手算，再跑程序核对。

## 追问链

**L1（概念层）**：RRF 为什么不用原始相似度？
→ 不同检索器分数尺度不一样；排名可统一计算，但会丢失分值差异。

**L2（工程层）**：精确错误码融合排名变差怎么办？
→ 先评估精确匹配或按查询类型路由；保留无匹配和多证据出口。

**L3（验真层）**：混合比单路提升多少？
→ 固定题集、K 和权限范围，分别报告字面、语义、多条件的 Recall@K、证据覆盖与延迟。

## 常见踩坑

- 把 RRF 当成对所有查询的保证。
- 把 k=60 和 Top-K 混为一谈。
- 忽视无权限或已过期候选。

## 证据与来源

- [Reciprocal rank fusion (Cormack et al., 2009)](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) — 公式及 k 的实验来源。
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — 为块补文档上下文、结合 BM25 与重排的公开实验；数字只适用于该实验。
- [BGE-M3 (Chen et al., 2024)](https://arxiv.org/abs/2402.03216) — 同一模型支持密集、稀疏与多向量检索。

## 过关标准（掌握门禁）

- [ ] 手算一个两路 RRF 排序。
- [ ] 跑出融合改善和融合漏检的两个固定排名。
- [ ] 写出按查询类别比较的实验设计。
