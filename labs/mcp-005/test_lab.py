from lab import get_course, COURSES
def test_valid():
    assert get_course("reader","A") == {"course":{"id":"A","title":"Agent basics","version":1}}
def test_invalid():
    for x in ("", " ", 1, None, "x"*33):
        assert get_course("reader",x) == {"error":"invalid_id"}
def test_missing():
    assert get_course("reader","B") == {"error":"not_found"}
def test_denied():
    assert get_course("guest","A") == {"error":"denied"}
def test_return_is_copy():
    out = get_course("reader","A")
    out["course"]["title"] = "changed"
    assert COURSES["A"]["title"] == "Agent basics"

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
