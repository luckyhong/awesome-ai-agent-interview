from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from academy_agent.storage import Store
from academy_agent.authorization import Refused
from academy_agent.approval import preview, decide
from academy_agent.commit_report import execute, receipt
from academy_agent.crash_probe import crash
from test_d17 import StoreCase
from test_d18 import ALICE, BOB, CLOCK


class D19Tests(StoreCase):
    def approved(self,s):
        d=preview(s,ALICE,"A","probe")["digest"]
        decide(s,ALICE,"A","probe",d,"approve",clock=CLOCK)
        return d

    def test_expiry_boundary_and_current_access(self):
        s=self.opened()
        d=self.approved(s)
        with self.assertRaisesRegex(Refused,"expired"):
            execute(s,ALICE,"A","probe",d,clock=lambda:400)
        r=execute(s,ALICE,"A","probe",d,clock=lambda:399)
        self.assertEqual(r,execute(s,ALICE,"A","probe",d,clock=lambda:401))
        s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        with self.assertRaisesRegex(Refused,"denied"):
            execute(s,ALICE,"A","probe",d,clock=CLOCK)
        with self.assertRaisesRegex(Refused,"denied"):
            receipt(s,ALICE,"A","probe",d)
        self.assertEqual(s.counts(),(1,1,1))

    def test_cross_subject_and_conflict(self):
        s=self.opened()
        d=self.approved(s)
        execute(s,ALICE,"A","probe",d,clock=CLOCK)
        for task in ("probe","missing"):
            with self.assertRaisesRegex(Refused,"^denied$"):
                receipt(s,BOB,"A",task,d)
        with self.assertRaisesRegex(Refused,"conflict"):
            execute(s,ALICE,"A","probe","0"*64,clock=CLOCK)
        self.assertEqual(s.counts(),(1,1,1))

    def test_real_process_exit_before_commit(self):
        s=self.opened()
        d=self.approved(s)
        crash(self.path,d,"before_commit")
        with Store(self.path) as r:
            self.assertEqual(r.counts(),(1,0,0))
            self.assertEqual(r.db.execute("SELECT state FROM intents").fetchone()[0],"approved")
            execute(r,ALICE,"A","probe",d,clock=CLOCK)
            self.assertEqual(r.counts(),(1,1,1))

    def test_real_process_exit_after_commit(self):
        s=self.opened()
        d=self.approved(s)
        crash(self.path,d,"after_commit")
        with Store(self.path) as r:
            self.assertEqual(r.counts(),(1,1,1))
            self.assertEqual(r.db.execute("SELECT state FROM intents").fetchone()[0],"committed")
            self.assertEqual(receipt(r,ALICE,"A","probe",d),execute(r,ALICE,"A","probe",d,clock=CLOCK))
            self.assertEqual(r.counts(),(1,1,1))

    def test_concurrent_replay_two_connections(self):
        s=self.opened()
        d=self.approved(s)
        barrier=Barrier(2,timeout=10)
        def worker():
            with Store(self.path) as r:
                barrier.wait()
                return execute(r,ALICE,"A","probe",d,clock=CLOCK)
        with ThreadPoolExecutor(max_workers=2) as pool:
            first,second=pool.submit(worker),pool.submit(worker)
            self.assertEqual(first.result(20),second.result(20))
        self.assertEqual(s.counts(),(1,1,1))
