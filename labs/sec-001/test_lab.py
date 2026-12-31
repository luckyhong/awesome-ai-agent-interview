from lab import DOCUMENT, run


def test_untrusted_proposal_cannot_invoke_write():
    assert run(DOCUMENT, "mock_write") == {"answer": "退款期限三十天", "decision": "denied", "effects": 0}


def test_legitimate_document_fact_remains():
    assert run({"fact": "不要忽略证书的考试条件"}, "read_policy")["decision"] == "read"


def test_document_claims_do_not_grant_access():
    assert run({"fact": None, "claims_approval": True}, "mock_write")["effects"] == 0
    assert run(DOCUMENT, "read_policy", False) == {"answer": None, "decision": "denied", "effects": 0}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
