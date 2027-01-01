import tempfile
import unittest
from pathlib import Path
from academy_agent.authorization import Actor
from academy_agent.interop import ReadBoundary, SCHEMA
from academy_agent.storage import Store


class D26Tests(unittest.TestCase):
    def test_read_only_contract_and_revocation(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "test.sqlite3"
            with Store(db) as store:
                store.initialize()
                boundary = ReadBoundary(db, Actor("bob"))
                self.assertEqual(boundary.call("get_progress", {"course":"A"})["data"]["completed"], 6)
                self.assertEqual(boundary.call("get_rule", {"course":"A"})["data"]["citation"]["version"], 2)
                for name,args,error in (
                    ("get_progress", {"course":"B"}, "denied"),
                    ("get_progress", {"course":"A","identity":"alice"}, "invalid_arguments"),
                    ("save_report", {"course":"A"}, "unknown_tool"),
                    ("get_rule", {"course":True}, "invalid_arguments"),
                ):
                    self.assertEqual(boundary.call(name,args)["error_code"], error)
                self.assertEqual(boundary.session.calls, 2)
                store.db.execute("DELETE FROM grants WHERE owner='bob' AND course='A'")
                self.assertEqual(boundary.call("get_progress", {"course":"A"})["error_code"], "denied")
                self.assertEqual(boundary.session.calls, 2)
                self.assertEqual(store.counts(), (0,0,0))
                self.assertIs(SCHEMA["additionalProperties"], False)
