"""Lab 自检。python3 test_lab.py"""
from lab import QUERY, search, nearest, POINTS


def test_layered_search_matches_exact_on_this_toy():
    entry, local, best = search(QUERY)
    assert entry == "d"
    assert set(local) == {"d", "e"}
    assert best == nearest(list(POINTS), QUERY)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
