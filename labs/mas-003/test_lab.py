from lab import review
VALID = {"policy_version":2,"budget":50,"evidence":"policy-v2"}
def test_valid_proposal_only():
    assert review(VALID) == {"status":"proposal_only","quote":80,"needs_review":True}
def test_stale():
    assert review(dict(VALID,policy_version=1)) == {"status":"blocked_stale"}
def test_missing():
    assert review({"policy_version":2}) == {"status":"blocked_missing"}
def test_changed_budget():
    assert review(dict(VALID,budget=100)) == {"status":"blocked_constraint"}
def test_wrong_evidence():
    assert review(dict(VALID,evidence="policy-v1")) == {"status":"blocked_stale"}

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
