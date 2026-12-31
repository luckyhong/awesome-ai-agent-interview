"""Lab: 玩具版 Lost in the Middle。

不是真实模型。开头和结尾更容易被看见。中间那句即使写对了，分数也会掉下去。
python3 lab.py
"""

FILLER = [
    "运费说明，和退款条件无关。",
    "会员积分规则，和这次问题无关。",
    "发票开具时间，也不是退款条件。",
    "包装破损怎么拍照，仍然不是答案。",
]
ANSWER = "虚构课程规则：质量问题 15 天内可退。"


def position_weight(index, n):
    edge = min(index, n - 1 - index)
    return 1.0 / (1 + edge)


def build(answer_at):
    docs = FILLER[:]
    docs.insert(answer_at, ANSWER)
    return docs


def scores_for(docs):
    n = len(docs)
    scores = []
    for i, text in enumerate(docs):
        keyword = 1.0 if "可退" in text else 0.2
        scores.append(round(keyword * position_weight(i, n), 2))
    return scores


def budget(total, reserve, parts):
    if total<=0 or not 0<=reserve<=total or any(v<0 for v in parts):
        raise ValueError("invalid budget")
    return total-reserve, sum(parts), max(0,sum(parts)-(total-reserve))


if __name__ == "__main__":
    print("budget, input, overflow",budget(8192,2048,[500,400,1500,3000,900]))
    print("以下位置权重人为设定，不是模型测量")
    for pos in (0, 2, 4):
        docs = build(pos)
        scores = scores_for(docs)
        print(f"答案放在位置 {pos}: 答案分数 {scores[pos]}  全部分数 {scores}")
