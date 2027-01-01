"""Third-week local fixture commands; never grant access through query text."""
import argparse
import json
import sys

from .stage import STAGE


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    tool = sub.add_parser("tool")
    tool.add_argument("name")
    tool.add_argument("arguments", help="JSON object; only course is accepted")
    route = sub.add_parser("route")
    route.add_argument("question")
    task = sub.add_parser("run")
    task.add_argument("question")
    task.add_argument("--model-budget", type=int, default=5)
    task.add_argument("--tool-budget", type=int, default=4)
    task.add_argument("--context-limit", type=int, default=3000)
    sub.add_parser("evaluate")
    args = parser.parse_args()
    minimum = {"tool": 11, "route": 12, "run": 13, "evaluate": 15}[args.command]
    if not minimum <= STAGE <= 30:
        return {"error": "finish_required_stage"}, 1
    from .documents import _object
    from .tools import ToolSession
    # CLI identity intentionally fixed: not real authentication.
    session = ToolSession("alice")
    if args.command == "tool":
        result = session.execute(args.name, json.loads(args.arguments, object_pairs_hook=_object))
        return dict(result, tool_calls=session.calls), 0 if result["status"] == "ok" else 1
    if args.command == "route":
        from dataclasses import asdict
        from .routing import route_question
        return asdict(route_question(args.question)), 0
    if args.command == "evaluate":
        from .loop_eval import evaluate
        report = evaluate()
        return report, 0 if report["ok"] else 1
    from .agent_loop import run_agent
    result = run_agent(args.question, session, model_budget=args.model_budget,
                       tool_budget=args.tool_budget, context_limit=args.context_limit)
    return result, 1 if result["status"] == "error" else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        result, code = run()
    except (ValueError, OSError, TypeError, KeyError, RecursionError):
        result, code = {"error": "invalid_input_or_fixture"}, 2
    except NotImplementedError:
        result, code = {"error": "finish_required_stage"}, 1
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
