"""D23: durable jobs, bounded leases and fenced local report effects."""
import secrets
import sqlite3

from .approval import check_digest, clock_seconds, now_seconds
from .authorization import Actor, Refused, task_id
from .commit_report import execute, receipt
from .storage import Store

LEASE_SECONDS=10
MAX_ATTEMPTS=3
SCHEMA="""
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  owner TEXT NOT NULL,
  task TEXT NOT NULL,
  course TEXT NOT NULL,
  digest TEXT NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('queued','running','succeeded','failed','cancelled')),
  attempts INTEGER NOT NULL CHECK(attempts BETWEEN 0 AND 3),
  lease TEXT,
  until_at INTEGER,
  reason TEXT,
  UNIQUE(owner,task),
  FOREIGN KEY(owner,task,course,digest) REFERENCES intents(owner,task,course,digest)
);
CREATE TABLE IF NOT EXISTS job_events (
  owner TEXT NOT NULL,
  task TEXT NOT NULL,
  seq INTEGER NOT NULL,
  state TEXT NOT NULL,
  reason TEXT,
  PRIMARY KEY(owner,task,seq),
  FOREIGN KEY(owner,task) REFERENCES jobs(owner,task)
);
"""


def initialize(store):
    with store.transaction():
        for stmt in SCHEMA.split(";"):
            if stmt.strip():
                store.db.execute(stmt)


def _event(store, owner, task, state, reason=None):
    store.db.execute("""INSERT INTO job_events
        SELECT ?,?,coalesce(max(seq),0)+1,?,? FROM job_events WHERE owner=? AND task=?""",
        (owner,task,state,reason,owner,task))


def _job(store,actor,task):
    task_id(task)
    row=store.db.execute("SELECT * FROM jobs WHERE owner=? AND task=?",(actor.identity,task)).fetchone()
    if not row:
        raise Refused("denied")
    store.grant_check(actor,actor.identity,row["course"])
    return row


def _public(row):
    # Never expose lease token, internal IDs or another subject.
    return {key:row[key] for key in ("task","course","digest","state","attempts","reason")}


def get_job(store,actor,task):
    with store.transaction():
        return _public(_job(store,actor,task))


def enqueue(store,actor,course,task,digest,*,clock=clock_seconds):
    raise NotImplementedError("TODO: enqueue")


def _finish(store,row,state,reason=None):
    store.db.execute("UPDATE jobs SET state=?,reason=?,lease=NULL,until_at=NULL WHERE id=?",
                     (state,reason,row["id"]))
    _event(store,row["owner"],row["task"],state,reason)


def cancel_job(store,actor,task):
    raise NotImplementedError("TODO: cancel_job")


def claim(store,*,clock=clock_seconds):
    raise NotImplementedError("TODO: claim")


def _fenced(store,job,clock):
    row=store.db.execute("SELECT * FROM jobs WHERE id=?",(job["id"],)).fetchone()
    if (not row or row["state"]!="running" or row["lease"]!=job["lease"]
            or any(row[key]!=job[key] for key in ("owner","task","course","digest"))
            or now_seconds(clock)>=row["until_at"]):
        raise Refused("stale_lease")
    return row


def work(store,job,*,clock=clock_seconds,before_commit=None,after_commit=None):
    """One worker attempt. The completion event joins the business transaction."""
    raise NotImplementedError("TODO: work")


def run_once(path,*,clock=clock_seconds):
    with Store(path) as store:
        job=claim(store,clock=clock)
        if job is None:
            return False
        work(store,job,clock=clock)
        return True
