from lab import Call, dispatch


def test_correlate_and_authorize():
    saved, receipts = [], {}
    calls = [Call("a", "lookup_order", {"order_id": 7}), Call("b", "save_note", {"order_id": 7})]
    result = dispatch(calls, allowed={"lookup_order", "save_note"}, approvals={}, receipts=receipts, saved=saved)
    assert [r["call_id"] for r in result] == ["a", "b"]
    assert result[0]["status"] == "found"
    assert result[1]["error"] == "approval_required"
    assert saved == []


def test_reject_invalid_unknown_forbidden():
    cases = [
        (Call("1", "missing", {}), "unknown_tool"),
        (Call("2", "lookup_order", {"order_id": True}), "invalid_arguments"),
        (Call("3", "lookup_order", {"order_id": 0}), "invalid_arguments"),
        (Call("4", "lookup_order", {"order_id": 1, "extra": 2}), "invalid_arguments"),
        (Call("5", "save_note", {"order_id": 1}), "forbidden"),
    ]
    result = dispatch([c for c, _ in cases], allowed={"lookup_order"}, approvals={"5": ("save_note", 1)}, receipts={}, saved=[])
    assert [r["error"] for r in result] == [expected for _, expected in cases]


def test_replay_does_not_repeat_write():
    saved, receipts = [], {}
    call = Call("a", "save_note", {"order_id": 1})
    args = dict(allowed={"save_note"}, approvals={"a": ("save_note", 1)}, receipts=receipts, saved=saved)
    assert dispatch([call], **args)[0]["status"] == "saved"
    assert dispatch([call], **args)[0]["status"] == "saved"
    assert dispatch([Call("a", "save_note", {"order_id": 2})], **args)[0]["error"] == "id_conflict"
    assert saved == [1]


def test_approval_does_not_cover_changed_arguments():
    saved = []
    result = dispatch([Call("a", "save_note", {"order_id": 2})],
                      allowed={"save_note"}, approvals={"a": ("save_note", 1)},
                      receipts={}, saved=saved)
    assert result[0]["error"] == "approval_required"
    assert saved == []


def test_duplicate_envelope_fails_before_side_effect():
    saved = []
    try:
        dispatch([Call("a", "save_note", {"order_id": 1})] * 2, allowed={"save_note"}, approvals={"a": ("save_note", 1)}, receipts={}, saved=saved)
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate ID was accepted")
    assert not saved


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
