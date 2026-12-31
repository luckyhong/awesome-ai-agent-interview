<!-- question-metadata
---
id: RAG-004
volume: 地基卷
chapter: 检索增强生成 RAG
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：RAG 链路 67 位作者 / 82 场，重排是其中常问的一步"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q4. Rerank（重排序）在 RAG 里起什么作用？为什么初筛之后还要再排一次？

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/07-rag/04-reranking.md)

国内高频 高 · 国内常见问法：为什么召回之后还要再排一次？

## 30 秒速答

> 初筛要从大库里快速找候选，重排再对有限候选做更细的相关性打分，常见 cross-encoder 会联合看查询与文档。重排可以改善前几名，却无法凭空找回没进候选的证据；选择候选深度、重排模型和最终上下文预算时，应一起看召回、排序、证据充分性和延迟。

## 原理图解

售后规则库查询「签收后三十天内，吊牌拆了能不能退？」。关键词重合很高的促销页可能只提退款期限，既没有签收起点也没有吊牌条件。重排要尽量把同时覆盖必要条件的片段推前。

初筛不一定是双塔，也可以是 BM25、结构化过滤或混合检索。Cross-Encoder 是典型重排器，不是唯一方案；它每对查询与候选都要计算，比预编码向量检索更难在全库使用。Rerank 相关性也不是事实正确性；旧规则写得更详细可能反而得分高。

| 比较点 | 先查什么 |
|---|---|
| 候选 Recall@N | 必要证据是否进入初筛 |
| MRR / nDCG@K | 正确证据的前部排序是否变好 |
| 最终必要证据覆盖 | 多条件是否全部有支持 |
| P95 / token | 成本是否在预算内 |

先固定初筛候选对比同一 N 的重排效果，再单独扫描 N 和最终上下文 K。重排前按权限和有效版本约束候选；重排后仍要检验能否回答。

## 可运行 Lab

[原理实验 labs/rag-004](../../labs/rag-004/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/rag-004/lab.py
(cd labs/rag-004 && python3 test_lab.py)
```

这里用固定候选和关键词规则模拟重排，不是 cross-encoder。缺失候选时不能补回证据；先猜 2 个候选与 4 个候选的差别，再运行。

## 追问链

**L1（概念层）**：重排能把初筛漏掉的文档排到第一吗？
→ 不能，它只处理已有候选。

**L2（工程层）**：重排后仍答不对，怎么查？
→ 对照候选、排序及实际送入上下文的片段；确认全部条件和版本，找缺证据的一层。

**L3（验真层）**：候选 N 增加就一定好吗？
→ 同数据与模型对比 Recall@N、最终覆盖、P95 和成本；N 的收益要与延迟一起报告。

## 常见踩坑

- 只测重排第一名、不查候选漏检。
- 把相关度当作真实性或权限。
- 将供应商实验数字当作本系统结果。

## 证据与来源

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — 为块补文档上下文、结合 BM25 与重排的公开实验；数字只适用于该实验。
- [Cohere — Rerank](https://docs.cohere.com/docs/rerank) — 候选文档与查询重排接口。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 解释两阶段与候选边界。
- [ ] 跑出正确证据被提升以及被初筛漏掉的用例。
- [ ] 设计固定候选和候选深度扫描。
