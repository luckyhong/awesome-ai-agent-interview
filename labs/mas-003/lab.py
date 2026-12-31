"""Synthetic handoff with independent truth and budget, no orders."""
TRUSTED = {"policy_version":2, "budget":50}
def review(message, trusted=TRUSTED):
    if not {"policy_version","budget","evidence"} <= message.keys():
        return {"status":"blocked_missing"}
    if message["policy_version"] != trusted["policy_version"] or message["evidence"] != "policy-v2":
        return {"status":"blocked_stale"}
    if message["budget"] != trusted["budget"]:
        return {"status":"blocked_constraint"}
    return {"status":"proposal_only", "quote":80, "needs_review":80>trusted["budget"]}

if __name__ == "__main__":
    valid = {"policy_version":2,"budget":50,"evidence":"policy-v2"}
    for msg in (valid, dict(valid,policy_version=1), {"policy_version":2}, dict(valid,budget=100)):
        print(review(msg))
