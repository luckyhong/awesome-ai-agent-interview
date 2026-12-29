"""Lab: Recall@K 和 MRR。检索和生成分开算。

python3 lab.py
"""


def recall_at_k(retrieved, relevant, k):
    top = set(retrieved[:k])
    if not relevant:
        return 0.0
    return len(top & set(relevant)) / len(relevant)


def mrr(retrieved, relevant):
    relevant = set(relevant)
    for rank, doc in enumerate(retrieved, start=1):
        if doc in relevant:
            return 1 / rank
    return 0.0


CASES = [
    {"retrieved": ["d2", "d9", "d1"], "relevant": ["d1"]},
    {"retrieved": ["d1", "d3", "d4"], "relevant": ["d1"]},
]


if __name__ == "__main__":
    for i, case in enumerate(CASES, 1):
        print(i, "Recall@1", recall_at_k(case["retrieved"], case["relevant"], 1),
              "MRR", round(mrr(case["retrieved"], case["relevant"]), 3))
