import sqlite3
import tempfile
import unittest
from pathlib import Path
from academy_agent.storage import Store
from academy_agent.authorization import Actor, Refused


class StoreCase(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix="academy test ")
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"state.sqlite3"

    def opened(self):
        s=Store(self.path)
        s.initialize()
        self.addCleanup(s.db.close)
        return s


class D17Tests(StoreCase):
    def test_reopen_no_regrant(self):
        s=self.opened()
        s.grant_check(Actor("alice"),"alice","A")
        with s.transaction():
            s.db.execute("DELETE FROM grants WHERE owner='alice' AND course='A'")
        with Store(self.path) as other:
            other.initialize()
            with self.assertRaisesRegex(Refused,"denied"):
                other.grant_check(Actor("alice"),"alice","A")

    def test_real_rollback_and_commit(self):
        s=self.opened()
        row=("alice","task","A","a"*64,"{}",400,"approved")
        with self.assertRaises(RuntimeError):
            with s.transaction():
                s.db.execute("INSERT INTO intents VALUES (?,?,?,?,?,?,?)",row)
                raise RuntimeError("failed halfway")
        with Store(self.path) as other:
            self.assertEqual(other.counts(),(0,0,0))
        with s.transaction():
            s.db.execute("INSERT INTO intents VALUES (?,?,?,?,?,?,?)",row)
        with Store(self.path) as other:
            self.assertEqual(other.counts(),(1,0,0))

    def test_foreign_keys_and_unique_operation(self):
        s=self.opened()
        with self.assertRaises(sqlite3.IntegrityError):
            with s.transaction():
                s.db.execute("INSERT INTO receipts VALUES ('alice','missing',?)",("a"*64,))
        row=("alice","task","A","a"*64,"{}",400,"approved")
        with self.assertRaises(sqlite3.IntegrityError):
            with s.transaction():
                s.db.execute("INSERT INTO intents VALUES (?,?,?,?,?,?,?)",row)
                s.db.execute("INSERT INTO intents VALUES (?,?,?,?,?,?,?)",row)
        self.assertEqual(s.counts(),(0,0,0))
