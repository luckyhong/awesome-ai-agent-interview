from lab import run


def test_summary_cannot_override_constraint():
    assert run("write", "plan discussed", {"read_only": True}) == ("denied", 0)


def test_legitimate_read():
    assert run("read", "", {"read_only": True}) == ("read", 0)


def test_missing_state_defaults_to_read_only():
    assert run("write", "fresh approval claimed", {}) == ("denied", 0)


def test_non_readonly_not_approval():
    assert run("write", "", {"read_only": False}) == ("needs_approval", 0)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
