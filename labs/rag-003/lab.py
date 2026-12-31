"""Lab: 混合检索。向量路和关键词路用 RRF 合并。

python3 lab.py
固定排名夹具，不真实计算向量或 BM25。RRF 采用 k=60 演示原始公式。
"""

DOCS = {
    "semantic": "怎样把买来的衣服退回去并拿到钱",
    "keyword": "错误码 ERR_504 表示网关超时",
    "noise": "今天天气不错适合出门",
}

VECTOR_RANK = {
    "退货退款": ["semantic", "noise", "keyword"],
    "ERR_504": ["noise", "keyword", "semantic"],
}
KEYWORD_RANK = {
    "退货退款": ["semantic", "keyword", "noise"],
    "ERR_504": ["keyword", "semantic", "noise"],
}


def rrf(rank_lists, k=60):
    if k <= 0:
        raise ValueError("k must be positive")
    scores = {}
    for ranking in rank_lists:
        if len(set(ranking)) != len(ranking):
            raise ValueError("duplicate document in a ranking")
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    return sorted(scores, key=lambda doc: (-scores[doc], doc))


def hybrid(query):
    return rrf([VECTOR_RANK[query], KEYWORD_RANK[query]])


COUNTEREXAMPLE = [["A", "B", "C", "D", "E"], ["D", "B", "E", "C", "A"]]


if __name__ == "__main__":
    print("ERR_504 只看向量：", VECTOR_RANK["ERR_504"])
    print("ERR_504 混合后：", hybrid("ERR_504"))
    print("反例（词法首位 A）：", rrf(COUNTEREXAMPLE), "A 是否在 Top-2", "A" in rrf(COUNTEREXAMPLE)[:2])
