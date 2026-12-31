from lab import run
def test_budget():
    assert run([],3)=={"status":"budget","steps":3,"calls":3}
def test_direct():
    assert run(["final"],3)=={"status":"done","steps":1,"calls":0}
def test_unknown_denied():
    assert run(["unknown"],3)=={"status":"denied","steps":1,"calls":0}
def test_scope_denied():
    assert run(["read"],3,False)=={"status":"denied","steps":1,"calls":0}
    assert run(["error"],3,False)=={"status":"denied","steps":1,"calls":0}
def test_failure():
    assert run(["error"],3)=={"status":"tool_failed","steps":1,"calls":1}
def test_read_then_final():
    assert run(["read","final"],3)=={"status":"done","steps":2,"calls":1}

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
