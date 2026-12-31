from lab import run, Service, resume
def test_paths():
    assert run(True)==["decide","tool","decide","done"]
    assert run(False)==["decide","done"]
def test_crash_replay():
    s=Service(); cp={"op":"a","payload":"report","done":False}
    assert resume(cp,s,True)=="crashed" and not cp["done"]
    assert resume(cp,s)=="done" and cp["done"]
    assert len(s.effects)==1
def test_same_id_conflict():
    s=Service(); s.save("a","old")
    cp={"op":"a","payload":"new","done":False}
    assert resume(cp,s)=="conflict"
    assert s.effects=={"a":"old"}
def test_completed_skips():
    s=Service(); cp={"op":"a","payload":"old","done":False}
    resume(cp,s)
    assert resume(cp,s)=="done" and len(s.effects)==1

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
