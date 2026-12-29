import lab


def setup_function():
    lab.STORE.clear()


def test_overwrite_conflict():
    lab.STORE.clear()
    lab.remember("lin", "spice", "吃辣")
    old = lab.remember("lin", "spice", "不吃辣")
    assert old == "吃辣"
    assert lab.recall("lin", "spice") == "不吃辣"
    assert list(lab.STORE["lin"]) == ["spice"]


def test_users_are_isolated():
    lab.STORE.clear()
    lab.remember("lin", "city", "杭州")
    lab.remember("zhou", "city", "上海")
    assert lab.recall("lin", "city") == "杭州"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
