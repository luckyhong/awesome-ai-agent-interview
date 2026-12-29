from lab import TOOLS, pick, route_then_pick


def test_routing_keeps_the_right_tool():
    assert route_then_pick("查天气", "天气") == "查天气"


def test_full_list_is_larger_than_routed_subset():
    assert len(TOOLS) > 3
    assert pick("查天气", TOOLS) in {name for name, _ in TOOLS}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
