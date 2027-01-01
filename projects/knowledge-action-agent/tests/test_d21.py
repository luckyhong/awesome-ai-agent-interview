import tempfile
import unittest
from pathlib import Path
from academy_agent.web_api import create_app
from academy_agent.web_auth import Tokens
from academy_agent.web_client import request
from academy_agent.storage import Store
from academy_agent.stage import STAGE

TOKENS=Tokens("alice-"+("a"*32),"bob-"+("b"*32))


class WebCase(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix="academy web ")
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"web.sqlite3"
        self.now=100
        self.app=create_app(self.path,TOKENS,clock=lambda:self.now)
    def api(self,path,payload=None,*,token=TOKENS.alice,method=None,headers=None):
        return request(self.app,method or ("POST" if payload is not None else "GET"),path,
                       token=token,payload=payload,headers=headers)
    def preview(self,task="task",course="A",token=TOKENS.alice):
        r=self.api("/api/preview",{"course":course,"task":task},token=token)
        self.assertEqual(r.status_code,200,r.text)
        return {"course":course,"task":task,"digest":r.json()["digest"]}
    def approve(self,task="task",course="A",token=TOKENS.alice):
        f=self.preview(task,course,token)
        self.assertEqual(self.api("/api/decision",{**f,"decision":"approve"},token=token).status_code,200)
        return f
    def counts(self):
        with Store(self.path) as s:
            return s.counts()


class D21Tests(WebCase):
    def test_auth_and_origin(self):
        self.assertEqual(self.api("/api/session",token=None).status_code,401)
        self.assertEqual(self.api("/api/session",token="invalid").status_code,401)
        self.assertEqual(self.api("/api/session",token=TOKENS.bob).json()["identity"],"bob")
        self.assertEqual(self.api("/api/session",headers={"Origin":"http://evil.test"}).status_code,403)
        self.assertEqual(self.api("/api/session",headers={"Host":"evil.test"}).status_code,403)

    def test_identity_and_course_scope(self):
        a=self.api("/api/eligibility",{"course":"A"}).json()
        b=self.api("/api/eligibility",{"course":"A"},token=TOKENS.bob).json()
        self.assertIs(a["eligible"],False)
        self.assertIs(b["eligible"],True)
        self.assertEqual(a["facts"]["get_rule"]["citation"]["version"],2)
        self.assertEqual(self.api("/api/eligibility",{"course":"B"},token=TOKENS.bob).status_code,404)
        for body in ({"course":"A","owner":"bob"},{"course":True},{"course":"A","confirmed":True}):
            self.assertEqual(self.api("/api/eligibility",body).status_code,422)

    def test_preview_approval_and_no_implicit_write(self):
        f=self.preview()
        self.assertEqual(self.counts(),(0,0,0))
        self.assertEqual(self.api("/api/decision",{**f,"digest":"0"*64,"decision":"approve"}).status_code,409)
        self.assertEqual(self.api("/api/decision",{**f,"decision":"approve"}).status_code,200)
        self.assertEqual(self.counts(),(1,0,0))
        self.assertEqual(self.api("/api/decision",{**f,"decision":"approve"}).status_code,409)
        result=self.api("/api/execute",f)
        if STAGE<23:
            self.assertEqual(result.status_code,200)
            self.assertEqual(self.counts(),(1,1,1))
        else:
            self.assertEqual(result.json()["reason"],"use_queue")
            self.assertEqual(self.counts(),(1,0,0))

    def test_revocation_and_missing_receipt(self):
        f=self.approve()
        r=self.api("/api/receipt",f)
        self.assertEqual(r.status_code,404)
        with Store(self.path) as s:
            s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        self.assertEqual(self.api("/api/receipt",f).json(),r.json())
        self.assertEqual(self.api("/api/preview",{"course":"A","task":"other"}).status_code,404)
