import lab


def setup_function():
    lab.STORE.clear()


def test_overwrite_conflict():
    lab.STORE.clear()
    lab.remember("lin", "spice", "吃辣", confirmed=True)
    old = lab.remember("lin", "spice", "不吃辣", confirmed=True)
    assert old == "吃辣"
    assert lab.recall("lin", "spice") == "不吃辣"
    assert list(lab.STORE["lin"]) == ["spice"]


def test_users_are_isolated():
    lab.STORE.clear()
    lab.remember("lin", "city", "杭州", confirmed=True)
    lab.remember("zhou", "city", "上海", confirmed=True)
    assert lab.recall("lin", "city") == "杭州"


def test_unconfirmed_not_written():
    lab.STORE.clear()
    try:
        lab.remember("lin", "city", "Other")
    except ValueError:
        pass
    else:
        raise AssertionError("unconfirmed record accepted")
    assert lab.recall("lin", "city") is None


def test_delete_is_scoped():
    lab.STORE.clear()
    lab.remember("lin", "city", "杭州", confirmed=True)
    lab.remember("zhou", "city", "上海", confirmed=True)
    lab.forget("lin", "city")
    assert lab.recall("lin", "city") is None
    assert lab.recall("zhou", "city") == "上海"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
