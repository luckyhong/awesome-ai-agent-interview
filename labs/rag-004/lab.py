"""Fixed lexical ranking / reranking fixture. No real cross-encoder.

The only full evidence piece is d. It is intentionally low in the rough list;
a reranker can only promote it if it is in the candidate set.
"""
CANDIDATES = [
    ("a", "退款期限三十天，请阅读细则"),
    ("b", "退款期限三十天，活动宣传页"),
    ("c", "食堂菜单，与课程无关"),
    ("d", "签收后三十日内退货，吊牌未拆可全额返款"),
]
QUERY = "退款期限三十天，吊牌拆了能退吗"


def rough_score(query, text):
    return sum(1 for ch in set(query) if ch in text)


def rerank_score(query, text):
    # Deliberately scripted for this exact query's evidence needs.
    keys = (("签收",), ("三十日", "三十天"), ("吊牌",), ("退货", "退款", "返款"))
    return sum(any(word in text for word in group) for group in keys)


def pipeline(query, first_k=3):
    if first_k < 1:
        raise ValueError("positive candidate depth required")
    rough = sorted(CANDIDATES, key=lambda item: rough_score(query, item[1]), reverse=True)[:first_k]
    return sorted(rough, key=lambda item: rerank_score(query, item[1]), reverse=True)


if __name__ == "__main__":
    for k in (2, 4):
        rough = sorted(CANDIDATES, key=lambda item: rough_score(QUERY, item[1]), reverse=True)[:k]
        print("N=", k, "初筛:", [x[0] for x in rough], "重排:", [x[0] for x in pipeline(QUERY, k)])
