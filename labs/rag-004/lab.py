"""Lab: 先粗召回，再按更严的重合度重排。

python3 lab.py
"""

CANDIDATES = [
    ("a", "退款要在三十天内申请"),
    ("b", "退款政策写在售后页，但没说期限"),
    ("c", "食堂菜单和退款无关"),
    ("d", "签收后三十天内可退款"),
]


def rough_score(query, text):
    return sum(1 for ch in set(query) if ch in text)


def rerank_score(query, text):
    # 重排更看关键短语是否同时出现
    keys = ["退款", "三十天"]
    return sum(1 for k in keys if k in text) * 10 + rough_score(query, text)


def pipeline(query, first_k=3):
    rough = sorted(CANDIDATES, key=lambda item: rough_score(query, item[1]), reverse=True)[:first_k]
    return sorted(rough, key=lambda item: rerank_score(query, item[1]), reverse=True)


if __name__ == "__main__":
    print("重排前粗召回前三：")
    rough = sorted(CANDIDATES, key=lambda item: rough_score("退款期限三十天", item[1]), reverse=True)[:3]
    for item in rough:
        print(item)
    print("重排后：")
    for item in pipeline("退款期限三十天"):
        print(item)
