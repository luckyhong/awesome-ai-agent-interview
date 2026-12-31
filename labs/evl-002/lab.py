"""Scripted judge fixture: swap consistency does not establish correctness."""
A = {"id": "short", "score": .9}
B = {"id": "long", "score": .4}
GOLD = "short"


def biased_judge(first, second):
    return first["id"]


def fair_judge(first, second):
    if first["score"] == second["score"]:
        return "tie"
    return max(first, second, key=lambda x: x["score"])["id"]


def stable_wrong(first, second):
    return "long"


def swap_consistent(judge, a, b):
    return judge(a, b) == judge(b, a)


def gold_correct(judge, a, b):
    return judge(a, b) == GOLD and judge(b, a) == GOLD


if __name__ == "__main__":
    for judge in (biased_judge, fair_judge, stable_wrong):
        print(judge.__name__, "swap consistent", swap_consistent(judge, A, B),
              "gold correct both orders", gold_correct(judge, A, B))
