"""Lab: 前缀缓存命中条件。前缀差一个字就 miss。

python3 lab.py
价格用相对单位，只演示「写一次、读多次」和「只用一次」的差别。
"""

WRITE = 1.25
READ = 0.10
PLAIN = 1.00


def cache_key(prefix):
    return prefix


def simulate(prefixes):
    store = {}
    cost = 0.0
    hits = 0
    for prefix in prefixes:
        key = cache_key(prefix)
        if key in store:
            cost += READ * len(prefix)
            hits += 1
        else:
            cost += WRITE * len(prefix)
            store[key] = True
    plain = sum(PLAIN * len(p) for p in prefixes)
    return {"hits": hits, "cached_cost": round(cost, 2), "plain_cost": round(plain, 2)}


if __name__ == "__main__":
    stable = ["系统提示+工具定义"] * 4
    drifting = [f"系统提示+工具定义+时间{i}" for i in range(4)]
    print("前缀稳定：", simulate(stable))
    print("前缀每次都变：", simulate(drifting))
