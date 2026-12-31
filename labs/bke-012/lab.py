"""Durable local task platform with SQLite and real crash/restart exercise.

Only fictional local reports. Trusted fixture identities and a supplied logical
clock simplify the business boundary. No HTTP server, external effect, LLM or broker.
The report receipt and terminal task state share ONE local transaction.
"""
import json
import sqlite3
import sys
import os
import subprocess
import tempfile
from pathlib import Path
from dataclasses import dataclass
from contextlib import contextmanager

ALLOWED={"alice","bob"}

@dataclass(frozen=True)
class Lease:
    task_id:int
    version:int
    deadline:int

class Platform:
    def __init__(self,file):
        self.file=str(file)
        with self.tx() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY, owner TEXT NOT NULL, key TEXT NOT NULL,
                payload TEXT NOT NULL, state TEXT NOT NULL, version INTEGER NOT NULL DEFAULT 0,
                deadline INTEGER, attempts INTEGER NOT NULL DEFAULT 0,
                UNIQUE(owner,key))""")
            db.execute("""CREATE TABLE IF NOT EXISTS events (
                seq INTEGER PRIMARY KEY, task_id INTEGER NOT NULL, state TEXT NOT NULL,
                version INTEGER NOT NULL)""")
            db.execute("""CREATE TABLE IF NOT EXISTS reports (
                task_id INTEGER PRIMARY KEY, content TEXT NOT NULL)""")
    @contextmanager
    def tx(self):
        db=sqlite3.connect(self.file,timeout=5)
        db.row_factory=sqlite3.Row
        try:
            db.execute("BEGIN IMMEDIATE")
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()
    @staticmethod
    def event(db,task_id,state,version):
        db.execute("INSERT INTO events(task_id,state,version) VALUES(?,?,?)",(task_id,state,version))
    def submit(self,owner,key,payload):
        if owner not in ALLOWED:
            return "denied",None
        if not isinstance(key,str) or not key or not isinstance(payload,str) or not payload:
            return "invalid",None
        with self.tx() as db:
            existing=db.execute("SELECT id,payload FROM tasks WHERE owner=? AND key=?",(owner,key)).fetchone()
            if existing is not None:
                return ("accepted",existing["id"]) if existing["payload"]==payload else ("conflict",None)
            task=db.execute("INSERT INTO tasks(owner,key,payload,state) VALUES(?,?,?,'queued')",(owner,key,payload)).lastrowid
            self.event(db,task,"queued",0)
            return "accepted",task
    def claim(self, now, ttl=10, max_attempts=3):
        if ttl<=0 or max_attempts<1:
            raise ValueError("positive ttl and attempts required")
        with self.tx() as db:
            # BEGIN IMMEDIATE serializes competing local writers.
            while True:
                row=db.execute("""SELECT * FROM tasks WHERE state='queued'
                    OR (state='running' AND deadline<=?) ORDER BY id LIMIT 1""",(now,)).fetchone()
                if row is None:
                    return None
                version=row["version"]+1
                if row["attempts"] < max_attempts:
                    break
                # Terminalize exhausted work, then continue to other queued work.
                db.execute("UPDATE tasks SET state='failed',version=?,deadline=NULL WHERE id=?",(version,row["id"]))
                self.event(db,row["id"],"failed",version)
            deadline=now+ttl
            db.execute("UPDATE tasks SET state='running',version=?,deadline=?,attempts=attempts+1 WHERE id=?",(version,deadline,row["id"]))
            self.event(db,row["id"],"running",version)
            return Lease(row["id"],version,deadline)
    def complete(self,lease,now,crash=False):
        with self.tx() as db:
            row=db.execute("SELECT * FROM tasks WHERE id=?",(lease.task_id,)).fetchone()
            if row is None:
                return "missing"
            if row["state"]=="succeeded" and row["version"]==lease.version:
                # The local receipt shares the transaction with terminal state.
                return "receipt"
            if row["state"]!="running" or row["version"]!=lease.version or row["deadline"]<=now:
                return "stale"
            db.execute("INSERT INTO reports VALUES(?,?)",(lease.task_id,"Local report: "+row["payload"]))
            if crash:
                # Real process exit inside transaction; SQLite must roll it back.
                os._exit(23)
            db.execute("UPDATE tasks SET state='succeeded',deadline=NULL WHERE id=?",(lease.task_id,))
            self.event(db,lease.task_id,"succeeded",lease.version)
            return "succeeded"
    def cancel(self,owner,task_id):
        with self.tx() as db:
            row=db.execute("SELECT * FROM tasks WHERE owner=? AND id=?",(owner,task_id)).fetchone()
            if row is None or owner not in ALLOWED:
                return "denied"
            if row["state"] in {"succeeded","failed","canceled"}:
                return row["state"]
            version=row["version"]+1
            db.execute("UPDATE tasks SET state='canceled',version=?,deadline=NULL WHERE id=?",(version,task_id))
            self.event(db,task_id,"canceled",version)
            return "canceled"
    def status(self,owner,task_id):
        with self.tx() as db:
            row=db.execute("SELECT state,version,attempts FROM tasks WHERE owner=? AND id=?",(owner,task_id)).fetchone()
            return dict(row) if row is not None and owner in ALLOWED else None
    def events(self,owner,task_id,after=0):
        with self.tx() as db:
            if owner not in ALLOWED or not db.execute("SELECT 1 FROM tasks WHERE owner=? AND id=?",(owner,task_id)).fetchone():
                return None
            return [dict(r) for r in db.execute("SELECT seq,state,version FROM events WHERE task_id=? AND seq>? ORDER BY seq",(task_id,after))]
    def report_count(self):
        with self.tx() as db:
            return db.execute("SELECT COUNT(*) FROM reports").fetchone()[0]

def crash_worker(file):
    p=Platform(file)
    lease=p.claim(0)
    if lease is None:
        raise RuntimeError("no work")
    p.complete(lease,1,crash=True)

def launch_crash(file):
    return subprocess.run([sys.executable,str(Path(__file__).resolve()),"crash-worker",str(file)],check=False,timeout=10).returncode

def demo():
    with tempfile.TemporaryDirectory() as d:
        file=Path(d)/"tasks.sqlite"
        p=Platform(file)
        _,task=p.submit("alice","k","Agent basics")
        print("created",task,p.status("alice",task))
        print("child exit",launch_crash(file))
        p=Platform(file)
        print("after crash",p.status("alice",task),"reports",p.report_count())
        lease=p.claim(10)
        print("new lease",lease)
        print("old completion",p.complete(Lease(task,1,10),11))
        print(p.complete(lease,11),p.complete(lease,12),"reports",p.report_count())
        print(json.dumps(p.events("alice",task),ensure_ascii=False))

if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="crash-worker":
        crash_worker(sys.argv[2])
    else:
        demo()
