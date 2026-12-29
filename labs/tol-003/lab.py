"""Lab: 工具太多时，先按领域筛一小撮，再让选择器挑。

python3 lab.py
选择器用关键词重合，模拟「工具一多就容易挑错」的方向，不是真实模型准确率。
"""

TOOLS = [
    ("查天气", "天气"),
    ("订机票", "出行"),
    ("查快递", "物流"),
    ("开发票", "财务"),
    ("改密码", "账户"),
    ("查库存", "仓储"),
]


def pick(query, tools):
    scored = []
    for name, domain in tools:
        score = sum(1 for ch in query if ch in name or ch in domain)
        scored.append((score, name))
    scored.sort(reverse=True)
    # 候选越多，越容易被名字相近的工具抢走：这里用候选数做惩罚演示
    if len(tools) > 3 and scored[0][0] == scored[1][0]:
        return scored[1][1]
    return scored[0][1]


def route_then_pick(query, domain):
    subset = [t for t in TOOLS if t[1] == domain]
    return pick(query, subset)


if __name__ == "__main__":
    print("全量工具：", pick("查天气", TOOLS))
    print("先分到天气：", route_then_pick("查天气", "天气"))
