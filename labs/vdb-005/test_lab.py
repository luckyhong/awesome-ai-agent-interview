from lab import Index


def seeded():
    db = Index()
    assert db.stage("p", 1, ["30d"])
    assert db.publish("p", 1, 1)
    return db


def test_incomplete_keeps_active():
    db = seeded()
    db.stage("p", 2, ["7d"])
    assert not db.publish("p", 2, 2)
    assert db.read("p") == (1, ("30d",))


def test_switch_reads_only_new():
    db = seeded()
    db.stage("p", 2, ["7d", "tag"])
    assert db.publish("p", 2, 2)
    assert db.read("p") == (2, ("7d", "tag"))


def test_stale_and_duplicate_publication():
    db = seeded()
    db.stage("p", 2, ["7d"])
    db.stage("p", 3, ["14d"])
    assert db.publish("p", 3, 1)
    assert not db.publish("p", 2, 1)
    assert not db.publish("p", 3, 1)
    assert db.read("p") == (3, ("14d",))


def test_delete_prevents_resurrection():
    db = seeded()
    db.stage("p", 2, ["new"])
    assert db.delete("p", 3)
    assert not db.publish("p", 2, 1)
    assert not db.stage("p", 1, ["old"])
    assert db.read("p") is None


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
