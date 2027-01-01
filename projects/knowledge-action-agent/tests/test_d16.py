import unittest
from academy_agent.authorization import Actor, Refused, authorize, task_id


class D16Tests(unittest.TestCase):
    def test_own_grant_only(self):
        grants={("alice","A"),("bob","A"),("alice","B")}
        for owner in ("alice","bob"):
            authorize(Actor(owner),owner,"A",grants)
        for actor,owner in (("alice","bob"),("bob","alice")):
            with self.assertRaisesRegex(Refused,"^denied$"):
                authorize(Actor(actor),owner,"A",grants)

    def test_missing_and_revoked_are_same_denial(self):
        grants={("alice","A")}
        authorize(Actor("alice"),"alice","A",grants)
        grants.clear()
        for owner,course in (("alice","A"),("alice","Z"),("bob","A"),("unknown","A")):
            with self.assertRaisesRegex(Refused,"^denied$"):
                authorize(Actor("alice"),owner,course,grants)

    def test_invalid_identity_and_task(self):
        for invalid in (True,"mallory",{"identity":"alice"}):
            with self.assertRaises(Refused):
                Actor(invalid)
        self.assertEqual(task_id("lesson-1_A"),"lesson-1_A")
        for invalid in ("","a"*65,"../foo","' OR 1=1","a\n",True):
            with self.assertRaisesRegex(Refused,"invalid_task"):
                task_id(invalid)
