from lab import SPAN_FIXTURE, export, report


def test_concurrency():
    r = report(SPAN_FIXTURE)
    assert r["root_duration"] == 100 and r["child_duration_sum"] == 135
    assert r["outcome"] == "failed"


def test_payload_not_exported():
    assert "PRIVATE_FIXTURE" not in repr(export(SPAN_FIXTURE))


def test_orphan_span_rejected():
    try:
        export(SPAN_FIXTURE[1:])
    except ValueError:
        return
    raise AssertionError("missing root accepted")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
