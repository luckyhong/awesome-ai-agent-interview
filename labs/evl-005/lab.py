"""Fixed evidence IDs and retrieval metrics. No generation or Ragas call."""


def top_ids(retrieved, k):
    if k <= 0:
        raise ValueError("K must be positive")
    return set(retrieved[:k])


def recall_at_k(retrieved, relevant, k):
    labels = set(relevant)
    top = top_ids(retrieved, k)
    return len(top & labels) / len(labels) if labels else None


def precision_at_k(retrieved, relevant, k):
    # Fixed K slots; duplicates cannot increase the numerator.
    return len(top_ids(retrieved, k) & set(relevant)) / k


def reciprocal_rank(retrieved, relevant):
    labels = set(relevant)
    if not labels:
        return None
    for rank, doc in enumerate(retrieved, start=1):
        if doc in labels:
            return 1 / rank
    return 0.0


def all_evidence(retrieved, relevant, k):
    labels = set(relevant)
    top = top_ids(retrieved, k)
    return labels <= top if labels else None


def macro(values):
    valid = [value for value in values if value is not None]
    return (sum(valid) / len(valid) if valid else None, len(valid))


CASES = [
    (["C", "A", "D"], ["A", "B"]),
    (["A", "C", "D"], ["A", "B"]),
    (["A", "B", "C"], ["A", "B"]),
    (["C"], []),
]


if __name__ == "__main__":
    ranks = []
    for retrieved, relevant in CASES:
        rr = reciprocal_rank(retrieved, relevant)
        ranks.append(rr)
        print(retrieved, relevant, "R@3", recall_at_k(retrieved, relevant, 3),
              "P@3", precision_at_k(retrieved, relevant, 3), "RR", rr,
              "all evidence", all_evidence(retrieved, relevant, 3))
    print("MRR, valid queries", macro(ranks))
