"""Lab: 用节点、边和状态走一张小图。不是 LangGraph。

状态里记下走过的节点。条件边决定下一步去工具，还是结束。
python3 lab.py
"""


def run(need_tool):
    state = {"need_tool": need_tool, "visits": []}
    node = "decide"
    for _ in range(5):
        state["visits"].append(node)
        if node == "decide":
            node = "tool" if state["need_tool"] else "done"
        elif node == "tool":
            state["need_tool"] = False
            node = "decide"
        elif node == "done":
            return state
        else:
            raise RuntimeError(node)
    raise RuntimeError("没有在步数内结束")


if __name__ == "__main__":
    print("要工具", run(True)["visits"])
    print("不要工具", run(False)["visits"])
