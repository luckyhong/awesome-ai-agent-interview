"""Lab: pass@k vs pass^k —— 为什么 Agent 评测不能只跑一次。

零依赖，python3 lab.py 直接跑。配套题目见 ../question.md。
核心直觉：单次成功率 80% 的 Agent，跑 5 次至少成功一次的概率是 99.7%（pass@5），
但连续 5 次全对的概率只有 32.8%（pass^5）。面试里报哪个数，暴露你懂不懂可靠性。
"""
import math


def pass_at_k(p: float, k: int) -> float:
    """k 次尝试至少成功 1 次的概率（适合可重试、可挑选的场景）。"""
    return 1 - (1 - p) ** k


def pass_pow_k(p: float, k: int) -> float:
    """k 次尝试全部成功的概率（适合生产环境连续可靠的场景）。"""
    return p ** k


def required_p_for_reliability(target: float, k: int) -> float:
    """想让 pass^k 达到 target，单次成功率至少要多少。"""
    return target ** (1 / k)


def judge_agreement(tp: int, fp: int, fn: int, tn: int) -> dict:
    """LLM-as-Judge 与人工标注的混淆矩阵 → 精确率/召回率。
    只报 accuracy 会骗人：judge 全判通过时 accuracy 也可能不低。"""
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    accuracy = (tp + tn) / (tp + fp + fn + tn)
    return {"precision": precision, "recall": recall, "accuracy": accuracy}


def ci_gate(scores: list[float], baseline: float, tolerance: float = 0.02) -> bool:
    """Eval CI 门禁：新版本均分不低于基线 - 容忍带，才许合并。"""
    return sum(scores) / len(scores) >= baseline - tolerance


if __name__ == "__main__":
    print("单次成功率 p=0.80 的 Agent：")
    for k in (1, 3, 5, 10):
        print(f"  k={k:<3} pass@{k}={pass_at_k(0.8, k):.4f}   pass^{k}={pass_pow_k(0.8, k):.4f}")
    print()
    print("想让连续 10 次全对的概率达到 90%，单次成功率至少要 "
          f"{required_p_for_reliability(0.9, 10):.4f}")
    print()
    m = judge_agreement(tp=70, fp=25, fn=5, tn=0)
    print(f"一个几乎全判通过的 Judge：accuracy={m['accuracy']:.2f} "
          f"precision={m['precision']:.2f} recall={m['recall']:.2f} —— accuracy 在骗人")
    print()
    print("CI 门禁（基线 0.82）：", "放行" if ci_gate([0.81, 0.83, 0.80], 0.82) else "拦截")
