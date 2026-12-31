"""Lab: 工具接一次，多个应用都能用。玩具，不是 MCP 协议实现。

没有共同约定时，每个应用都要为每个工具写一遍，次数是应用数乘工具数。
有共同约定时，每个工具写一次、每个应用接一次，次数是两者相加。
模型仍然只提出调用，真正执行的是工具那边。
python3 lab.py
"""

APPS = ["聊天窗口", "编辑器", "客服台"]
TOOLS = ["查天气", "查订单"]


def custom_integrations(apps, tools):
    return len(apps) * len(tools)


def shared_integrations(apps, tools):
    return len(apps) + len(tools)


def call_tool(request, tools):
    # 模型只给出名字和参数。执行发生在这里。
    name = request["tool"]
    if name not in tools:
        return "没有这个工具"
    return tools[name](request["args"])


if __name__ == "__main__":
    print("各写各的", custom_integrations(APPS, TOOLS))
    print("按共同约定", shared_integrations(APPS, TOOLS))
    tools = {"查天气": lambda args: "晴 " + args["city"]}
    print("执行结果", call_tool({"tool": "查天气", "args": {"city": "上海"}}, tools))
