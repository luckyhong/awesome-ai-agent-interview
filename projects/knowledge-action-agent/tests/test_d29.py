import unittest
from academy_agent.migration_contract import check


class D29Tests(unittest.TestCase):
    def test_incomplete_and_mutating_submissions_fail(self):
        result=check(lambda d,i,s:{"status":"eligible","version":2})
        self.assertLess(result["passed"],result["total"])
        self.assertEqual(result["total"],10)
        def bad(data,identity,system):
            data["grants"].clear()
            return {"status":"denied","version":None}
        self.assertEqual(check(bad)["passed"],0)

    def test_no_actual_solution_in_public_contract(self):
        import academy_agent.migration_contract as module
        self.assertFalse(hasattr(module,"eligibility"))
