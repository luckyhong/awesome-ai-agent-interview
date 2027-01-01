"""Maintainer fixture: terminate a child at two local SQLite commit boundaries."""
import subprocess
import sys

CHILD = """
import os,sys
from academy_agent.storage import Store
from academy_agent.authorization import Actor
from academy_agent.commit_report import execute
path,digest,boundary=sys.argv[1:]
with Store(path) as store:
    execute(store,Actor('alice'),'A','probe',digest,clock=lambda: 100,
            **{boundary: lambda: os._exit(73)})
"""


def crash(path, digest, boundary):
    if boundary not in ("before_commit","after_commit"):
        raise ValueError("unknown boundary")
    p = subprocess.run([sys.executable,"-c",CHILD,str(path),digest,boundary],
                       capture_output=True,timeout=30)
    if p.returncode != 73:
        raise RuntimeError(f"child did not reach {boundary}: {p.returncode}")
