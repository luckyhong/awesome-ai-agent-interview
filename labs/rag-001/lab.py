"""Lab: RAG 在线检索的最小骨架。生成用模板，不调用模型。

python3 lab.py
"""
from collections import Counter


DOCS = {
    "policy": "退款期限是签收后三十天，吊牌要在。",
    "food": "食堂今天供应红烧肉。",
    "ship": "包裹从杭州仓发出。",
}


def score(query, text):
    q = Counter(query)
    d = Counter(text)
    return sum(min(q[t], d[t]) for t in q)


def retrieve(query, k=1):
    ranked = sorted(DOCS.items(), key=lambda item: score(query, item[1]), reverse=True)
    return ranked[:k]


def answer(query):
    hits = retrieve(query, k=1)
    if not hits or score(query, hits[0][1]) == 0:
        return "资料里没找到"
    return f"根据 {hits[0][0]}：{hits[0][1]}"


if __name__ == "__main__":
    print(answer("退款期限"))
    print(answer("明天天气"))
