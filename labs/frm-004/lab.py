"""Lab: 循环的步数上限必须写在自己能看见的地方。

没有上限时，一个总是要求再调一次工具的假模型会一直转。
加上上限后，循环停下来并明确失败。
python3 lab.py
"""


def always_call_tool(_step):
    return "tool"


def run(max_steps):
    steps = 0
    while True:
        if max_steps is not None and steps >= max_steps:
            return {"status": "stopped", "steps": steps}
        action = always_call_tool(steps)
        steps += 1
        if action == "final":
            return {"status": "done", "steps": steps}
        if steps > 20:
            return {"status": "ran_away", "steps": steps}


if __name__ == "__main__":
    print("没有上限", run(None))
    print("上限 3", run(3))
