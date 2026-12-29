"""Lab: 余弦、点积、欧氏距离。归一化之后，余弦和点积排序一致。

python3 lab.py
"""
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cosine(a, b):
    return dot(a, b) / (norm(a) * norm(b))


def euclidean(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def normalize(a):
    n = norm(a)
    return [x / n for x in a]


if __name__ == "__main__":
    q = [1.0, 0.0]
    same_dir = [3.0, 0.0]
    other = [0.0, 2.0]
    print("同方向余弦", cosine(q, same_dir), "欧氏", round(euclidean(q, same_dir), 3))
    print("垂直余弦", cosine(q, other))
