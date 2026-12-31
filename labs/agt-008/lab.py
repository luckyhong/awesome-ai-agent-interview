"""Lab: 意图路由。规则先挡一层，分不清就不要硬送进业务。

零依赖，python3 lab.py 直接跑。
配套题目：questions/03-agent-fundamentals/08-intent-recognition-and-routing.md

先猜：一句里同时有退款和查物流，系统会走哪条？猜完再跑。
"""

ROUTES = {
    "refund": "退款流程",
    "shipping": "物流查询",
    "human": "转人工",
    "clarify": "先追问",
}


def classify(text):
    text = text.strip()
    if not text:
        return "clarify"
    hits = []
    if any(word in text for word in ("退款", "退货", "不想要了")):
        hits.append("refund")
    if any(word in text for word in ("物流", "快递", "到哪了")):
        hits.append("shipping")
    if len(hits) > 1:
        return "clarify"
    if len(hits) == 1:
        return hits[0]
    return "human"


def guarded_classify(text):
    # Narrow negation fixture, not a general language parser.
    if any(phrase in text for phrase in ("不要退款", "不想退款", "不申请退款")):
        return "clarify"
    return classify(text)


def route(text):
    intent = guarded_classify(text)
    return intent, ROUTES[intent]


if __name__ == "__main__":
    samples = [
        "我要退款",
        "快递到哪了",
        "退款之后快递到哪了",
        "不要退款，我想看看课程目录",
        "你们老板是谁",
        "",
    ]
    for sample in samples:
        intent, target = route(sample)
        shown = sample if sample else "（空）"
        print(f"{shown} -> baseline={classify(sample)} / guarded={intent} -> {target}")
