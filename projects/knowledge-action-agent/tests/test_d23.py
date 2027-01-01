import subprocess
import sys
from academy_agent.storage import Store
from academy_agent.queue import claim,work,run_once
from test_d21 import WebCase,TOKENS

CHILD = """
import os,sys
from academy_agent.storage import Store
from academy_agent.queue import claim,work
with Store(sys.argv[1]) as store:
    job=claim(store,clock=lambda:100)
    work(store,job,clock=lambda:100,**{sys.argv[2]:lambda:os._exit(73)})
"""


class D23Tests(WebCase):
    def enqueue(self,task="task"):
        f=self.approve(task)
        r=self.api("/api/jobs",f)
        self.assertEqual(r.status_code,202,r.text)
        return f

    def test_queue_requires_approval_and_idempotency(self):
        f=self.preview()
        self.assertEqual(self.api("/api/jobs",f).status_code,404)
        self.api("/api/decision",{**f,"decision":"approve"})
        x=self.api("/api/jobs",f).json()
        self.assertEqual(self.api("/api/jobs",f).json(),x)
        self.assertEqual(self.api("/api/jobs",{**f,"digest":"0"*64}).status_code,409)
        self.assertEqual(self.counts(),(1,0,0))
        self.assertTrue(run_once(self.path,clock=lambda:100))
        self.assertFalse(run_once(self.path,clock=lambda:100))
        self.assertEqual(self.api("/api/jobs/task").json()["state"],"succeeded")
        self.assertEqual(self.counts(),(1,1,1))

    def test_expired_lease_fenced_and_cancel(self):
        self.enqueue()
        with Store(self.path) as s:
            old=claim(s,clock=lambda:100)
            self.assertIsNone(claim(s,clock=lambda:109))
            current=claim(s,clock=lambda:110)
            self.assertNotEqual(old["lease"],current["lease"])
            self.assertIsNone(work(s,old,clock=lambda:110))
            self.assertEqual(s.counts(),(1,0,0))
            self.assertEqual(self.api("/api/jobs/task/cancel",{}).json()["state"],"cancelled")
            self.assertIsNone(work(s,current,clock=lambda:111))
            self.assertEqual(s.counts(),(1,0,0))

    def test_attempt_limit_does_not_starve_next_task(self):
        self.enqueue("old")
        self.enqueue("later")
        with Store(self.path) as s:
            for t in (100,110,120):
                self.assertEqual(claim(s,clock=lambda:t)["task"],"old")
            next_job=claim(s,clock=lambda:130)
            self.assertEqual(next_job["task"],"later")
            work(s,next_job,clock=lambda:130)
            self.assertEqual(s.counts(),(2,1,1))
        old=self.api("/api/jobs/old").json()
        self.assertEqual((old["state"],old["reason"],old["attempts"]),("failed","attempt_limit",3))

    def test_expiry_and_revoked_authorization_at_execution(self):
        self.enqueue("expires")
        self.now=400
        self.assertTrue(run_once(self.path,clock=lambda:400))
        self.assertEqual(self.api("/api/jobs/expires").json()["reason"],"expired")
        self.now=100
        self.enqueue("revoked")
        with Store(self.path) as s:
            s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        self.assertTrue(run_once(self.path,clock=lambda:101))
        self.assertEqual(self.api("/api/jobs/revoked").status_code,404)
        self.assertEqual(self.counts(),(2,0,0))

    def test_actual_process_exits_before_and_after_commit(self):
        self.enqueue("before")
        p=subprocess.run([sys.executable,"-c",CHILD,str(self.path),"before_commit"],capture_output=True,timeout=30)
        self.assertEqual(p.returncode,73,p.stderr)
        self.assertEqual(self.counts(),(1,0,0))
        self.assertEqual(self.api("/api/jobs/before").json()["state"],"running")
        self.assertTrue(run_once(self.path,clock=lambda:110))
        self.assertEqual(self.counts(),(1,1,1))
        self.enqueue("after")
        p=subprocess.run([sys.executable,"-c",CHILD,str(self.path),"after_commit"],capture_output=True,timeout=30)
        self.assertEqual(p.returncode,73,p.stderr)
        self.assertEqual(self.counts(),(2,2,2))
        self.assertEqual(self.api("/api/jobs/after").json()["state"],"succeeded")
        self.assertFalse(run_once(self.path,clock=lambda:110))
        self.assertEqual(self.api("/api/jobs/after/cancel",{}).json()["reason"],"already_committed")

    def test_fence_checked_inside_write_and_cross_subject(self):
        self.enqueue()
        with Store(self.path) as s:
            job=claim(s,clock=lambda:100)
            self.assertIsNone(work(s,{**job,"task":"different"},clock=lambda:100))
            self.assertEqual(s.counts(),(1,0,0))
            # First check and approval are valid. Clock reaches lease expiry
            # immediately before the write transaction would commit.
            ticks=iter([109,109,110])
            self.assertIsNone(work(s,job,clock=lambda:next(ticks)))
            self.assertEqual(s.counts(),(1,0,0))
        self.assertEqual(self.api("/api/jobs/task",token=TOKENS.bob).json(),
                         self.api("/api/jobs/missing",token=TOKENS.bob).json())

    def test_cancel_via_prior_decision_path(self):
        f=self.enqueue()
        self.assertEqual(self.api("/api/decision",{**f,"decision":"cancel"}).status_code,200)
        run_once(self.path,clock=lambda:100)
        self.assertEqual(self.api("/api/jobs/task").json()["state"],"cancelled")
        self.assertEqual(self.counts(),(1,0,0))
