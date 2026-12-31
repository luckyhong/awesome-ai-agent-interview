from lab import MockService, Request, Approval


def test_read_scope():
    service = MockService("u1", "plan1")
    assert service.read("plan1") == "ok" and service.read("plan2") == "denied"


def test_claimed_approval_denied():
    s = MockService("u1", "plan1")
    assert s.run(Request("x", "u1", "plan1", 30), None, 1, claimed=True) == "denied"
    assert s.effects == 0


def test_binding_expiry_and_ownership():
    s = MockService("u1", "plan1")
    r = Request("x", "u1", "plan1", 30)
    a = Approval(r, 10)
    assert s.run(Request("x","u1","plan1",45), a, 1) == "denied"
    assert s.run(r, a, 10) == "denied"
    other = Request("x", "u1", "plan2", 30)
    assert s.run(other, Approval(other, 10), 1) == "denied"
    assert s.effects == 0


def test_actual_write_and_replay():
    s = MockService("u1", "plan1")
    r = Request("x","u1","plan1",30); a = Approval(r,10)
    assert s.run(r,a,1) == "applied"
    assert s.run(r,a,2) == "replay"
    changed = Request("x","u1","plan1",45)
    assert s.run(changed,Approval(changed,10),2) == "denied"
    assert s.effects == 1


def test_bool_and_float_cannot_reuse_integer_approval():
    s = MockService("u1", "plan1")
    approved = Approval(Request("x", "u1", "plan1", 1), 10)
    for value in (True, 1.0, "1"):
        assert s.run(Request("x", "u1", "plan1", value), approved, 1) == "denied"
    assert s.effects == 0
    assert s.run(approved.request, approved, 1) == "applied"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
