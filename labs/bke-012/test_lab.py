from pathlib import Path
import tempfile
from concurrent.futures import ThreadPoolExecutor
from lab import Platform, Lease, launch_crash

def test_real_subprocess_crash_recovery():
    with tempfile.TemporaryDirectory() as d:
        file=Path(d)/"tasks.sqlite"
        p=Platform(file);_,tid=p.submit("alice","k","A")
        assert launch_crash(file)==23
        p=Platform(file)
        assert p.status("alice",tid)=={"state":"running","version":1,"attempts":1}
        # Child exited before COMMIT: no partial local report.
        assert p.report_count()==0
        assert p.claim(9) is None
        lease=p.claim(10)
        assert lease.version==2
        assert p.complete(Lease(tid,1,10),11)=="stale"
        assert p.complete(lease,11)=="succeeded"
        assert p.complete(lease,12)=="receipt"
        assert p.report_count()==1
        events=p.events("alice",tid)
        assert [e["state"] for e in events]==["queued","running","running","succeeded"]
        assert p.events("alice",tid,events[1]["seq"])==events[2:]

def test_scope_idempotency_and_conflict():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        a=p.submit("alice","k","A")
        assert a==p.submit("alice","k","A")
        assert p.submit("alice","k","B")==("conflict",None)
        b=p.submit("bob","k","A")
        assert a!=b
        assert p.status("bob",a[1]) is None and p.events("bob",a[1]) is None
        assert p.cancel("bob",a[1])=="denied"

def test_actual_competing_connections():
    with tempfile.TemporaryDirectory() as d:
        file=Path(d)/"tasks.sqlite"
        p=Platform(file);p.submit("alice","k","A")
        with ThreadPoolExecutor(max_workers=2) as pool:
            leases=list(pool.map(lambda _: Platform(file).claim(0),range(2)))
        assert sum(lease is not None for lease in leases)==1

def test_cancel_fences_running_worker():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        _,tid=p.submit("alice","k","A");lease=p.claim(0)
        assert p.cancel("alice",tid)=="canceled"
        assert p.complete(lease,1)=="stale"
        assert p.report_count()==0 and p.claim(20) is None

def test_cannot_cancel_committed_report():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        _,tid=p.submit("alice","k","A");lease=p.claim(0)
        assert p.complete(lease,1)=="succeeded"
        assert p.cancel("alice",tid)=="succeeded"
        assert p.report_count()==1

def test_expired_lease_cannot_commit_before_reclaim():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        _,tid=p.submit("alice","k","A");lease=p.claim(0)
        assert p.complete(lease,10)=="stale"
        assert p.status("alice",tid)["state"]=="running"
        assert p.report_count()==0

def test_attempt_budget():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        _,tid=p.submit("alice","k","A")
        assert p.claim(0,ttl=1,max_attempts=2)
        assert p.claim(1,ttl=1,max_attempts=2)
        assert p.claim(2,ttl=1,max_attempts=2) is None
        assert p.status("alice",tid)["state"]=="failed" and p.report_count()==0

def test_exhausted_old_task_does_not_hide_queued_work():
    with tempfile.TemporaryDirectory() as d:
        p=Platform(Path(d)/"tasks.sqlite")
        _,first=p.submit("alice","a","A")
        p.claim(0,ttl=1,max_attempts=1)
        _,second=p.submit("bob","b","B")
        lease=p.claim(1,ttl=1,max_attempts=1)
        assert lease.task_id==second
        assert p.status("alice",first)["state"]=="failed"
        assert p.complete(lease,1)=="succeeded"

if __name__=="__main__":
    for name,fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
