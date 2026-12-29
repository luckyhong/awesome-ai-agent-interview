from lab import just_in_time, stuff_all


def test_just_in_time_is_smaller():
    assert len(just_in_time("退款")) < len(stuff_all())


def test_just_in_time_keeps_needed_fact():
    assert "三十天" in just_in_time("退款")
    assert "杭州" not in just_in_time("退款")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
