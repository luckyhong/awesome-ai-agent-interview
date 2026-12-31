"""Lab: 什么时候拆成两个工人。玩具，不是真实多 Agent 框架。

子任务互不依赖时，两个人可以同时做，步骤更少。
两个人同时改同一份结果时，后写的会盖掉先写的。
python3 lab.py
"""


def run_serial():
    # 一个工人按顺序做完两件独立的事
    return {"steps": 2, "notes": ["查天气", "查汇率"]}


def run_parallel_independent():
    # 两件独立的事各做一步，墙钟步数是 1
    return {"steps": 1, "notes": ["查天气", "查汇率"]}


def run_parallel_conflict():
    shared = {"text": ""}
    # 两个工人都读到空字符串，再各自写回去
    first = shared["text"] + "北京"
    second = shared["text"] + "上海"
    shared["text"] = first
    shared["text"] = second
    return shared["text"]


if __name__ == "__main__":
    print("一个工人", run_serial())
    print("两个工人、任务独立", run_parallel_independent())
    print("两个工人、同时改一份结果", run_parallel_conflict())
