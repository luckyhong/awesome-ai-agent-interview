from lab import open_db,submit,claim
def test_atomic_rollback():
    db=open_db()
    assert not submit(db,"a","x",True)
    assert db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]==0
    assert db.execute("SELECT COUNT(*) FROM events").fetchone()[0]==0
    db.close()
def test_unique_scope():
    db=open_db()
    assert submit(db,"a","x") and not submit(db,"a","x") and submit(db,"b","x")
    assert db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]==2
    db.close()
def test_compare_and_set():
    db=open_db();submit(db,"a","x")
    assert not claim(db,"b","x",0)
    assert claim(db,"a","x",0)
    assert not claim(db,"a","x",0)
    assert db.execute("SELECT version FROM tasks").fetchone()[0]==1
    db.close()

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
