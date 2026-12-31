import unittest
from academy_agent.history import build_context, encoded_length, ContextBudgetError
from academy_agent.agent_loop import run_agent, call, FINISH, ScriptedPlanner
from academy_agent.tools import ToolSession
from test_d13 import Q


class D14Tests(unittest.TestCase):
    def test_atomic_suffix_and_pinned_context(self):
        pinned={"identity":"alice","course":"A","constraints":"read-only"}
        groups=[{"call":{"tool":"get_rule"},"result":{"text":"甲"*50}},
                {"call":{"tool":"get_progress"},"result":{"text":"乙"*10}}]
        limit=encoded_length(pinned,groups[1:])
        view=build_context(pinned,groups,limit)
        self.assertEqual(view,{"pinned":pinned,"groups":groups[1:]})
        view["pinned"]["identity"]="bob"
        view["groups"][0]["result"]["text"]="changed"
        self.assertEqual(pinned["identity"],"alice")
        self.assertEqual(groups[1]["result"]["text"],"乙"*10)
        with self.assertRaises(ContextBudgetError):
            build_context(pinned,groups,limit-1)
        with self.assertRaises(ContextBudgetError):
            build_context(pinned,[],1)

    def test_budget_before_model_call(self):
        r=run_agent(Q,ToolSession("alice"),context_limit=1)
        self.assertEqual((r["status"],r["reason"],r["model_calls"],r["tool_calls"]),("error","context_budget",0,0))
        script=ScriptedPlanner([call("get_rule","A"),FINISH])
        probe=run_agent(Q,ToolSession("alice"),script)
        pinned=script.views[0]["pinned"]
        limit=encoded_length(pinned,[])
        limited=run_agent(Q,ToolSession("alice"),context_limit=limit)
        self.assertEqual((limited["reason"],limited["model_calls"],limited["tool_calls"]),("context_budget",1,1))

    def test_trimmed_model_view_does_not_erase_ledger(self):
        script=ScriptedPlanner([call("get_rule","A"),call("get_progress","A"),FINISH])
        run_agent(Q,ToolSession("alice"),script)
        pinned,groups=script.views[2]["pinned"],script.views[2]["groups"]
        limit=max(encoded_length(pinned,[g]) for g in groups)
        trimmed=ScriptedPlanner([call("get_rule","A"),call("get_progress","A"),FINISH])
        result=run_agent(Q,ToolSession("alice"),trimmed,context_limit=limit)
        self.assertEqual((result["status"],result["eligible"]),("answer",False))
        self.assertEqual(len(trimmed.views[2]["groups"]),1)
        self.assertEqual(set(result["facts"]),{"get_rule","get_progress"})
