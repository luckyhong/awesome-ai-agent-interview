from lab import release_units


def test_normal_unit_released():
    assert release_units([["Normal", " text"]]) == ("Normal text", "ok")


def test_split_marker_withheld():
    assert release_units([["Safe. "], ["BLOCK_", "FIXTURE"]]) == ("Safe. ", "blocked")


def test_blocked_first_unit_never_released():
    assert release_units([["BLOCK_", "FIXTURE"], ["other"]]) == ("", "blocked")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
