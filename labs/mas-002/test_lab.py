"""Lab 自检。python3 test_lab.py"""
from lab import run_parallel_conflict, run_parallel_independent, run_serial


def test_independent_split_uses_fewer_steps():
    assert run_serial()["steps"] == 2
    assert run_parallel_independent()["steps"] == 1
    assert run_parallel_independent()["notes"] == run_serial()["notes"]


def test_shared_write_loses_the_first_update():
    assert run_parallel_conflict() == "上海"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
