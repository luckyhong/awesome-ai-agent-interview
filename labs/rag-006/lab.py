"""Lab: RAG 排查二分。先把正确材料塞进去，看是检索锅还是生成锅。

python3 lab.py
生成器用一个死板的规则模拟：材料里有「三十天」才能答对。
"""

CORPUS = {
    "good": "退款期限是签收后三十天。",
    "bad": "退款请联系客服。",
}


def retrieve(query):
    # 故意写坏：问退款期限时返回了不含答案的段落
    return CORPUS["bad"]


def generate(context):
    return "三十天" if "三十天" in context else "不知道"


def diagnose(query, gold_passage):
    retrieved = retrieve(query)
    first = generate(retrieved)
    if first == "三十天":
        return "这次答对了，先不用二分"
    oracle = generate(gold_passage)
    if oracle == "三十天":
        return "检索问题"
    return "生成问题"


if __name__ == "__main__":
    print(diagnose("退款期限", CORPUS["good"]))
