import copy
import json
import unittest
from academy_agent.evaluation import evaluate, EVAL_PATH
from test_d01 import cli


class D05Tests(unittest.TestCase):
    def test_frozen_evaluation(self):
        report = evaluate()
        self.assertEqual((report["passed"], report["total"], report["ok"]), (8,8,True))
        self.assertEqual(report["live"], "not_run")
        self.assertEqual([c["id"] for c in report["cases"]], [f"W1-{n:02d}" for n in range(1,9)])
        self.assertTrue(all(c["passed"] and all(c["checks"].values()) for c in report["cases"]))

    def test_wrong_expected_result_fails(self):
        data = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
        data = copy.deepcopy(data)
        data["cases"][0]["status"] = "clarify"
        report = evaluate(data)
        self.assertFalse(report["ok"])
        self.assertEqual((report["passed"],report["total"]),(7,8))
        self.assertFalse(report["cases"][0]["passed"])

    def test_duplicate_or_empty_case_set_rejected(self):
        source = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
        for cases in ([], source["cases"][:-1] + [source["cases"][0]]):
            changed = dict(source, cases=cases)
            with self.assertRaises(ValueError):
                evaluate(changed)

    def test_cli_report(self):
        p = cli("evaluate", "--json")
        self.assertEqual(p.returncode, 0, p.stdout+p.stderr)
        report = json.loads(p.stdout)
        self.assertEqual((report["passed"],report["total"]),(8,8))


if __name__ == "__main__":
    unittest.main()
