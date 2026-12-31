from lab import evaluate,release,fixtures,check_groups
def test_gain_blocks_on_effect():
    g,b,c=fixtures()
    assert evaluate(g,b)=={"n":100,"correct":85,"critical":0}
    assert evaluate(g,c)=={"n":100,"correct":90,"critical":1}
    assert not release(evaluate(g,b),evaluate(g,c))
def test_gain_with_no_effect():
    g,b,c=fixtures();c["0"]["effect"]=False
    assert release(evaluate(g,b),evaluate(g,c))
def test_missing_predictions():
    g,b,_=fixtures();b.pop("0")
    try: evaluate(g,b)
    except ValueError: return
    raise AssertionError("coverage mismatch")
def test_empty_and_group_leakage():
    assert not release({"n":0,"correct":0,"critical":0},{"n":0,"correct":0,"critical":0})
    assert not check_groups(["source-A"],["source-A","source-B"])
    assert check_groups(["source-A"],["source-B"])

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
