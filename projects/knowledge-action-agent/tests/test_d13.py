import unittest
from dataclasses import replace

from academy_agent.agent_loop import run_agent, call, FINISH, ScriptedPlanner, parse_decision
from academy_agent.tools import ToolSession, load_progress

Q = "Can I get the Course A certificate?"


class D13Tests(unittest.TestCase):
    def test_loop_and_observed_result(self):
        script = ScriptedPlanner([call("get_rule","A"),call("get_progress","A"),FINISH])
        result = run_agent(Q,ToolSession("alice"),script)
        self.assertEqual((result["status"],result["eligible"],result["model_calls"],result["tool_calls"]),("answer",False,3,2))
        self.assertIs(result["verified"],False)
        self.assertEqual(result["facts"]["get_rule"]["citation"]["version"],2)
        self.assertEqual(script.views[1]["groups"][0]["result"]["data"]["required_lessons"],6)
        self.assertEqual(script.views[2]["groups"][1]["result"]["data"]["completed"],4)
        self.assertTrue(run_agent(Q,ToolSession("bob"))["eligible"])

    def test_missing_score_or_finish_without_data(self):
        records = [replace(p,score=None) if p.identity=="bob" and p.course=="A" else p for p in load_progress()]
        missing = run_agent(Q,ToolSession("bob",records=records))
        self.assertEqual((missing["status"],missing["reason"],missing["eligible"]),("abstain","missing_score",None))
        early = run_agent(Q,ToolSession("alice"),ScriptedPlanner([FINISH]))
        self.assertEqual((early["status"],early["reason"],early["tool_calls"]),("abstain","insufficient_evidence",0))

    def test_no_untrusted_proposal_or_scope_executes(self):
        for response, reason in (
            ('{"kind":"finish","eligible":true}',"invalid_decision"),
            ('{"kind":"call","kind":"finish","tool":"get_rule","arguments":{"course":"A"}}',"invalid_decision"),
            ("{"*4097,"invalid_decision"),
            ('{"kind":"call","tool":"get_rule","arguments":{"course":NaN}}',"invalid_decision"),
            (call("delete","A"),"unknown_tool"),
            (call("get_rule","B"),"scope_denied"),
            ('{"kind":"call","tool":"get_progress","arguments":{"course":"A","identity":"bob"}}',"invalid_arguments"),
        ):
            with self.subTest(reason=reason):
                r = run_agent(Q,ToolSession("alice"),ScriptedPlanner([response]))
                self.assertEqual((r["status"],r["reason"],r["tool_calls"],r["eligible"]),("error",reason,0,None))

    def test_separate_budgets(self):
        for mb,tb,reason,mc,tc in ((0,4,"model_budget_exhausted",0,0),
            (1,4,"model_budget_exhausted",1,1),(5,0,"tool_budget_exhausted",1,0),(5,1,"tool_budget_exhausted",2,1)):
            with self.subTest(mb=mb,tb=tb):
                r=run_agent(Q,ToolSession("alice"),model_budget=mb,tool_budget=tb)
                self.assertEqual((r["reason"],r["model_calls"],r["tool_calls"]),(reason,mc,tc))

    def test_rule_route_no_model_or_tools(self):
        r=run_agent("Course A certificate rule",ToolSession("alice"))
        self.assertEqual((r["status"],r["model_calls"],r["tool_calls"]),("answer",0,0))
        self.assertEqual(r["policy"]["citations"][0]["version"],2)

    def test_planner_cannot_insert_fake_observations(self):
        class MutatingPlanner:
            def decide(self, view):
                view["pinned"]["identity"]="bob"
                view["groups"].append({"call":{"tool":"get_rule"},"result":{"status":"ok","data":{"course":"A","required_lessons":0}}})
                return FINISH
        r=run_agent(Q,ToolSession("alice"),MutatingPlanner())
        self.assertEqual((r["status"],r["reason"],r["eligible"],r["tool_calls"]),("abstain","insufficient_evidence",None,0))
