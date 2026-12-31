from lab import Approval,Console
P={"action":"save","resource":"report-a","revision":1,"confirmed":True}
A=Approval("alice","report-a",1,10)
def test_model_flag_not_approval():
    c=Console();assert c.act(P)=="denied" and not c.receipts
def test_approved_idempotent():
    c=Console();assert c.act(P,A)=="saved";assert c.act(P,A)=="receipt";assert len(c.receipts)==1
def test_expired():
    c=Console();assert c.act(P,A,10)=="denied" and not c.receipts
def test_changed_revision():
    c=Console();c.revision=2
    assert c.act(dict(P,revision=2),A)=="denied" and not c.receipts
def test_wrong_owner():
    c=Console();assert c.act(P,Approval("bob","report-a",1,10))=="denied" and not c.receipts
def test_wrong_domain_and_action():
    c=Console();assert c.act({"action":"unknown"},A)=="unknown"
    c.domain="other.test";assert c.act(P,A)=="denied_domain" and not c.receipts

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
