from lab import times, conflicting, merge
def test_critical_path():
    assert times([2,3],1,0) == (6,4)
def test_break_even():
    assert times([2,3],1,2) == (6,6)
def test_lost_update():
    assert conflicting() == ["progress"]
def test_disjoint_merge():
    assert merge([("catalog","A"),("progress","B")]) == {"catalog":"A","progress":"B"}
def test_duplicate_owner():
    try:
        merge([("catalog","A"),("catalog","B")])
    except ValueError:
        return
    raise AssertionError("duplicate accepted")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
