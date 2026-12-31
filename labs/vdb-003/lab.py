"""Lab: 玩具版分层近邻。不是 HNSW 实现。

上层只留少数点，先找到大概位置；下层再在附近细比。
python3 lab.py
"""

POINTS = {
    "a": (0.0, 0.0),
    "b": (1.0, 0.0),
    "c": (0.0, 1.0),
    "d": (5.0, 5.0),
    "e": (5.2, 4.8),
    "f": (8.0, 1.0),
}
# Upper entries and precomputed toy neighborhoods. Not a graph index.
# Do not scan all points at query time to construct neighborhoods.
TOP = ["a", "d", "f"]
QUERY = (5.1, 5.0)
NEIGHBORHOODS = {"a": ["a", "b", "c"], "d": ["d", "e"], "f": ["f"]}
MISS_QUERY = (-1, 7)


def dist(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5


def nearest(names, query):
    return min(names, key=lambda name: dist(POINTS[name], query))


def search(query):
    entry = nearest(TOP, query)
    # 下层：只看入口附近的点，不扫全部
    local = NEIGHBORHOODS[entry]
    best = nearest(local, query)
    return entry, local, best


if __name__ == "__main__":
    entry, local, best = search(QUERY)
    exact = nearest(list(POINTS), QUERY)
    print("上层先落到", entry)
    print("下层只比", local, "得到", best)
    print("全量最近邻是", exact)
    print("近似漏检:", MISS_QUERY, search(MISS_QUERY)[-1], nearest(list(POINTS), MISS_QUERY))
