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
    task_id(task)
    check_digest(digest)
    with store.transaction():
        store.grant_check(actor,actor.identity,course)
        row=store.db.execute("SELECT * FROM jobs WHERE owner=? AND task=?",(actor.identity,task)).fetchone()
        if row:
            if row["course"]!=course or row["digest"]!=digest:
                raise Refused("conflict")
            return _public(row)
        intent=store.db.execute("SELECT * FROM intents WHERE owner=? AND task=?",(actor.identity,task)).fetchone()
        if not intent:
            raise Refused("denied")
        if intent["course"]!=course or intent["digest"]!=digest:
            raise Refused("conflict")
        if intent["state"]!="approved":
            raise Refused("already_committed" if intent["state"]=="committed" else "not_approved")
        if now_seconds(clock)>=intent["expires"]:
            raise Refused("expired")
        store.db.execute("""INSERT INTO jobs(owner,task,course,digest,state,attempts)
                          VALUES (?,?,?,?,'queued',0)""",(actor.identity,task,course,digest))
        _event(store,actor.identity,task,"queued")
        return _public(_job(store,actor,task))


def _finish(store,row,state,reason=None):
    store.db.execute("UPDATE jobs SET state=?,reason=?,lease=NULL,until_at=NULL WHERE id=?",
                     (state,reason,row["id"]))
    _event(store,row["owner"],row["task"],state,reason)


def cancel_job(store,actor,task):
    with store.transaction():
        row=_job(store,actor,task)
        intent=store.db.execute("SELECT state FROM intents WHERE owner=? AND task=?",
                                (actor.identity,task)).fetchone()
        if row["state"]=="succeeded" or intent["state"]=="committed":
            raise Refused("already_committed")
        if row["state"]=="failed":
            raise Refused("terminal_job")
        if row["state"]=="cancelled":
            return _public(row)
        store.db.execute("UPDATE intents SET state='cancelled' WHERE owner=? AND task=?",
                         (actor.identity,task))
        _finish(store,row,"cancelled")
        return _public(_job(store,actor,task))


def claim(store,*,clock=clock_seconds):
    with store.transaction():
        now=now_seconds(clock)
        rows=store.db.execute("""SELECT * FROM jobs WHERE state='queued' OR
                               (state='running' AND until_at<=?) ORDER BY id""",(now,)).fetchall()
        for row in rows:
            intent=store.db.execute("SELECT state FROM intents WHERE owner=? AND task=?",
                                    (row["owner"],row["task"])).fetchone()
            if intent["state"]=="cancelled":
                _finish(store,row,"cancelled")
                continue
            if row["attempts"]>=MAX_ATTEMPTS:
                # If a trusted earlier local CLI committed the intent, do not
                # incorrectly claim that the business effect was rolled back.
                if intent["state"]=="committed":
                    _finish(store,row,"succeeded")
                else:
                    _finish(store,row,"failed","attempt_limit")
                continue
            lease=secrets.token_urlsafe(24)
            store.db.execute("""UPDATE jobs SET state='running',attempts=attempts+1,
                             lease=?,until_at=?,reason=NULL WHERE id=?""",(lease,now+LEASE_SECONDS,row["id"]))
            _event(store,row["owner"],row["task"],"running")
            return dict(store.db.execute("SELECT * FROM jobs WHERE id=?",(row["id"],)).fetchone())
    return None


def _fenced(store,job,clock):
    row=store.db.execute("SELECT * FROM jobs WHERE id=?",(job["id"],)).fetchone()
    if (not row or row["state"]!="running" or row["lease"]!=job["lease"]
            or any(row[key]!=job[key] for key in ("owner","task","course","digest"))
            or now_seconds(clock)>=row["until_at"]):
        raise Refused("stale_lease")
    return row


def work(store,job,*,clock=clock_seconds,before_commit=None,after_commit=None):
    """One worker attempt. The completion event joins the business transaction."""
    actor=Actor(job["owner"])
    def inside():
        row=_fenced(store,job,clock)
        _finish(store,row,"succeeded")
        if before_commit:
            before_commit()
    try:
        # Fast stale check reduces wasted computation, but the decisive fence
        # is inside the W4 business transaction immediately before commit.
        with store.transaction():
            _fenced(store,job,clock)
        result=execute(store,actor,job["course"],job["task"],job["digest"],
                       clock=clock,before_commit=inside,after_commit=after_commit)
        # execute returns early on existing receipt (e.g. approved old CLI).
        # Reconcile, never insert an extra business effect.
        with store.transaction():
            row=store.db.execute("SELECT * FROM jobs WHERE id=?",(job["id"],)).fetchone()
            if row["state"]!="succeeded":
                row=_fenced(store,job,clock)
                receipt(store,actor,job["course"],job["task"],job["digest"])
                _finish(store,row,"succeeded")
        return result
    except Refused as exc:
        if str(exc)=="stale_lease":
            return None
        # A revoked resource cannot be disclosed via job reads; recording a
        # terminal reason is internal bookkeeping, not a business write.
        with store.transaction():
            try:
                row=_fenced(store,job,clock)
            except Refused:
                return None
            intent=store.db.execute("SELECT state FROM intents WHERE owner=? AND task=?",
                                    (row["owner"],row["task"])).fetchone()
            if intent["state"]=="cancelled":
                _finish(store,row,"cancelled")
            else:
                _finish(store,row,"failed",str(exc))
        return None
    except sqlite3.OperationalError:
        # No success claim. Lease expiry allows a bounded retry.
        return None


def run_once(path,*,clock=clock_seconds):
    with Store(path) as store:
        job=claim(store,clock=clock)
        if job is None:
            return False
        work(store,job,clock=clock)
        return True
