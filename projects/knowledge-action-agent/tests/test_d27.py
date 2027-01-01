import json
import unittest
from academy_agent.telemetry import Trace
from academy_agent.release_eval import evaluate, PATH


class D27Tests(unittest.TestCase):
    def test_trace_allowlist_and_error(self):
        trace=Trace()
        with trace.span("preview") as record:
            record["authorization"]="secret"
            record["result"]="refused"
        with self.assertRaisesRegex(RuntimeError,"private"):
            with trace.span("worker"):
                raise RuntimeError("private")
        out=trace.export()
        self.assertNotIn("secret",json.dumps(out))
        self.assertNotIn("private",json.dumps(out))
        self.assertEqual([r["result"] for r in out["spans"]],["refused","error"])
        self.assertEqual([r["seq"] for r in out["spans"]],[1,2])
        self.assertTrue(all(r["elapsed_ms"]>=0 for r in out["spans"]))
        self.assertIsNone(out["provider_cost"])
        with self.assertRaises(ValueError):
            with trace.span("Bearer secret"):
                pass

    def test_frozen_release_and_mutation(self):
        r=evaluate()
        self.assertEqual((r["passed"],r["total"],r["ok"],r["live_model"]),(10,10,True,"not_run"))
        self.assertEqual(len({c["trace"]["trace_id"] for c in r["cases"]}),10)
        data=json.loads(PATH.read_text(encoding="utf-8"))
        data["release"][0]["rows"]=[0,0,0]
        self.assertEqual(evaluate(data)["passed"],9)
        data["release"].pop()
        with self.assertRaises(ValueError):
            evaluate(data)

    def test_development_denominator(self):
        r=evaluate(split="development")
        self.assertEqual((r["passed"],r["total"]),(20,20))


class D27LiveAdapterTests(unittest.TestCase):
    """Provider-shaped transport fixtures, never actual paid model calls."""
    def test_function_proposals_use_actual_local_loop(self):
        from academy_agent.live_planner import LivePlanner, compare
        sent=[]
        actions=iter(("get_rule","get_progress","finish"))
        def exchange(body,headers,timeout):
            payload=json.loads(body)
            sent.append(payload)
            return 200,{},json.dumps({"status":"completed","output":[
                {"type":"function_call","name":next(actions),"arguments":"{}","call_id":"fixture"}],
                "usage":{"input_tokens":12,"output_tokens":2}}).encode()
        planner=LivePlanner("fake-test-key","fixture-model",exchange=exchange)
        report=compare(planner,"alice")
        self.assertTrue(report["matches_local"])
        self.assertIs(report["eligible"],False)
        self.assertEqual((report["transport_attempts"],report["tool_calls"]),(3,2))
        self.assertEqual(report["provider_reported_usage"],{"input_tokens":36,"output_tokens":6})
        self.assertEqual([json.loads(s["input"])["successful_reads"] for s in sent],
                         [[],["get_rule"],["get_progress","get_rule"]])
        self.assertTrue(all(s["store"] is False and s["parallel_tool_calls"] is False for s in sent))
        self.assertNotIn("alice",json.dumps(sent))
        self.assertNotIn("fake-test-key",json.dumps(sent))

    def test_unknown_proposals_and_early_finish_fail(self):
        from academy_agent.live_planner import LivePlanner, compare
        for name,args in (("approve","{}"),("get_rule",'{"identity":"bob"}'),("finish","{}")):
            with self.subTest(name=name):
                def exchange(body,headers,timeout):
                    return 200,{},json.dumps({"status":"completed","output":[
                        {"type":"function_call","name":name,"arguments":args,"call_id":"fixture"}]}).encode()
                report=compare(LivePlanner("fake-key","fixture-model",exchange=exchange),"alice")
                self.assertFalse(report["matches_local"])
                self.assertEqual(report["tool_calls"],0)
                self.assertEqual(report["transport_attempts"],1)
                self.assertIsNone(report["provider_reported_usage"])

    def test_budget_no_implicit_retry(self):
        from academy_agent.live_planner import LivePlanner, compare
        def denied(*args):
            return 429,{},b'{}'
        report=compare(LivePlanner("fake-key","fixture-model",exchange=denied),"bob")
        self.assertEqual(report["transport_attempts"],1)
        self.assertFalse(report["matches_local"])
        self.assertIsNone(report["provider_reported_usage"])
