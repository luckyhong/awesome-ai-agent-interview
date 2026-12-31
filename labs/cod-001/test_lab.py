from lab import ModelResponse, run_agent_loop


def test_direct_answer():
    def llm(messages, tools):
        return ModelResponse("final_answer", content="好")
    assert run_agent_loop("你好", {}, llm) == "好"


def test_tool_then_answer():
    def llm(messages, tools):
        if not any(m.get("role") == "tool" for m in messages):
            return ModelResponse("tool_call", tool_name="add", tool_args={"a": 2, "b": 3})
        return ModelResponse("final_answer", content=messages[-1]["content"])
    assert run_agent_loop("算一下", {"add": lambda a: a["a"] + a["b"]}, llm) == "5"


def test_unknown_tool_becomes_observation():
    seen = []
    def llm(messages, tools):
        if not seen:
            seen.append(1)
            return ModelResponse("tool_call", tool_name="nope", tool_args={})
        return ModelResponse("final_answer", content=messages[-1]["content"])
    assert "不存在" in run_agent_loop("x", {}, llm)


def test_step_limit():
    def llm(messages, tools):
        return ModelResponse("tool_call", tool_name="add", tool_args={"a": 1, "b": 1})
    assert "最大步数" in run_agent_loop("x", {"add": lambda a: 2}, llm, max_steps=2)


def test_empty_input():
    try:
        run_agent_loop("  ", {}, lambda m, t: None)
    except ValueError:
        return
    raise AssertionError("空输入应该被拦住")


def test_request_precedes_observation_and_exception_is_redacted():
    def llm(messages, tools):
        if len(messages) == 1:
            return ModelResponse("tool_call", tool_name="read")
        assert messages[-2]["role"] == "assistant"
        assert messages[-1]["role"] == "tool"
        return ModelResponse("final_answer", content=messages[-1]["content"])
    def broken(_):
        raise RuntimeError("private value")
    assert "private value" not in run_agent_loop("x", {"read": broken}, llm)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
