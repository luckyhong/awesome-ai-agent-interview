from tempfile import TemporaryDirectory
from pathlib import Path
from lab import connect, submit, status, work, effect_count, SimulatedCrash


def test_restart_after_effect():
    with TemporaryDirectory() as temp:
        path = Path(temp) / "test.db"
        db = connect(path)
        submit(db, "J1", "C101")
        try:
            work(db, "J1", crash_after_effect=True)
        except SimulatedCrash:
            pass
        else:
            raise AssertionError("failure not injected")
        assert status(db, "J1") == ("running", None) and effect_count(db) == 1
        db.close()
        db = connect(path)
        assert status(db, "J1") == ("running", None)
        assert work(db, "J1") == "report:C101"
        assert status(db, "J1") == ("succeeded", "report:C101")
        assert effect_count(db) == 1
        db.close()


def test_repeat_submission_and_completion():
    db = connect(":memory:")
    assert submit(db, "J1", "C101") == submit(db, "J1", "C101")
    assert work(db, "J1") == work(db, "J1") and effect_count(db) == 1
    db.close()


def test_id_payload_collision():
    db = connect(":memory:")
    submit(db, "J1", "C101")
    try:
        submit(db, "J1", "C102")
    except ValueError:
        pass
    else:
        raise AssertionError("conflicting payload accepted")
    assert status(db, "J1")[0] == "queued"
    assert effect_count(db) == 0
    db.close()


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
