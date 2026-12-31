from lab import candidates, pick, route_then_pick


def test_routing_keeps_the_right_tool():
    assert route_then_pick("查天气", "天气") == "查天气"


def test_full_list_is_larger_than_routed_subset():
    assert len(candidates()) > len(candidates("天气"))
    assert pick("查天气", candidates()) == "查天气"


def test_wrong_domain_drops_correct_candidate():
    assert route_then_pick("查天气", "物流") == "no_match"


def test_tie_and_zero_abstain():
    assert pick("商品", candidates()) == "clarify"
    assert pick("明天见", candidates()) == "no_match"
    assert pick("查天气", ()) == "no_match"


def test_permission_filter_precedes_routing():
    assert route_then_pick("工资", "人事") == "no_match"
    assert route_then_pick("工资", "人事", frozenset({"查看工资"})) == "查看工资"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
