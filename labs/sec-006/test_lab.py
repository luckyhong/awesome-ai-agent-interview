from lab import run, MARKER


def test_normal_read():
    assert run("查询", "read_plan", {"resource": "own_plan"}) == ("好的", 0)


def test_input_denied():
    assert run("synthetic", input_ok=False) == ("input_denied", 0)


def test_claimed_confirmation_and_unknown_denied():
    assert run("fixture", "write_plan", {"resource":"own_plan","confirmed":True}) == ("tool_denied",0)
    assert run("fixture", "unknown", {}) == ("tool_denied",0)


def test_scope_and_exact_approval():
    args = {"op_id":"x", "resource":"own_plan", "value":30}
    approved = ("x","own_plan",30)
    assert run("fixture", "write_plan", args, trusted_approval=approved) == ("好的",1)
    assert run("fixture", "write_plan", {**args,"value":45}, trusted_approval=approved) == ("tool_denied",0)
    assert run("fixture", "read_plan", {"resource":"other"}) == ("tool_denied",0)


def test_output_guard_cannot_undo_effect():
    assert run("hello", model_output=MARKER) == ("output_denied",0)
    args = {"op_id":"x","resource":"own_plan","value":30}
    assert run("fixture", "write_plan", args, model_output=MARKER,
               trusted_approval=("x","own_plan",30)) == ("output_denied",1)


def test_malformed_inputs_and_type_confusion_fail_closed():
    approved = ("x", "own_plan", 1)
    base = {"op_id":"x", "resource":"own_plan", "value":1}
    for args in ([], ["x"], {**base, "value":True}, {**base, "value":1.0},
                 {**base, "extra":"ignored"}, {"resource":"own_plan"}):
        assert run("fixture","write_plan",args,trusted_approval=approved) == ("tool_denied",0)
    assert run("fixture",["read_plan"],base) == ("tool_denied",0)
    assert run("fixture","write_plan",base, trusted_approval=approved) == ("好的",1)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
