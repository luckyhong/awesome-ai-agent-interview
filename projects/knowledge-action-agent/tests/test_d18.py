from dataclasses import replace
from academy_agent.authorization import Actor, Refused
from academy_agent.approval import preview, decide, digest_for
from academy_agent.tools import load_progress, ToolSession
from test_d17 import StoreCase

ALICE=Actor("alice")
BOB=Actor("bob")
CLOCK=lambda:100


class D18Tests(StoreCase):
    def test_preview_no_rows_and_report_from_evidence(self):
        s=self.opened()
        changes=s.db.total_changes
        p=preview(s,ALICE,"A","task")
        self.assertEqual(s.db.total_changes,changes)
        self.assertEqual(s.counts(),(0,0,0))
        self.assertEqual(p["digest"],digest_for(p["payload"]))
        self.assertIs(p["payload"]["eligible"],False)
        self.assertEqual(p["payload"]["facts"]["get_progress"]["completed"],4)
        self.assertEqual(p["payload"]["facts"]["get_rule"]["citation"]["version"],2)
        self.assertIs(preview(s,BOB,"A","task")["payload"]["eligible"],True)

    def test_digest_binds_subject_task_scope_and_body(self):
        s=self.opened()
        p=preview(s,ALICE,"A","task")
        for actor,course,task in ((BOB,"A","task"),(ALICE,"B","task"),(ALICE,"A","other")):
            with self.assertRaisesRegex(Refused,"preview_changed"):
                decide(s,actor,course,task,p["digest"],"approve",clock=CLOCK)
        p["payload"]["eligible"]=True
        with self.assertRaisesRegex(Refused,"preview_changed"):
            decide(s,ALICE,"A","task",digest_for(p["payload"]),"approve",clock=CLOCK)
        self.assertEqual(s.counts(),(0,0,0))

    def test_approval_only_metadata_and_no_refresh(self):
        s=self.opened()
        d=preview(s,ALICE,"A","task")["digest"]
        self.assertEqual(decide(s,ALICE,"A","task",d,"approve",clock=CLOCK),{"status":"approved","expires":400})
        with self.assertRaisesRegex(Refused,"already_decided"):
            decide(s,ALICE,"A","task",d,"approve",clock=lambda:399)
        self.assertEqual(s.counts(),(1,0,0))
        self.assertEqual(s.db.execute("SELECT expires FROM intents").fetchone()[0],400)
        decide(s,ALICE,"A","task",d,"cancel",clock=CLOCK)
        with self.assertRaisesRegex(Refused,"already_decided"):
            decide(s,ALICE,"A","task",d,"approve",clock=CLOCK)

    def test_changed_fixture_and_revoked_permission(self):
        s=self.opened()
        d=preview(s,ALICE,"A","task")["digest"]
        records=[replace(p,completed=6) if p.identity=="alice" and p.course=="A" else p for p in load_progress()]
        with self.assertRaisesRegex(Refused,"preview_changed"):
            decide(s,ALICE,"A","task",d,"approve",clock=CLOCK,
                   session_factory=lambda identity:ToolSession(identity,records=records))
        s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        with self.assertRaisesRegex(Refused,"denied"):
            decide(s,ALICE,"A","task",d,"approve",clock=CLOCK)
