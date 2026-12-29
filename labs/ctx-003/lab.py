"""Lab: 全塞进去，还是用到再取。比的是上下文里实际留下多少字。

python3 lab.py
"""

DOCS = {
    "退款": "退款期限是三十天。" * 8,
    "物流": "包裹从杭州发出。" * 8,
    "发票": "发票在订单页下载。" * 8,
}


def stuff_all():
    return "".join(DOCS.values())


def just_in_time(topic):
    return DOCS[topic]


if __name__ == "__main__":
    print("全塞", len(stuff_all()))
    print("按需", len(just_in_time("退款")))
