from lab import State
def test_stale_then_retry():
    s=State("alice")
    assert s.apply("alice",0,"catalog",{"catalog":"A"})=="applied"
    assert s.apply("alice",0,"progress",{"progress":"B"})=="stale"
    assert s.apply("alice",1,"progress",{"progress":"B"})=="applied"
    assert s.data=={"catalog":"A","progress":"B"}
def test_duplicate_no_version_change():
    s=State("alice")
    s.apply("alice",0,"x",{"a":1})
    assert s.apply("alice",0,"x",{"a":1})=="duplicate"
    assert s.version==1
def test_same_id_diff_payload():
    s=State("alice")
    s.apply("alice",0,"x",{"a":1})
    assert s.apply("alice",1,"x",{"a":2})=="conflict"
    assert s.data=={"a":1}
def test_cross_tenant():
    s=State("alice")
    assert s.apply("bob",0,"x",{"a":1})=="denied"
    assert s.version==0 and not s.data

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
