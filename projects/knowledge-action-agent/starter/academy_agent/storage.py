"""D17: local SQLite state; no implicit grants on reopening a database."""
from contextlib import contextmanager
import sqlite3

from .authorization import authorize

SCHEMA = """
CREATE TABLE IF NOT EXISTS grants (
  owner TEXT NOT NULL CHECK(owner IN ('alice','bob')),
  course TEXT NOT NULL CHECK(course IN ('A','B')),
  PRIMARY KEY(owner, course)
);
CREATE TABLE IF NOT EXISTS intents (
  owner TEXT NOT NULL,
  task TEXT NOT NULL,
  course TEXT NOT NULL CHECK(course IN ('A','B')),
  digest TEXT NOT NULL CHECK(length(digest)=64),
  payload TEXT NOT NULL,
  expires INTEGER NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('approved','cancelled','committed')),
  PRIMARY KEY(owner, task),
  UNIQUE(owner, task, course, digest)
);
CREATE TABLE IF NOT EXISTS reports (
  owner TEXT NOT NULL,
  task TEXT NOT NULL,
  course TEXT NOT NULL,
  digest TEXT NOT NULL,
  payload TEXT NOT NULL,
  PRIMARY KEY(owner, task),
  UNIQUE(owner, task, digest),
  FOREIGN KEY(owner, task, course, digest) REFERENCES intents(owner, task, course, digest)
);
CREATE TABLE IF NOT EXISTS receipts (
  owner TEXT NOT NULL,
  task TEXT NOT NULL,
  digest TEXT NOT NULL,
  PRIMARY KEY(owner, task),
  FOREIGN KEY(owner, task, digest) REFERENCES reports(owner, task, digest)
);
"""


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, isolation_level=None, timeout=5)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    def initialize(self):
        # Seed only on first initialization, not on every startup. Serialize
        # concurrent first-time initialization; never restore revoked access.
        raise NotImplementedError("TODO: initialize")

    @contextmanager
    def transaction(self):
        raise NotImplementedError("TODO: transaction")
        yield  # keep the contextmanager generator contract

    def grant_check(self, actor, owner, course):
        raise NotImplementedError("TODO: grant_check")

    def counts(self):
        # Maintainer/test-only inspection, not a user-facing cross-tenant API.
        return tuple(self.db.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
                     for table in ("intents", "reports", "receipts"))
