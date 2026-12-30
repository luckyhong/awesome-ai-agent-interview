"""Lab 自检。python3 test_lab.py"""
from lab import run


def test_missing_limit_runs_away():
    result = run(None)
    assert result["status"] == "ran_away"
    assert result["steps"] == 21


def test_limit_stops_the_loop():
    result = run(3)
    assert result == {"status": "stopped", "steps": 3}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
