"""Lab: 采样参数 —— 温度和 top-p 到底在动分布的哪一刀。

零依赖，python3 lab.py 直接跑。配套题目：
questions/01-llm-fundamentals/02-sampling-parameters.md

玩具 logits 模拟一个词表：第一名领先、后面拖着长尾。
看三个数：第一名概率、分布熵、top-p 截断后剩几个候选。
温度调的是陡峭程度，top-p 调的是候选池大小，两刀切的不是一回事。
"""
import math

# 玩具词表：8 个候选 token 的 logits，第一名明显领先
LOGITS = [3.0, 2.2, 1.8, 1.2, 0.6, 0.0, -0.8, -1.5]


def softmax(logits: list[float], temperature: float = 1.0) -> list[float]:
    if not logits or not math.isfinite(temperature) or temperature <= 0 or any(not math.isfinite(x) for x in logits):
        raise ValueError("finite nonempty logits and positive temperature required")
    # Subtract max before scaling to avoid overflow for small temperature.
    maximum = max(logits)
    scaled = [(x - maximum) / temperature for x in logits]
    m = max(scaled)
    exps = [math.exp(x - m) for x in scaled]
    s = sum(exps)
    return [e / s for e in exps]


def entropy(probs: list[float]) -> float:
    """分布熵（nat）：0 = 完全确定，越大越分散。"""
    return -sum(p * math.log(p) for p in probs if p > 0)


def top_p_pool(probs: list[float], p: float) -> int:
    """累积概率达到 p 需要几个候选（probs 需已按降序）。"""
    if not probs or not 0 < p <= 1 or any(not math.isfinite(x) or x < 0 for x in probs) or not math.isclose(sum(probs),1):
        raise ValueError("normalized probabilities and 0 < p <= 1 required")
    acc = 0.0
    for i, prob in enumerate(sorted(probs, reverse=True), 1):
        acc += prob
        if acc >= p:
            return i
    return len(probs)


if __name__ == "__main__":
    print("玩具词表 8 个候选，logits 第一名领先：")
    for t in (0.2, 0.7, 1.0, 1.5):
        probs = softmax(LOGITS, t)
        print(f"  温度 {t:<4} 第一名概率 {max(probs):.1%}  熵 {entropy(probs):.2f}  "
              f"top-p=0.9 候选池 {top_p_pool(probs, 0.9)} 个")
    print()
    probs = softmax(LOGITS, 1.0)
    print("温度固定 1.0，只动 top-p：")
    for p in (0.5, 0.9, 0.99):
        print(f"  top-p={p:<5} 候选池 {top_p_pool(probs, p)} 个")
    print()
    print("温度 0.2 时第一名吃掉九成多概率，top-p 切不切长尾几乎没区别；")
    print("温度拉高后分布摊平，top-p 才开始真正管事。两个参数别一起乱调。")
