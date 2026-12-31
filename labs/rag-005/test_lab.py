from lab import run


def test_complete_evidence():
    assert run(["progress", "exam"]) == ("supported", {"progress", "exam"}, 2)


def test_budget_without_all_evidence():
    assert run(["progress", "exam"], budget=1) == ("budget", {"progress"}, 1)


def test_duplicates_do_not_count():
    assert run(["progress", "progress"]) == ("no_progress", {"progress"}, 2)


def test_unknown_query_abstains():
    assert run(["unknown"])[0] == "no_progress"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
