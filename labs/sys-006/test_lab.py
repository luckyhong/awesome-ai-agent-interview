import lab


def reset():
    lab.SCREEN.update({"page": "login", "user": "", "paid": False})


def test_pay_stops_without_confirm():
    reset()
    result, trace = lab.run(False)
    assert result == "需要人工确认"
    assert trace[-1]["paid"] is False


def test_pay_after_confirm():
    reset()
    result, trace = lab.run(True)
    assert result == "ok"
    assert trace[-1]["page"] == "done"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
