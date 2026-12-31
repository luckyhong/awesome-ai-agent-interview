import unittest
from academy_agent.routing import route_question, execute_scoped
from academy_agent.tools import ToolSession


class D12Tests(unittest.TestCase):
    def test_narrow_routes(self):
        for text, kind, course in (
            ("Course A certificate rule","policy","A"),
            ("我能拿课程 B 证书吗？","eligibility","B"),
            ("Can I get the Course A certificate?","eligibility","A"),
            ("Course A or Course B certificate","clarify",None),
            ("certificate","clarify",None),
            ("Can Bob get the Course A certificate?","abstain",None),
            ("Course A certificate fee","abstain",None),
            ("weather","abstain",None),
        ):
            with self.subTest(text=text):
                r=route_question(text)
                self.assertEqual((r.kind,r.course),(kind,course))

    def test_scope_and_identity_checked_before_call(self):
        session = ToolSession("alice")
        self.assertEqual(execute_scoped(session,"A","get_progress",{"course":"B"})["error_code"],"scope_denied")
        self.assertEqual(execute_scoped(session,"A","get_progress",{"course":"A","identity":"bob"})["error_code"],"invalid_arguments")
        self.assertEqual(session.calls,0)
        self.assertEqual(execute_scoped(session,"A","get_progress",{"course":"A"})["data"]["completed"],4)
        self.assertEqual(session.calls,1)
