from lab import vote,independent_three
def test_scattered_errors():
    assert vote(["42","41","42","7","42"])=="42"
def test_systematic_wrong():
    assert vote(["41","41","42","41","41"])=="41"
def test_tie_and_plurality():
    assert vote(["42","41"]) is None
    assert vote(["42","42","41","7","8"]) is None
def test_empty_and_refused():
    assert vote([]) is None and vote([None,None]) is None
    assert vote(["42",None,None]) is None
def test_independence_arithmetic():
    assert abs(independent_three(.7)-.784)<1e-12

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
