<!-- question-metadata
---
id: COD-003
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/cod-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 手写一个最简版的 RAG 检索流程

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 我的思路一句话：离线先切块、向量化、归一化存好；在线把问题向量化，用点积算相似度取 Top-K，拼进 prompt 让模型只按材料答。分数太低就老实说没找到，不拿不相关的材料硬编。数据量小的时候 numpy 暴力检索就够，我不会一上来就上向量数据库。

## 原理图解

整条链分两段：离线建索引，在线查。两段共用同一个 `embed_fn`，这是不能省的——问题和文档不在同一个向量空间里，相似度算出来没意义。

```mermaid
flowchart LR
    subgraph 离线
        A[文档] --> B[切块] --> C[向量化+归一化] --> D[(向量矩阵)]
    end
    subgraph 在线
        E[问题] --> F[向量化] --> G[点积取 Top-K] --> H{最高分过阈值?}
        H -->|是| I[拼 prompt 生成]
        H -->|否| J[回: 没找到]
    end
    D --> G
```

切块我按段落拼，拼不下就开新块，新块带上一块的尾巴做重叠。段落本身比块还长时才硬切——这一步偷懒的话，一段 5000 字的文档会整段塞进一个块，embedding 模型直接截断，后半段等于没入库。

<details>
<summary>参考实现，先自己写再展开</summary>

```python
import numpy as np


def chunk_text(text, chunk_size=500, overlap=50):
    """按段落拼块，相邻块保留 overlap 重叠；超长段落硬切。
    保证每块长度不超过 chunk_size。"""
    if chunk_size < 1 or not 0 <= overlap < chunk_size:
        raise ValueError("需要 chunk_size >= 1 且 0 <= overlap < chunk_size")

    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""

    for para in paragraphs:
        if len(para) > chunk_size:
            # 超长段落：先把手头的块收尾，再按步长硬切，
            # 步长 = chunk_size - overlap，相邻片自带重叠
            if current:
                chunks.append(current)
                current = ""
            step = chunk_size - overlap
            pieces = [para[i:i + chunk_size]
                      for i in range(0, len(para), step)]
            chunks.extend(pieces[:-1])
            current = pieces[-1]
        elif len(current) + (2 if current else 0) + len(para) <= chunk_size:
            current += ("\n\n" if current else "") + para
        else:
            chunks.append(current)
            # 新块带上一块尾部做重叠。overlap=0 时尾部是空串——
            # 注意 current[-0:] 是整串，这个坑必须绕开。
            tail = current[-overlap:] if overlap else ""
            seeded = (tail + "\n\n" + para) if tail else para
            current = seeded if len(seeded) <= chunk_size else para

    if current:
        chunks.append(current)
    return chunks


class SimpleRAG:
    def __init__(self, embed_fn):
        # embed_fn: 收 list[str]，返回 (n, dim) 数组或等价的 list
        self.embed_fn = embed_fn
        self.chunks = []
        self.vectors = None

    def index(self, documents):
        """离线：切块 → 向量化 → 归一化。重复调用是重建，不是追加。"""
        self.chunks = [c for doc in documents for c in chunk_text(doc)]
        if not self.chunks:
            self.vectors = np.zeros((0, 0))
            return
        vectors = np.asarray(self.embed_fn(self.chunks), dtype=float)
        if vectors.ndim != 2 or vectors.shape[0] != len(self.chunks):
            raise ValueError("embed_fn 返回的形状和块数对不上")
        # 入库时归一化，检索时点积就等于余弦相似度
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        self.vectors = vectors / np.clip(norms, 1e-10, None)

    def retrieve(self, query, top_k=3):
        """在线：问题向量化 → 点积 → Top-K。"""
        if self.vectors is None:
            raise ValueError("请先调用 index() 建索引")
        if top_k < 1:
            raise ValueError("top_k 至少为 1")
        if not self.chunks:
            return []

        q_vec = np.asarray(self.embed_fn([query]), dtype=float)[0]
        if q_vec.shape[0] != self.vectors.shape[1]:
            raise ValueError("查询向量维度与索引不一致，embed_fn 换过？")
        q_vec = q_vec / max(np.linalg.norm(q_vec), 1e-10)

        scores = self.vectors @ q_vec
        top_idx = np.argsort(scores)[::-1][:top_k]
        return [(self.chunks[i], float(scores[i])) for i in top_idx]

    def answer(self, query, llm_fn, top_k=3, threshold=0.3):
        results = self.retrieve(query, top_k)
        # 最高分都过不了阈值，说明库里多半没这内容。
        # 老实说没找到，好过拿不相关材料硬编。
        if not results or results[0][1] < threshold:
            return "知识库中没有找到与该问题相关的信息。"

        context = "\n\n---\n\n".join(
            f"[片段 {i}] {chunk}" for i, (chunk, _) in enumerate(results, 1))
        prompt = ("请严格基于以下参考材料回答问题。"
                  "如果材料不足以回答，请明确说明，不要编造。\n\n"
                  f"参考材料：\n{context}\n\n问题：{query}")
        return llm_fn(prompt)
```

