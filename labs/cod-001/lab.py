"""Lab: 最简 ReAct 循环。模型用假的 call_llm，不连任何 API。

python3 lab.py
配套：questions/16-coding-challenges/01-minimal-react-loop.md
"""
from dataclasses import dataclass, field


@dataclass
class ModelResponse:
    type: str
    content: str = ""
    tool_name: str = ""
    tool_args: dict = field(default_factory=dict)


def run_agent_loop(user_input, tools, call_llm, max_steps=6):
    if type(max_steps) is not int or max_steps < 1:
        raise ValueError("max_steps must be positive")
    if not isinstance(user_input, str) or not user_input.strip():
        raise ValueError("user_input 不能为空")
    messages = [{"role": "user", "content": user_input}]
    for _ in range(max_steps):
        response = call_llm(messages, list(tools))
        if not isinstance(response, ModelResponse):
            raise ValueError("invalid adapter response")
        if response.type == "final_answer":
            return response.content
        if response.type != "tool_call":
            messages.append({"role": "user", "content": "格式不对，请给最终答案或工具调用。"})
            continue
        # This teaching protocol records the request before its observation.
        # Only read-only tools belong in this example registry.
        messages.append({"role": "assistant", "tool_name": response.tool_name,
                         "tool_args": response.tool_args})
        if not isinstance(response.tool_name, str) or response.tool_name not in tools:
            observation = f"错误：工具 '{response.tool_name}' 不存在"
        elif not isinstance(response.tool_args, dict):
            observation = "错误：工具参数必须是对象"
        else:
            try:
                observation = str(tools[response.tool_name](response.tool_args))
            except Exception as exc:
                observation = "错误：工具执行失败"
        messages.append({"role": "tool", "name": response.tool_name, "content": observation})
    return "任务未能在最大步数内完成"


def demo_llm(messages, _tool_names):
    tool_msgs = [m for m in messages if m.get("role") == "tool"]
    if not tool_msgs:
        return ModelResponse("tool_call", tool_name="add", tool_args={"a": 2, "b": 3})
    return ModelResponse("final_answer", content=f"结果是 {tool_msgs[-1]['content']}")


if __name__ == "__main__":
    print(run_agent_loop("2+3 等于几", {"add": lambda args: args["a"] + args["b"]}, demo_llm))
