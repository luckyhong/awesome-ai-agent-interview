from academy_agent.queue import run_once
from test_d21 import WebCase,TOKENS


class D24Tests(WebCase):
    def test_cursor_replay_and_dedup(self):
        f=self.approve()
        self.api("/api/jobs",f)
        first=self.api("/api/jobs/task/events?after=0&wait=0")
        self.assertEqual(first.status_code,200)
        self.assertIn("text/event-stream",first.headers["content-type"])
        self.assertIn("id: 1\n",first.text)
        self.assertNotIn("succeeded",first.text)
        run_once(self.path,clock=lambda:100)
        later=self.api("/api/jobs/task/events?after=1&wait=0").text
        self.assertNotIn("id: 1\n",later)
        self.assertIn("id: 2\n",later)
        self.assertIn("id: 3\n",later)
        self.assertEqual(self.api("/api/jobs/task/events?after=3&wait=0").text,"")
        self.assertEqual(self.api("/api/jobs/task/events?after=9&wait=0").status_code,422)
        self.assertEqual(self.counts(),(1,1,1))

    def test_foreign_and_revoked_stream(self):
        f=self.approve()
        self.api("/api/jobs",f)
        self.assertEqual(self.api("/api/jobs/task/events?after=0&wait=0",token=TOKENS.bob).status_code,404)
        from academy_agent.storage import Store
        with Store(self.path) as s:
            s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        self.assertEqual(self.api("/api/jobs/task/events?after=0&wait=0").status_code,404)

    def test_cancel_event_not_success(self):
        f=self.approve()
        self.api("/api/jobs",f)
        self.api("/api/jobs/task/cancel",{})
        result=self.api("/api/jobs/task/events?after=1&wait=0")
        self.assertIn("cancelled",result.text)
        self.assertNotIn("succeeded",result.text)
        self.assertEqual(self.counts(),(1,0,0))

    def test_same_task_name_different_subject_event_scope(self):
        a=self.approve("same")
        b=self.approve("same",token=TOKENS.bob)
        self.api("/api/jobs",a)
        self.api("/api/jobs",b,token=TOKENS.bob)
        run_once(self.path,clock=lambda:100)
        alice=self.api("/api/jobs/same/events?after=0&wait=0").text
        bob=self.api("/api/jobs/same/events?after=0&wait=0",token=TOKENS.bob).text
        self.assertIn("succeeded",alice)
        self.assertNotIn("succeeded",bob)
        self.assertEqual(self.counts(),(2,1,1))
