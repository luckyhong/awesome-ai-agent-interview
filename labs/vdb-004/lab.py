"""Lab: 余弦、点积、欧氏距离。归一化之后，余弦和点积排序一致。

python3 lab.py
"""
import math


def validate(a, b=None):
    if not a or (b is not None and len(a) != len(b)):
        raise ValueError("empty or mismatched vector dimensions")
    if not all(math.isfinite(x) for x in a) or (b is not None and not all(math.isfinite(x) for x in b)):
        raise ValueError("non-finite vector coordinate")


def dot(a, b):
    validate(a, b)
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cosine(a, b):
    validate(a, b)
    product = norm(a) * norm(b)
    if product == 0:
        raise ValueError("cosine undefined for zero vectors")
    return dot(a, b) / product


def euclidean(a, b):
    validate(a, b)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def normalize(a):
    n = norm(a)
    if n == 0:
        raise ValueError("zero vector cannot be normalized")
    return [x / n for x in a]


if __name__ == "__main__":
    q = [1.0, 0.0]
    same_dir = [3.0, 0.0]
    other = [0.0, 2.0]
    print("同方向余弦", cosine(q, same_dir), "欧氏", round(euclidean(q, same_dir), 3))
    print("垂直余弦", cosine(q, other))
