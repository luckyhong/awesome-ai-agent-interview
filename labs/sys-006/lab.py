"""Lab: Computer Use 的看-做循环。屏幕是内存里的格子，不碰真桌面。

python3 lab.py
"""

SCREEN = {"page": "login", "user": "", "paid": False}


def observe():
    return dict(SCREEN)


def act(action, value=None):
    if action == "type_user":
        SCREEN["user"] = value
        SCREEN["page"] = "checkout"
        return "ok"
    if action == "pay":
        if not value:
            return "需要人工确认"
        SCREEN["paid"] = True
        SCREEN["page"] = "done"
        return "ok"
    return "未知动作"


def run(confirm_pay=False):
    trace = [observe()]
    act("type_user", "lin")
    trace.append(observe())
    result = act("pay", confirm_pay)
    trace.append(observe())
    return result, trace


if __name__ == "__main__":
    print(run(False))
    SCREEN.update({"page": "login", "user": "", "paid": False})
    print(run(True))
