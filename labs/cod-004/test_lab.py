from lab import trim_history


def _history():
    msgs = [{"role": "system", "content": "SYS"}]
    for n in range(4):
        msgs.append({"role": "user", "content": f"U{n}"})
        msgs.append({"role": "assistant", "content": f"A{n}"})
    return msgs


def test_keeps_system_and_recent():
    kept = trim_history(_history(), max_tokens=8)
    roles = [m["content"] for m in kept]
    assert roles[0] == "SYS"
    assert "U3" in roles and "A3" in roles
    assert "U0" not in roles


def test_does_not_split_pair():
    kept = trim_history(_history(), max_tokens=8)
    chat = [m for m in kept if m["role"] != "system"]
    assert chat[0]["role"] == "user"


def test_impossible_budget_fails_instead_of_overflow():
    for budget in (2, 6):
        try:
            trim_history(_history(), budget)
        except ValueError:
            continue
        raise AssertionError("hard budget exceeded")


def test_pending_turn_is_atomic():
    msgs = _history() + [{"role":"user","content":"new"}]
    assert trim_history(msgs, 6)[-1]["content"] == "new"
    assert sum(len(m["content"]) for m in trim_history(msgs, 6)) <= 6


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
