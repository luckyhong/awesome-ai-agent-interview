"""Lab: 位置偏差。同一个裁判如果总选第一个，交换顺序就能看出来。

python3 lab.py
"""


def biased_judge(first, second):
    return first


def fair_judge(first, second):
    return max(first, second, key=lambda item: item["score"])


def swap_consistent(judge, a, b):
    left = judge(a, b)
    right = judge(b, a)
    return left["id"] == right["id"]


A = {"id": "短答案", "score": 0.9}
B = {"id": "长答案", "score": 0.4}


if __name__ == "__main__":
    print("偏心裁判交换后还一致吗", swap_consistent(biased_judge, A, B))
    print("按分数的裁判一致吗", swap_consistent(fair_judge, A, B))
