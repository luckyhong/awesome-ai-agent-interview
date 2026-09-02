# Q3. 手写一个最简版的 RAG 检索流程

`难度` ⭐⭐⭐ · `标签` #代码题 #RAG #手写实现 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 最简版包含四个部分：切块（把长文档按语义边界切成带重叠的小片段）→ 向量化并建索引（离线）→ 查询时向量化问题并计算相似度取 Top-K → 把检索到的片段拼进 Prompt 生成回答。下面用 numpy 实现暴力检索（小数据量下完全够用，不需要引入向量数据库），突出核心流程而不是工程细节。

## 详细解析

```python
import numpy as np

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    按段落边界切块，尽量不切断语义；超过 chunk_size 才切，相邻块保留 overlap 重叠。
    真实项目建议用成熟的递归切分器，这里为了展示核心思路做简化。
    """
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""

    for para in paragraphs:
        if len(current) + len(para) <= chunk_size:
            current += ("\n\n" if current else "") + para
        else:
            if current:
                chunks.append(current)
            # 新块开头带上一块的尾部做重叠，避免跨块的语义被切断
            current = (current[-overlap:] + "\n\n" + para) if current else para

    if current:
        chunks.append(current)
    return chunks


class SimpleRAG:
    def __init__(self, embed_fn):
        # embed_fn: 接收 list[str]，返回 shape 为 (n, dim) 的 numpy 数组
        self.embed_fn = embed_fn
        self.chunks: list[str] = []
        self.vectors: np.ndarray | None = None

    def index(self, documents: list[str]) -> None:
        """离线阶段：切块 → 向量化 → 归一化后存起来"""
        for doc in documents:
            self.chunks.extend(chunk_text(doc))

        vectors = self.embed_fn(self.chunks)
        # 预先归一化：之后用点积就等价于余弦相似度，检索时省一次除法
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        self.vectors = vectors / np.clip(norms, 1e-10, None)

    def retrieve(self, query: str, top_k: int = 3) -> list[tuple[str, float]]:
        """在线阶段：查询向量化 → 算相似度 → 取 Top-K"""
        if self.vectors is None:
            raise ValueError("请先调用 index() 构建索引")

        q_vec = self.embed_fn([query])[0]
        q_vec = q_vec / max(np.linalg.norm(q_vec), 1e-10)

        # 已归一化，点积即余弦相似度；小数据量下暴力检索完全够用
        scores = self.vectors @ q_vec
        top_idx = np.argsort(scores)[::-1][:top_k]
        return [(self.chunks[i], float(scores[i])) for i in top_idx]

    def answer(self, query: str, llm_fn, top_k: int = 3, threshold: float = 0.3) -> str:
        results = self.retrieve(query, top_k)

        # 相似度普遍很低说明知识库里大概率没有相关内容，
        # 诚实返回"没找到"，好过拿不相关材料硬编一个答案
        if not results or results[0][1] < threshold:
            return "知识库中没有找到与该问题相关的信息。"

        context = "\n\n---\n\n".join(
            f"[片段 {i}] {chunk}" for i, (chunk, _) in enumerate(results, 1)
        )
        prompt = (
            "请严格基于以下参考材料回答问题。"
            "如果材料不足以回答，请明确说明，不要编造。\n\n"
            f"参考材料：\n{context}\n\n问题：{query}"
        )
        return llm_fn(prompt)
```

**这段实现体现的几个关键设计点**：

1. **切块按语义边界而非固定字符数硬切**：按段落组织，避免把一句话从中间切断（详见 [07-rag/02](../07-rag/02-chunking-strategies.md)）；相邻块保留 overlap，防止跨越边界的语义被割裂
2. **预先归一化 + 点积**：向量在入库时就归一化，检索时直接用点积，数学上等价于余弦相似度但少一次除法运算（详见 [12-vector-db-embedding/04](../12-vector-db-embedding/04-similarity-metrics.md)）
3. **相似度阈值兜底**：检索分数普遍很低时，诚实返回"没找到"而不是拿一堆不相关材料让模型硬编——这是实际项目里非常重要但常被忽略的一环（详见 [07-rag/06](../07-rag/06-rag-troubleshooting.md)）
4. **Prompt 里明确约束"基于材料回答、不要编造"**：降低忠实性幻觉的概率
5. **暴力检索是有意为之**：几千到几万条 chunk 的规模下，numpy 的矩阵运算做暴力检索延迟完全可接受，没必要引入向量数据库增加架构复杂度（详见 [12-vector-db-embedding/01](../12-vector-db-embedding/01-vector-db-selection.md)）

## 面试官可能追问

- 追问 1：数据量涨到百万级，这段代码要怎么改？（答题方向：暴力检索的复杂度是 O(n)，百万级时每次查询要算一百万次点积，延迟不可接受，需要换成 ANN 近似检索（详见 [12-vector-db-embedding/03](../12-vector-db-embedding/03-ann-hnsw.md)）——实践中直接引入向量数据库（pgvector/Qdrant 等）而不是自己实现 HNSW，同时还要考虑向量的持久化存储（现在的实现是纯内存的，进程重启就没了）和增量更新能力）
- 追问 2：怎么给这段代码加上混合检索？（答题方向：额外维护一路 BM25 关键词检索（Python 里可以用 `rank_bm25` 这类库），查询时两路分别检索得到各自的排序结果，再用 RRF（按排名倒数加权求和）融合成最终排序（详见 [07-rag/03](../07-rag/03-hybrid-search.md)）；RRF 的好处是不需要把两路分数归一化到同一量纲，实现简单且效果稳健）

## 参考资料

- [Pinecone - Chunking Strategies](https://www.pinecone.io/learn/chunking-strategies/) — 切块策略的工程实践参考
