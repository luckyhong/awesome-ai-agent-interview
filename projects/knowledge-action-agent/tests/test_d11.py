import json
import tempfile
from dataclasses import replace
from pathlib import Path
import unittest

from academy_agent.tools import ToolSession, load_progress, PROGRESS_PATH, parse_rule
from academy_agent.documents import load_documents


class D11Tests(unittest.TestCase):
    def test_schema_rejects_before_handler(self):
        session = ToolSession("alice")
        for tool, args, reason in (
            ("delete", {"course": "A"}, "unknown_tool"),
            ("get_rule", {"course": "Z"}, "invalid_arguments"),
            ("get_progress", {"course": True}, "invalid_arguments"),
            ("get_progress", {"course": "A", "identity": "bob"}, "invalid_arguments"),
            ("get_progress", [], "invalid_arguments"),
            ([], {"course": "A"}, "unknown_tool"),
        ):
            with self.subTest(tool=tool, args=args):
                self.assertEqual(session.execute(tool, args)["error_code"], reason)
        self.assertEqual(session.calls, 0)

    def test_current_rule_and_own_progress(self):
        alice, bob = ToolSession("alice"), ToolSession("bob")
        rule = alice.execute("get_rule", {"course": "A"})["data"]
        self.assertEqual((rule["required_lessons"],rule["required_score"],rule["citation"]["version"]),(6,80,2))
        self.assertEqual(alice.execute("get_progress", {"course": "A"})["data"]["completed"],4)
        self.assertEqual(bob.execute("get_progress", {"course": "A"})["data"]["completed"],6)
        self.assertEqual(bob.execute("get_progress", {"course": "B"})["error_code"],"evidence_missing")
        self.assertIsNone(alice.execute("get_rule", {"course": "B"})["data"]["required_score"])
        self.assertEqual((alice.calls,bob.calls),(3,2))
        with self.assertRaises(ValueError):
            ToolSession("mallory")

    def test_bad_or_stale_policy_does_not_fall_back(self):
        docs = load_documents()
        missing = [d for d in docs if not (d.doc_id == "course-a-policy" and d.active)]
        self.assertEqual(ToolSession("alice",documents=missing).execute("get_rule",{"course":"A"})["error_code"],"evidence_missing")
        changed = [replace(d,paragraphs=(d.paragraphs[0].replace("80 分","81 分"),))
                   if d.doc_id=="course-a-policy" and d.active else d for d in docs]
        self.assertEqual(ToolSession("alice",documents=changed).execute("get_rule",{"course":"A"})["error_code"],"evidence_missing")
        self.assertIsNone(parse_rule("not a current policy","A"))

    def test_invalid_progress_and_bad_observation(self):
        original = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"records.json"
            for field, value in (("completed",7),("score",True),("identity","mallory"),("total",0)):
                data = json.loads(json.dumps(original))
                data["records"][0][field] = value
                path.write_text(json.dumps(data),encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_progress(path)
        class Bad(ToolSession):
            def _progress(self, course):
                return {"status":"ok","error_code":None,"data":{"course":course,"completed":"six"}}
        session = Bad("alice")
        self.assertEqual(session.execute("get_progress",{"course":"A"})["error_code"],"invalid_observation")
        self.assertEqual(session.calls,1)
