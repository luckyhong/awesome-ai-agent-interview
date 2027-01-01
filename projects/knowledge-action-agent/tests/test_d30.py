import tempfile
from pathlib import Path
import unittest
from academy_agent.graduation import workflow, lease_fence, MAPPING


class D30Tests(unittest.TestCase):
    def test_two_traces_real_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            for approved in (True,False):
                result=workflow(Path(tmp)/f"{approved}.sqlite3",approved)
                self.assertTrue(result["ok"])
                self.assertEqual(result["counts"],[1,1,1] if approved else [1,0,0])
                labels=[s["operation"] for s in result["trace"]["spans"]]
                self.assertIn("preview",labels)
                self.assertIn("receipt",labels)
                self.assertEqual("worker" in labels,approved)

    def test_late_worker_and_contract_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(lease_fence(Path(tmp)/"fence.sqlite3"))
        self.assertEqual(set(MAPPING),{f"E2E-{i:02d}" for i in range(1,9)})
