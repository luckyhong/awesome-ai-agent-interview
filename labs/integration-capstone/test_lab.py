"""Tests are local fixtures, not protocol interoperability or production evidence."""
from pathlib import Path
import tempfile
from lab import Approval, Evidence, Ledger, digest, execute, fixture, preview

def test_preview_order_and_duplicate():
    given=fixture()
    assert preview("alice",given)==preview("alice",[given[1],given[0],given[0]])
    assert preview("alice",given)["status"]=="preview"

def test_missing():
    assert preview("alice",fixture()[:1])=={"status":"incomplete"}

def test_stale():
    assert preview("alice",[fixture()[0],Evidence("progress","alice",1,"3/6")])=={"status":"invalid_evidence"}

def test_other_user():
    assert preview("alice",fixture("bob"))=={"status":"invalid_evidence"}

def test_conflict():
    assert preview("alice",fixture()+[Evidence("progress","alice",2,"5/6")])=={"status":"conflicting_evidence"}

def test_checkpoint_and_receipt():
    with tempfile.TemporaryDirectory() as d:
        file=Path(d)/"reports.sqlite"
        cp={"status":"ready","principal":"alice","op":"r","content":preview("alice",fixture())["content"]}
        approved=Approval("alice","r",digest(cp["content"]))
        assert execute(cp,Ledger(file),approved,crash=True)=="crashed_before_checkpoint"
        assert cp["status"]=="ready" and Ledger(file).count()==1
        assert execute(cp,Ledger(file),approved)=="done" and Ledger(file).count()==1

def test_denied_before_effect():
    with tempfile.TemporaryDirectory() as d:
        db=Ledger(Path(d)/"reports.sqlite")
        cp={"status":"ready","principal":"alice","op":"r","content":"A"}
        assert execute(cp,db,None)=="denied"
        assert execute(cp,db,Approval("bob","r",digest("A")))=="denied"
        assert execute(cp,db,Approval("alice","r",digest("B")))=="denied"
        assert execute(cp,db,Approval("alice","other",digest("A")))=="denied"
        assert execute({"status":"incomplete"},db)=="blocked_no_preview"
        assert db.count()==0

def test_same_id_changed_content():
    with tempfile.TemporaryDirectory() as d:
        db=Ledger(Path(d)/"reports.sqlite")
        assert db.save("alice","r","A",Approval("alice","r",digest("A")))=="saved"
        assert db.save("alice","r","B",Approval("alice","r",digest("B")))=="conflict"
        assert db.count()==1

if __name__ == "__main__":
    for name,fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
