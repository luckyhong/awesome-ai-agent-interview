from lab import Demo
def test_no_commit_no_message():
    d=Demo();assert not d.create("A",True) and not d.publish("A")
    assert not d.tasks and not d.messages
def test_send_marker_crash():
    d=Demo();d.create("A");d.publish("A",True);d.publish("A")
    assert d.messages==["A","A"]
    assert [d.consume(m) for m in d.messages]==["done","duplicate"]
    assert len(d.receipts)==1
def test_marker_prevents_extra_publish():
    d=Demo();d.create("A");assert d.publish("A")
    assert not d.publish("A")
def test_unknown_message():
    d=Demo();assert d.consume("unknown")=="unknown" and not d.receipts

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
