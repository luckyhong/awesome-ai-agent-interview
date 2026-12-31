"""Offline integration exercise: deterministic course report, no LLM or MCP/A2A SDK.

SQLite persists a local fictional report and receipt atomically. The task checkpoint
is deliberately separate, so a crash between effect and checkpoint can be tested.
All identities and approvals are trusted fixture inputs, not user/model text.
Production would need authenticated identities, transaction isolation policy,
expiry/revocation, real provider contracts and a durable scheduler.
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import sqlite3
import tempfile
from contextlib import closing

@dataclass(frozen=True)
class Evidence:
    task: str
    principal: str
    version: int
    value: str

@dataclass(frozen=True)
class Approval:
    principal: str
    operation: str
    digest: str

def digest(content):
    return hashlib.sha256(content.encode()).hexdigest()

def preview(principal, evidence, required_version=2):
    """Validate before aggregation; fail closed on missing, duplicate or stale results."""
    if principal not in {"alice", "bob"}:
        return {"status":"denied"}
    by_task = {}
    for item in evidence:
        if (item.principal != principal or item.version != required_version
                or item.task not in {"catalog", "progress"} or not item.value):
            return {"status":"invalid_evidence"}
        if item.task in by_task and by_task[item.task] != item:
            return {"status":"conflicting_evidence"}
        by_task[item.task] = item
    if set(by_task) != {"catalog","progress"}:
        return {"status":"incomplete"}
    return {"status":"preview", "content":
            f"Catalog: {by_task['catalog'].value}; Progress: {by_task['progress'].value}"}

class Ledger:
    def __init__(self, file):
        self.file = file
        with closing(sqlite3.connect(file)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS reports (principal TEXT, op TEXT, digest TEXT, content TEXT, PRIMARY KEY(principal, op))")

    def save(self, principal, op, content, approval):
        value_digest = digest(content)
        if approval != Approval(principal, op, value_digest):
            return "denied"
        # A transaction atomically commits this local demo's effect and receipt.
        # The task checkpoint deliberately remains outside this transaction.
        with closing(sqlite3.connect(self.file)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            record = db.execute("SELECT digest FROM reports WHERE principal=? AND op=?", (principal,op)).fetchone()
            if record is not None:
                return "saved" if record[0] == value_digest else "conflict"
            db.execute("INSERT INTO reports VALUES(?,?,?,?)",(principal,op,value_digest,content))
        return "saved"

    def count(self):
        with closing(sqlite3.connect(self.file)) as db, db:
            return db.execute("SELECT COUNT(*) FROM reports").fetchone()[0]

def execute(checkpoint, ledger, approval=None, crash=False):
    if checkpoint.get("status") == "done":
        return "done"
    if checkpoint.get("status") != "ready":
        return "blocked_no_preview"
    result=ledger.save(checkpoint["principal"],checkpoint["op"],checkpoint["content"],approval)
    if result != "saved":
        return result
    if crash:
        return "crashed_before_checkpoint"
    checkpoint["status"]="done"
    return "done"

def fixture(principal="alice"):
    return [Evidence("catalog",principal,2,"Agent basics"),
            Evidence("progress",principal,2,"4/6")]

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        file=Path(d)/"reports.sqlite"
        result=preview("alice",fixture())
        print(result)
        cp={"status":"ready","principal":"alice","op":"report-1","content":result["content"]}
        print("without approval:",execute(cp,Ledger(file)))
        approved=Approval("alice","report-1",digest(result["content"]))
        print("after effect:",execute(cp,Ledger(file),approved,crash=True))
        print("reopened DB:",execute(cp,Ledger(file),approved))
        print("actual report count:",Ledger(file).count())
