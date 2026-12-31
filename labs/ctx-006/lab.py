"""Toy exact prefix cache: counted character units and illustrative rates.

No provider API, real tokenization, partial-prefix caching or vendor pricing.
"""
WRITE = 1.25
READ = 0.10
PLAIN = 1.00


def simulate(prefixes, times=None, scopes=None, ttl=5):
    prefixes = list(prefixes)
    times = list(range(len(prefixes))) if times is None else list(times)
    scopes = ["default"] * len(prefixes) if scopes is None else list(scopes)
    if ttl <= 0 or len(prefixes) != len(times) or len(prefixes) != len(scopes):
        raise ValueError("invalid fixture")
    if any(b < a for a, b in zip(times, times[1:])):
        raise ValueError("time must be monotonic")
    store = {}
    cost = hits = hit_units = 0
    for prefix, now, scope in zip(prefixes, times, scopes):
        key = (scope, prefix)
        if key in store and now < store[key]:
            cost += READ * len(prefix)
            hits += 1
            hit_units += len(prefix)
        else:
            cost += WRITE * len(prefix)
            store[key] = now + ttl
    total_units = sum(len(p) for p in prefixes)
    return {"hits": hits, "hit_units": hit_units, "total_units": total_units,
            "cached_cost": round(cost, 2), "plain_cost": round(PLAIN * total_units, 2)}


if __name__ == "__main__":
    for desc, prefixes, times, scopes in (
        ("stable", ["A"*1000]*4, None, None),
        ("single", ["A"*1000], None, None),
        ("drift", ["A1", "A2"], None, None),
        ("expired", ["ABC"]*2, [0, 5], None),
        ("scoped", ["ABC"]*2, None, ["u1", "u2"]),
    ):
        print(desc, simulate(prefixes, times, scopes))
