"""Sequential, durable job fixture. Local SQLite, no real external effects.

A simulated effect and the job status commit separately. A stable operation
ID allows recovery after an injected failure. No concurrent worker guarantees.
"""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory


class SimulatedCrash(RuntimeError):
    pass


def connect(path):
    db = sqlite3.connect(path)
    db.executescript("""
    CREATE TABLE IF NOT EXISTS jobs (
        id TEXT PRIMARY KEY, payload TEXT NOT NULL,
        state TEXT NOT NULL, result TEXT
    );
    CREATE TABLE IF NOT EXISTS effects (
        operation_id TEXT PRIMARY KEY, payload TEXT NOT NULL, result TEXT NOT NULL
    );
    """)
    return db


def submit(db, job_id, payload):
    with db:
        db.execute("INSERT OR IGNORE INTO jobs VALUES (?, ?, 'queued', NULL)", (job_id, payload))
        row = db.execute("SELECT payload FROM jobs WHERE id=?", (job_id,)).fetchone()
        if row[0] != payload:
            raise ValueError("job ID already bound to different payload")
    return job_id


def status(db, job_id):
    row = db.execute("SELECT state,result FROM jobs WHERE id=?", (job_id,)).fetchone()
    if row is None:
        raise KeyError(job_id)
    return row


def reconcile_or_save(db, operation_id, payload):
    # Simulates an external service with an idempotent operation ID and
    # a queryable receipt; its commit is independent of job status.
    with db:
        db.execute("INSERT OR IGNORE INTO effects VALUES (?, ?, ?)",
                   (operation_id, payload, f"report:{payload}"))
        stored, result = db.execute("SELECT payload,result FROM effects WHERE operation_id=?",
                                    (operation_id,)).fetchone()
        if stored != payload:
            raise ValueError("operation identity mismatch")
    return result


def work(db, job_id, crash_after_effect=False):
    current, result = status(db, job_id)
    if current == "succeeded":
        return result
    with db:
        db.execute("UPDATE jobs SET state='running' WHERE id=?", (job_id,))
    payload = db.execute("SELECT payload FROM jobs WHERE id=?", (job_id,)).fetchone()[0]
    result = reconcile_or_save(db, job_id, payload)
    if crash_after_effect:
        raise SimulatedCrash("effect committed; job result not yet recorded")
    with db:
        db.execute("UPDATE jobs SET state='succeeded',result=? WHERE id=?", (result, job_id))
    return result


def effect_count(db):
    return db.execute("SELECT COUNT(*) FROM effects").fetchone()[0]


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        path = Path(temp) / "jobs.db"
        db = connect(path)
        submit(db, "J1", "course-101")
        try:
            work(db, "J1", crash_after_effect=True)
        except SimulatedCrash:
            print("interrupted:", status(db, "J1"), "effects:", effect_count(db))
        db.close()
        db = connect(path)
        print("reopened:", status(db, "J1"))
        work(db, "J1")
        print("recovered:", status(db, "J1"), "effects:", effect_count(db))
        db.close()
