"""Lab 自检。python3 test_lab.py"""
from lab import QUERY, search, nearest, POINTS, MISS_QUERY


def test_layered_search_matches_exact_on_this_toy():
    entry, local, best = search(QUERY)
    assert entry == "d"
    assert set(local) == {"d", "e"}
    assert best == nearest(list(POINTS), QUERY)


def test_approximate_can_miss_exact():
    assert search(MISS_QUERY)[-1] == "d"
    assert nearest(list(POINTS), MISS_QUERY) == "c"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
