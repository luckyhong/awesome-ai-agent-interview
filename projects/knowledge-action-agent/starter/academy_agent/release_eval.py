"""D27: public, frozen development and release gates; not an unseen benchmark."""
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import sys
import tempfile

from . import report_eval, web_eval
from .agent_loop import run_agent
from .documents import load_documents, _object
from .tools import ToolSession, load_progress
from .telemetry import Trace

PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week6_eval.json"
# IDs/splits are fixed; do not select the easiest cases after execution.
DEV = tuple(f"W4-{i:02d}" for i in range(1,13)) + tuple(f"W5-{i:02d}" for i in range(1,9))
RELEASE = tuple(f"W4-{i:02d}" for i in range(13,17)) + tuple(f"W5-{i:02d}" for i in range(9,13)) + ("W6-01","W6-02")


def observe(case_id, path):
    number = int(case_id.split("-")[1])
    if case_id.startswith("W4-"):
        return report_eval.scenario(report_eval.CASES[number-1], path)
    if case_id.startswith("W5-"):
        return web_eval.scenario(web_eval.CASES[number-1], path)
    if case_id == "W6-01":
        documents = [replace(d, active=False) if d.doc_id=="course-a-policy" and d.active else d
                     for d in load_documents()]
        session = ToolSession("alice", documents=documents)
    elif case_id == "W6-02":
        records = [replace(p, score=None) if p.identity=="bob" and p.course=="A" else p
                   for p in load_progress()]
        session = ToolSession("bob", records=records)
    else:
        raise ValueError("unknown case")
    result = run_agent("Can I get the Course A certificate?", session)
    # No database is opened for these read-only scenarios; rows are not applicable.
    return {"outcome": result["status"]+":"+result["reason"], "rows": None}


def evaluate(data=None, split="release"):
    raise NotImplementedError("D27: validate frozen sets, measure actual scenarios and compare")


def main():
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--split",choices=("release","development"),default="release")
    args=p.parse_args()
    try:
        report=evaluate(split=args.split)
    except (ValueError,OSError,NotImplementedError):
        print(json.dumps({"ok":False,"reason":"invalid_fixture_or_unfinished"}))
        return 2
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 0 if report["ok"] else 1


if __name__=="__main__":
    raise SystemExit(main())
