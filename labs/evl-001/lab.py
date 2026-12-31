"""Probability and evaluation gate examples, with no model API calls.

The probability formulas assume independent trials with the same success p.
The score and confusion-matrix examples are synthetic, not model measurements.
"""
import math


def _probability(value):
    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("expected a finite number in [0, 1]")


def _attempts(k):
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")


def pass_at_k(p: float, k: int) -> float:
    _probability(p)
    _attempts(k)
    return 1 - (1 - p) ** k


def pass_pow_k(p: float, k: int) -> float:
    _probability(p)
    _attempts(k)
    return p ** k


def required_p_for_reliability(target: float, k: int) -> float:
    _probability(target)
    _attempts(k)
    return target ** (1 / k)


def judge_agreement(tp: int, fp: int, fn: int, tn: int) -> dict:
    """Undefined metrics are None, not fabricated zeroes."""
    counts = (tp, fp, fn, tn)
    if any(type(n) is not int or n < 0 for n in counts) or not sum(counts):
        raise ValueError("confusion matrix requires a non-empty sample and non-negative counts")
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    return {"precision": precision, "recall": recall, "accuracy": (tp + tn) / sum(counts)}


def ci_gate(scores: list[float], baseline: float, tolerance: float = 0.02, *, critical_failures=0) -> bool:
    """A teaching gate: average score AND zero critical failures.

    Real gates also compare the same tasks, versions and grading rules; a
    single aggregate score cannot establish statistical significance.
    """
    _probability(baseline)
    _probability(tolerance)
    if type(critical_failures) is not int or critical_failures < 0:
        raise ValueError("invalid critical failure count")
    if not scores:
        return False
    for score in scores:
        _probability(score)
    return critical_failures == 0 and sum(scores) / len(scores) >= baseline - tolerance


if __name__ == "__main__":
    print("Independent trials, p=0.80:")
    for k in (1, 3, 5, 10):
        print(f"  k={k:<3} pass@{k}={pass_at_k(0.8, k):.4f}   pass^{k}={pass_pow_k(0.8, k):.4f}")
    print(f"Required p for 10 successes with probability 90%: {required_p_for_reliability(0.9, 10):.4f}")
    m = judge_agreement(tp=70, fp=30, fn=0, tn=0)
    print(f"Always-pass judge (100 synthetic labels): accuracy={m['accuracy']:.2f}, precision={m['precision']:.2f}, recall={m['recall']:.2f}")
    print("High average, one critical failure:", ci_gate([1, 1, 1, 1, 0], 0.8, critical_failures=1))
