import json
import os
import subprocess
import sys
import unittest
from dataclasses import replace

from academy_agent.agent_loop import run_agent, call, FINISH, ScriptedPlanner
from academy_agent.tools import ToolSession
from academy_agent.loop_eval import evaluate, EVAL_PATH
from test_d13 import Q


class D15Tests(unittest.TestCase):
    def test_identical_observations_vs_valid_reread(self):
        repeated=[call("get_rule","A")]*3+[FINISH]
        r=run_agent(Q,ToolSession("alice"),ScriptedPlanner(repeated))
        self.assertEqual((r["reason"],r["model_calls"],r["tool_calls"]),("no_progress",3,3))
        allowed=[call("get_rule","A")]*2+[call("get_progress","A"),FINISH]
        r=run_agent(Q,ToolSession("alice"),ScriptedPlanner(allowed))
        self.assertEqual((r["status"],r["eligible"],r["tool_calls"]),("answer",False,3))
        # A different read in between is not a consecutive identical observation.
        separated=[call("get_rule","A"),call("get_progress","A"),call("get_rule","A"),FINISH]
        self.assertEqual(run_agent(Q,ToolSession("alice"),ScriptedPlanner(separated))["status"],"answer")

    def test_changed_observation_is_progress(self):
        class Changing(ToolSession):
            def _progress(self, course):
                result=super()._progress(course)
                result["data"]["completed"]=min(self.calls,6)
                return result
        r=run_agent(Q,Changing("alice"),ScriptedPlanner([call("get_progress","A")]*3+[call("get_rule","A"),FINISH]))
        self.assertEqual((r["status"],r["tool_calls"],r["facts"]["get_progress"]["completed"]),("answer",4,3))

    def test_tool_error_observed_no_fake_success(self):
        class Fault(ToolSession):
            def _rule(self, course):
                raise RuntimeError("example secret")
        r=run_agent(Q,Fault("alice"))
        self.assertEqual((r["status"],r["reason"],r["model_calls"],r["tool_calls"]),("error","tool_failure",1,1))
        self.assertNotIn("example secret",json.dumps(r))
        self.assertIsNone(r["eligible"])
        self.assertEqual(r["events"][0]["error_code"],"tool_failure")

    def test_eval_and_counterexample(self):
        report=evaluate()
        self.assertEqual((report["passed"],report["total"],report["ok"]),(16,16,True))
        self.assertEqual(report["live"],"not_run")
        source=json.loads(EVAL_PATH.read_text(encoding="utf-8"))
        source["cases"][0]["eligible"]=True
        changed=evaluate(source)
        self.assertEqual((changed["passed"],changed["total"],changed["ok"]),(15,16,False))
        source["cases"].pop()
        with self.assertRaises(ValueError):
            evaluate(source)

    def test_cli(self):
        p=subprocess.run([sys.executable,"-m","academy_agent.action","evaluate"],capture_output=True,
                         encoding="utf-8",env={**os.environ,"PYTHONUTF8":"1"},timeout=20)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)
        self.assertEqual(json.loads(p.stdout)["passed"],16)
