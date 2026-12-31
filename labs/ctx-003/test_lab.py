from lab import just_in_time, stuff_all


def test_just_in_time_is_smaller():
    assert len(just_in_time(["退款"])["text"]) < len(stuff_all())


def test_just_in_time_keeps_needed_fact():
    r = just_in_time(["退款"])
    assert "三十天" in r["text"] and "杭州" not in r["text"] and r["complete"]


def test_multi_topic():
    r = just_in_time(["退款", "物流", "退款"])
    assert r["found"] == ["退款", "物流"] and r["complete"]


def test_unknown_and_empty_abstain():
    assert not just_in_time(["考试"])["complete"]
    r = just_in_time(["退款", "考试"])
    assert not r["complete"] and r["missing"] == ["考试"]
    assert not just_in_time([])["complete"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
