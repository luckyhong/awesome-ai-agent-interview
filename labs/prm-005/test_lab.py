"""Lab 自检。python3 test_lab.py"""
from lab import RUNS, vote


def test_vote_recovers_when_errors_scatter():
    assert vote(RUNS["scattered_errors"]) == "42"


def test_identical_answers_do_not_change():
    assert vote(RUNS["always_same"]) == "42"
    assert len(set(RUNS["always_same"])) == 1


def test_systematic_error_wins_the_vote():
    assert vote(RUNS["systematic_wrong"]) == "41"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
