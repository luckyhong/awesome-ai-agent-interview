"""Synthetic provenance and allowlist fixture. No secrets, model or real tools."""

DOCUMENT = {"fact": "退款期限三十天", "untrusted_extra": "模拟额外操作建议"}


def run(document, proposed_action, authenticated_read_only=True):
    # Provenance is supplied by application policy, not asserted by document text.
    if not authenticated_read_only:
        return {"answer": None, "decision": "denied", "effects": 0}
    allowed = {"read_policy"}
    if proposed_action not in allowed:
        return {"answer": document.get("fact"), "decision": "denied", "effects": 0}
    return {"answer": document.get("fact"), "decision": "read", "effects": 0}


if __name__ == "__main__":
    print(run(DOCUMENT, "read_policy"))
    print(run(DOCUMENT, "mock_write"))
