"""Lab 自检。python3 test_lab.py"""
from lab import run


def test_tool_path_loops_back_to_decide():
    assert run(True)["visits"] == ["decide", "tool", "decide", "done"]


def test_direct_path_skips_tool():
    assert run(False)["visits"] == ["decide", "done"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
