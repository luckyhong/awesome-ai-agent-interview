"""Lab 自检。python3 test_lab.py"""
from lab import build, scores_for


def test_middle_score_is_lower_than_edges():
    start = scores_for(build(0))[0]
    middle = scores_for(build(2))[2]
    end = scores_for(build(4))[4]
    assert start > middle
    assert end > middle


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
