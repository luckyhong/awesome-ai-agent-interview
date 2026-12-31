"""Lab 自检。python3 test_lab.py"""
from lab import APPS, TOOLS, call_tool, custom_integrations, shared_integrations


def test_shared_contract_costs_less_than_custom_pairs():
    assert custom_integrations(APPS, TOOLS) == 6
    assert shared_integrations(APPS, TOOLS) == 5
    assert shared_integrations(APPS, TOOLS) < custom_integrations(APPS, TOOLS)


def test_model_request_does_not_run_itself():
    tools = {"查天气": lambda args: "晴 " + args["city"]}
    request = {"tool": "查天气", "args": {"city": "上海"}}
    assert request["tool"] == "查天气"
    assert call_tool(request, tools) == "晴 上海"
    assert call_tool({"tool": "不存在", "args": {}}, tools) == "没有这个工具"


def test_single_pair_not_cheaper():
    assert custom_integrations(["app"], ["tool"]) == 1
    assert shared_integrations(["app"], ["tool"]) == 2


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
