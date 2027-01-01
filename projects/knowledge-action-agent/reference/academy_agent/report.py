"""Local report exercise. The CLI is a trusted synthetic Alice, not authentication."""
import argparse
import json
import sqlite3
import sys

from .authorization import Actor, Refused
from .stage import STAGE


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="academy-demo.sqlite3")
    subs = parser.add_subparsers(dest="command",required=True)
    subs.add_parser("init")
    for command in ("preview","approve","cancel","execute","receipt"):
        p = subs.add_parser(command)
        p.add_argument("course")
        p.add_argument("task")
        if command != "preview":
            p.add_argument("digest")
    subs.add_parser("evaluate")
    args = parser.parse_args()
    minimum = {"init":17,"preview":18,"approve":18,"cancel":18,"execute":19,"receipt":19,"evaluate":20}
    if not minimum[args.command] <= STAGE <= 30:
        raise Refused("finish_required_stage")
    if args.command == "evaluate":
        from .report_eval import evaluate
        result = evaluate()
        return result, 0 if result["ok"] else 1
    from .storage import Store
    actor = Actor("alice")
    with Store(args.db) as store:
        if args.command == "init":
            store.initialize()
            return {"status":"initialized"},0
        from .approval import preview, decide
        if args.command == "preview":
            return preview(store,actor,args.course,args.task),0
        fields=(store,actor,args.course,args.task,args.digest)
        if args.command in ("approve","cancel"):
            return decide(*fields,args.command),0
        from .commit_report import execute, receipt
        if args.command == "execute":
            return execute(*fields),0
        # Consistent authorization and receipt lookup on one transaction.
        with store.transaction():
            return receipt(*fields),0


def main():
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8",errors="backslashreplace")
    try:
        result, code = run()
    except Refused as exc:
        result, code = {"status":"refused","reason":str(exc)},1
    except NotImplementedError:
        result, code = {"status":"error","reason":"finish_required_stage"},1
    except (sqlite3.Error,OSError,ValueError,TypeError):
        result, code = {"status":"error","reason":"local_storage_or_input_error"},2
    print(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
