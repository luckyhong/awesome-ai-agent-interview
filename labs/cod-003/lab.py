"""Lab: 最简 RAG。向量用字袋，不依赖模型和 numpy。

python3 lab.py
"""
import math
import re


def tokenize(text):
    return re.findall(r"[\u4e00-\u9fff]|[^\W\u4e00-\u9fff]+", text.lower())


def embed(text):
    vec = {}
    for tok in tokenize(text):
        vec[tok] = vec.get(tok, 0) + 1
    return vec


def cosine(a, b):
    keys = set(a) | set(b)
    dot = sum(a.get(k, 0) * b.get(k, 0) for k in keys)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def chunk_text(text, size=40, overlap=8):
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("chunk 参数不合法")
    chunks, i = [], 0
    while i < len(text):
        chunks.append(text[i:i + size])
        if i + size >= len(text):
            break
        i += size - overlap
    return chunks


DOCS = [
    "退款期限从签收日起算最长三十天。",
    "今天食堂的红烧肉不错。",
    "物流显示包裹已从杭州发出。",
]


def build_index(docs=DOCS):
    rows = []
    for doc in docs:
        for chunk in chunk_text(doc, size=20, overlap=4):
            rows.append((chunk, embed(chunk)))
    return rows


def search(query, index, k=2, min_score=0.1):
    if type(k) is not int or k < 1 or not 0 < min_score <= 1:
        raise ValueError("invalid retrieval bounds")
    q = embed(query)
    ranked = sorted(index, key=lambda row: cosine(q, row[1]), reverse=True)
    return [row for row in ranked if cosine(q, row[1]) >= min_score][:k]


if __name__ == "__main__":
    hits = search("退款期限是多少天", build_index())
    for chunk, vec in hits:
        print(round(cosine(embed("退款期限是多少天"), vec), 3), chunk)
