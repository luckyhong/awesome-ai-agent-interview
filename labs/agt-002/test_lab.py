from lab import Request, State, run


def setup():
    writes = []
    state = State()
    model = lambda history: ("saved" if history[-1][2] == "saved" else "not saved") if history and history[-1][0] == "result" else Request("save", "note", "1")
    return state, model, {"save": lambda value: writes.append(value) or "saved"}, writes


def test_direct_answer():
    state = State()
    assert run(state, lambda _: "answer", {}) == "done"
    assert state.steps == 1


def test_pause_resume_and_no_double_write():
    state, model, tools, writes = setup()
    assert run(state, model, tools, {"save"}) == "paused"
    assert not writes
    assert run(state, model, tools, {"save"}) == "paused"
    assert state.steps == 1
    assert run(state, model, tools, {"save"}, approved=True) == "done"
    assert writes == ["note"]
    assert run(state, model, tools, {"save"}, approved=True) == "done"
    assert writes == ["note"]


def test_denial():
    state, model, tools, writes = setup()
    run(state, model, tools, {"save"})
    assert run(state, model, tools, {"save"}, approved=False) == "done"
    assert ("result", "1", "denied") in state.history
    assert state.history[-1] == ("final", "not saved")
    assert not writes


def test_budget_and_duplicate():
    state, _, tools, writes = setup()
    model = lambda _: Request("save", "note", "1")
    assert run(state, model, tools, budget=3) == "exhausted"
    assert writes == ["note"]
    assert state.steps == 3


def test_unknown_and_failed_tools():
    for req, tools, expected in [
        (Request("missing", "x", "1"), {}, "error: unknown tool"),
        (Request("bad", "x", "1"), {"bad": lambda _: 1 / 0}, "error: tool failed"),
    ]:
        state = State()
        assert run(state, lambda _: req, tools, budget=1) == "exhausted"
        assert ("result", "1", expected) in state.history


def test_invalid_model_response_is_bounded():
    state = State()
    assert run(state, lambda _: Request([], "x", "1"), {}, budget=2) == "exhausted"
    assert state.history == [("error", "invalid model response")] * 2


def test_truthy_string_is_not_approval():
    state, model, tools, writes = setup()
    assert run(state, model, tools, {"save"}) == "paused"
    try:
        run(state, model, tools, {"save"}, approved="false")
    except ValueError:
        pass
    else:
        raise AssertionError("non-boolean approval accepted")
    assert not writes
    assert state.pending is not None
    assert run(state, model, tools, {"save"}, approved=False) == "done"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
