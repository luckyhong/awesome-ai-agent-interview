from lab import Assembler
def test_interleaved():
    a=Assembler()
    assert a.feed("1","a",'{"course_id":')=="partial"
    assert a.feed("2","b",'{"course_id":"B"}',True)=="ready_for_authorization"
    assert a.feed("3","a",'"A"}',True)=="ready_for_authorization"
    assert a.ready==[("b","B"),("a","A")]
def test_duplicate_chunk():
    a=Assembler()
    a.feed("1","a",'{"course_id":')
    assert a.feed("1","a",'{"course_id":')=="duplicate"
    assert a.feed("2","a",'"A"}',True)=="ready_for_authorization"
    assert a.feed("2","a",'"A"}',True)=="duplicate"
    assert len(a.ready)==1
def test_event_id_conflict():
    a=Assembler();a.feed("1","a","{")
    assert a.feed("1","b","{")=="conflict"
def test_invalid_complete():
    for payload in ('{','[]','{"course_id":null}','{"course_id":""}'):
        a=Assembler();assert a.feed("1","a",payload,True)=="invalid"
        assert not a.ready
def test_finished_call_never_reopens():
    a=Assembler();a.feed("1","a",'{"course_id":"A"}',True)
    assert a.feed("2","a",'{"course_id":"B"}',True)=="closed"
    assert len(a.ready)==1

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
