from lab import Memory


def test_expiry_boundary():
    m = Memory()
    m.write("a", "today", 1, "20", expiry=10)
    assert m.recall("a", "today", 9) == "20"
    assert m.recall("a", "today", 10) is None


def test_deletion_and_late_event():
    m = Memory()
    m.write("a", "time", 1, "20")
    assert m.delete("a", "time", 2)
    assert not m.write("a", "time", 1, "old")
    assert not m.write("a", "time", 2, "duplicate")
    assert m.recall("a", "time", 5) is None


def test_user_isolation():
    m = Memory()
    m.write("a", "time", 1, "20")
    m.write("b", "time", 1, "40")
    m.delete("a", "time", 2)
    assert m.recall("b", "time", 10) == "40"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
