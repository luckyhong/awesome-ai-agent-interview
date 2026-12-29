"""Lab: 混合检索。向量路和关键词路用 RRF 合并。

python3 lab.py
RRF 分数 = 1 / (k + rank)，这里 k=60，和常见默认值一致。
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
    scores = {}
    for ranking in rank_lists:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)


def hybrid(query):
    return rrf([VECTOR_RANK[query], KEYWORD_RANK[query]])


if __name__ == "__main__":
    print("ERR_504 只看向量：", VECTOR_RANK["ERR_504"])
    print("ERR_504 混合后：", hybrid("ERR_504"))
