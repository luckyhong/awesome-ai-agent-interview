"""Lab: 个性化记忆的写入和冲突覆盖。新偏好盖掉旧的，不让两条一起活着。

python3 lab.py
"""

STORE = {}


def remember(user, key, value, *, confirmed=False):
    # Simulated provenance gate only; no actual identity or consent verification.
    if not confirmed:
        raise ValueError("unconfirmed source")
    STORE.setdefault(user, {})
    old = STORE[user].get(key)
    STORE[user][key] = value
    return old


def recall(user, key):
    return STORE.get(user, {}).get(key)


def forget(user, key):
    STORE.get(user, {}).pop(key, None)


if __name__ == "__main__":
    remember("lin", "spice", "吃辣", confirmed=True)
    old = remember("lin", "spice", "不吃辣", confirmed=True)
    print("旧值", old, "现值", recall("lin", "spice"))
    forget("lin", "spice")
    print("删除后", recall("lin", "spice"))
