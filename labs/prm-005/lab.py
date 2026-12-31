"""Lab: 多数投票什么时候有用。答案是预先写好的，不调用模型。

几条路径给出同一个正确答案，投票能压过一次跑偏。
每次答案都一样时，投多少次都不会变。
模型每次都错成同一个答案时，投票只会让错误更整齐。
python3 lab.py
"""
from collections import Counter


def vote(answers):
    return Counter(answers).most_common(1)[0][0]


RUNS = {
    "scattered_errors": ["42", "41", "42", "7", "42"],
    "always_same": ["42", "42", "42", "42", "42"],
    "systematic_wrong": ["41", "41", "42", "41", "41"],
}


if __name__ == "__main__":
    for name, answers in RUNS.items():
        print(name, answers, "->", vote(answers))
