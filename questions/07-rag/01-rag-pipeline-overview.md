---
id: RAG-001
volume: 地基卷
chapter: 检索增强生成 RAG
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-29
half_life_days: 180
lab: labs/rag-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：67 位作者 / 82 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---

# Q1. RAG 的完整链路是怎样的？

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

`国内高频` 高 · 国内常见问法：检索这条链路怎么走？文档怎么切？为什么还要重排？

## 30 秒速答

> RAG（Retrieval-Augmented Generation）分两条线：离线的**索引构建**（文档 → 切块 Chunking → 向量化 Embedding → 存入向量库）和在线的**检索增强生成**（用户问题向量化 → 检索相关片段 → 可选 Rerank 精排 → 把片段拼进 Prompt → LLM 基于这些片段生成回答）。核心目的是让模型的回答有据可查，减少幻觉，同时不需要把私有知识微调进模型参数。

## 原理图解

**离线阶段（索引构建）**：

1. **文档解析**：把 PDF/Word/网页等原始格式解析成纯文本（这一步经常被低估，解析质量直接决定上限——表格、多栏排版解析错了，后面全白搭）
2. **Chunking（切块）**：把长文档切成适合检索的小片段，切分策略直接影响检索精度（详见 [02-chunking-strategies.md](02-chunking-strategies.md)）
3. **Embedding（向量化）**：用 Embedding 模型把每个 chunk 转成一串数字。意思接近的文本，这串数字也接近。
4. **建立索引**：把向量存入向量数据库，建立 ANN（近似最近邻）索引。ANN 用近似换速度，不保证每次都找到真正最近的那条（详见 [12-vector-db-embedding](../12-vector-db-embedding/) 分类）

**在线阶段（检索增强生成）**：

1. **Query 处理**：可选的查询改写/扩展（比如把口语化问题改写成更适合检索的表述，或者拆成多个子查询）
2. **检索**：向量检索找出 Top-K 相关 chunk，工程上常和关键词检索（BM25，按词是否出现、出现多少来打分）结合做**混合检索**，弥补纯向量检索对精确关键词/专有名词不敏感的缺陷（详见 [03-hybrid-search.md](03-hybrid-search.md)）
3. **Rerank（重排序，可选但推荐）**：用更精细但更贵的模型对初筛结果重新排序，把真正最相关的片段排到前面（详见 [04-reranking.md](04-reranking.md)）
4. **生成**：把精选后的片段拼进 Prompt（通常带来源标注），LLM 基于这些片段生成回答，理想情况下还要能引用具体出处

**RAG 要解决的核心问题**：模型的参数知识是训练时刻冻结的，无法覆盖私有数据/实时数据，微调成本高且难以频繁更新；RAG 把"知识"放在外部可检索的存储里，模型只负责"基于给定材料做推理和总结"，知识更新只需要更新索引，不需要重新训练模型。

**先说一句反直觉的**：知识库不大就别上 RAG。Anthropic 给的经验线是 20 万 token（约 500 页）以内，直接把全文塞进 Prompt 配上缓存，更简单也更准。RAG 是知识库装不下、或更新太频繁时才值得付的复杂度。

## 图解

上面四步是离线建库，下面四步是用户来问时走的路。第 6 步检索，要从上面建好的库里取。

![RAG 离线建库与在线问答](../../assets/diagrams/rag-001-pipeline.png)

源文件：[rag-001-pipeline.excalidraw](../../assets/diagrams/rag-001-pipeline.excalidraw)。

```mermaid
flowchart TB
    subgraph Offline["离线：索引构建"]
        D[原始文档] --> P[文档解析]
        P --> C[Chunking 切块]
        C --> EM[Embedding 向量化]
        EM --> VDB[(向量数据库)]
    end

    subgraph Online["在线：检索增强生成"]
        Q[用户问题] --> QR[Query 改写/扩展]
        QR --> RT[检索 Top-K]
        VDB --> RT
        RT --> RR[Rerank 精排]
        RR --> CTX[拼接上下文]
        CTX --> LLM[LLM 生成回答]
    end
```

## 可运行 Lab

`labs/rag-001/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。不连付费 API。

## 追问链

**L1（概念层）**：RAG 和长上下文能不能互相替代？
→ 不能完全替代。长上下文解决「一次能塞多少」，RAG 解决「从海量知识里精确捞出相关的那一小块」。窗口再大，把整个知识库塞进去成本高、无关噪声还会稀释注意力。我的做法是两者结合：检索候选适当放宽，交给长上下文模型从更大的片段里提炼。

**L2（工程层）**：怎么评估一个 RAG 系统？
→ 拆开评，不要混。检索侧看 Recall@K、MRR——相关片段召回没有、排第几；生成侧看忠实度——回答有没有超出材料、引用对不对。混在一起评，出问题分不清是检索的锅还是生成的锅。Anthropic 公开过一组可参照的数（top-20 检索失败率）：纯向量 5.7%；只加 Contextual Embeddings 降到 3.7%；再加 Contextual BM25 到 2.9%；再加 Rerank 到 1.9%。每一层都有增益，这也是我排优化优先级时用的参照。别把「上下文增强」直接说成 2.9%——那一步还没算 BM25。

**L3（验真层）**：你说 RAG 减少了幻觉，减少了多少？怎么测的？
→ 要答得出：测试集多少条、谁标的、基线是裸模型还是上一版、幻觉怎么定义和判定（人工抽查还是自动校验引用）。答不出分母，「减少幻觉」就是一句口号。

## 常见踩坑

- 知识库很小还上 RAG。大约 20 万 token 以内，全文加缓存往往更简单。
- 把 Contextual Embeddings 的 3.7% 直接说成 2.9%。2.9% 还加了 Contextual BM25。
- 检索和生成混在一起评，出了问题分不清是哪一段。

## 证据与来源

- [RAG 原始论文（Lewis et al., 2020）](https://arxiv.org/abs/2005.11401) — 官方一手：RAG 概念的最初提出
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) — 官方一手：20 万 token 以内别上 RAG 的经验线；失败率 5.7%→3.7%（Contextual Embeddings）→2.9%（再加 Contextual BM25）→1.9%（再加 Rerank）
- 证据等级说明：链路结构与数字为一手源；「候选放宽交给长上下文」是我自己的工程取舍

## 过关标准（掌握门禁）

- [ ] 闭卷画出离线建库和在线问答两条线
- [ ] 能讲清什么时候不该上 RAG
- [ ] L3 追问能报出幻觉或召回的分母