</details>

我盯住五件事：

1. **切块先段落、后硬切**：按段落拼是不想把一句话劈成两半（切块策略见 [07-rag/02](../07-rag/02-chunking-strategies.md)）；但超长段落必须硬切并保证块长有上限，这是我给自己定的硬指标，写完拿 `max(len(c))` 验。
2. **`current[-0:]` 的坑**：`overlap=0` 时 `current[-0:]` 不是空串，是整串。不绕开，新块会把上一块整块复制一遍，索引里全是重复内容，查出来还看不出毛病。
3. **归一化放入库时做**：查询时只剩一次矩阵乘法。点积等价于余弦相似度的前提是两边都归一化了，问题向量那侧我也做了（相似度度量见 [12-vector-db-embedding/04](../12-vector-db-embedding/04-similarity-metrics.md)）。
4. **阈值兜底**：检索永远能返回 Top-K，哪怕全是垃圾。没有阈值，模型就会拿垃圾材料一本正经地编（排查思路见 [07-rag/06](../07-rag/06-rag-troubleshooting.md)）。阈值 0.3 只是个起点，换 embedding 模型就得重新标定。
5. **暴力检索是有意的**：几千到几万块，numpy 一次矩阵乘法是毫秒级。引入向量数据库要付的代价是多一个要运维的服务，数据量没到那份上不值得（选型见 [12-vector-db-embedding/01](../12-vector-db-embedding/01-vector-db-selection.md)）。

## 可运行 Lab

`labs/cod-003/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。不连付费 API。

## 追问链

**L1（概念层）**：为什么不把整篇文档直接向量化，非要切块？
→ 两个原因。一是 embedding 模型有输入上限，超了就截断，尾巴等于不存在。二是整篇文档一个向量，语义被平均没了：查一个细节问题，整篇的向量和问题相似度被其他内容稀释。切块让「被检索的单位」和「能回答问题的单位」对齐。

**L2（工程层）**：复杂度？数据涨到百万级怎么改？混合检索怎么加？
→ 检索是 O(n·dim) 的矩阵乘法加 O(n log n) 排序；top_k 很小时排序可以换 `argpartition` 降到 O(n)。百万级暴力检索每次查询要算一百万次点积，延迟和内存都扛不住，换 ANN 近似检索（见 [12-vector-db-embedding/03](../12-vector-db-embedding/03-ann-hnsw.md)），实践中直接上 pgvector/Qdrant 这类现成的，同时解决持久化和增量更新——我这版是纯内存的，进程一重启索引就没了。混合检索再加一路 BM25 关键词检索，两路结果用 RRF 按排名倒数融合（见 [07-rag/03](../07-rag/03-hybrid-search.md)），好处是不用把两种分数硬凑到同一量纲。

**L3（限时与边界验真）**：面试官当场加边界——空文档、空查询怎么办？`top_k` 比块数还大呢？同一份文档索引两次呢？embedding 服务超时呢？
→ 空文档切出来零块，我让 `index` 存一个空矩阵，`retrieve` 直接返回空列表，`answer` 走「没找到」分支，不崩。空查询我会在入口拦，拿空串去向量化纯属浪费。`top_k` 超过块数，切片自然截断，返回全部，不用特殊处理。索引两次我定的是重建语义，先清空再建——追加语义容易把同一文档灌两遍还查不出来，真要增量更新得给文档带 id 做去重。embedding 超时属于调用层的事，套本章 Q5 的重试封装；但批量入库时一部分成功一部分失败更麻烦，要么整批重试，要么记录失败清单补跑，不能默默缺一块。限时手写我先写切块和检索主干，阈值和校验随后补。

## 常见踩坑

- 整篇文档做成一个向量。细节问题会被全文语义稀释，超长还会被截断。
- 分数低于阈值仍把材料交给模型。没找到就该说没找到。
- 同一文档索引两次却用追加。重复块会一直留在结果里。
- 把这版内存检索说成能扛百万级数据。进程一重启，索引就没了。

## 证据与来源

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401v4) — 论文一手源：检索外部知识再生成的原始设计
- [LangChain — Chunk documents for retrieval](https://docs.langchain.com/oss/python/langchain/chunking) — 官方文档：递归切分、按 token 计块长的工程做法
- [LangChain — Splitting recursively](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter) — 官方文档：`chunk_size`/`chunk_overlap` 参数语义，重叠防语义割裂
- 证据等级说明：检索增强与切块参数为一手源；阈值 0.3、暴力检索的适用规模是我自己的经验判断，换模型和数据要重测

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 限时 25 分钟手写切块+索引+检索+带阈值的回答，不看参考
- [ ] 亲手验三件事：超长段落切完每块不超上限、`overlap=0` 不复制上一块、空索引查询不崩
- [ ] L3 四个边界（空文档/空查询、top_k 过大、重复索引、embedding 超时）能逐个说清处理
