from lab import catalog, execute
def test_isolated_cache():
    cache = {}
    assert catalog("alice", "course", {"read"}, 1, cache) == ("alice:get",)
    assert catalog("bob", "course", {"read"}, 1, cache) == ("bob:get",)
    assert execute("bob","course",{"read"},"alice:get",1,cache) == "denied"
def test_wrong_audience():
    assert execute("alice","other",{"read"},"alice:get",1,{}) == "denied"
def test_scope_change():
    cache = {}
    assert execute("alice","course",{"read"},"alice:get",1,cache) == "read"
    assert execute("alice","course",set(),"alice:get",1,cache) == "denied"
def test_version_separation():
    cache = {}
    assert "preview" not in catalog("alice","course",{"read"},1,cache)
    assert "preview" in catalog("alice","course",{"read"},2,cache)
    assert execute("alice","course",{"read"},"preview",1,cache) == "denied"
def test_unknown_write():
    assert execute("alice","course",{"read"},"save",2,{}) == "denied"

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
