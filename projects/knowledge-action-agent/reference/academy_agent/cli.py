"""Stable local entry point for the five learning units."""
import argparse
import json
import os
import sys
from .contracts import error, echo, safe_display, validate_question
from .stage import STAGE


class UsageError(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # argparse may include raw user input in errors.
        raise UsageError


def parser():
    root = Parser(prog="python -m academy_agent")
    sub = root.add_subparsers(dest="command", required=True)
    ask = sub.add_parser("ask", help="ask a fictional academy question")
    ask.add_argument("question")
    ask.add_argument("--json", action="store_true", help="machine-readable result")
    ask.add_argument("--echo", action="store_true", help="D01 only: no model request")
    ask.add_argument("--live", action="store_true", help="optional network model (D04+)")
    ask.add_argument("--accept-cost", action="store_true")
    ask.add_argument("--model", help="explicit provider model ID")
    ask.add_argument("--budget", type=int, help="maximum transport attempts: 0–2")
    ev = sub.add_parser("evaluate", help="run frozen offline cases (D05)")
    ev.add_argument("--json", action="store_true")
    return root


def render(result, as_json):
    if as_json:
        print(json.dumps(result.to_dict(), ensure_ascii=False, allow_nan=False))
    else:
        print(f"[{result.mode}; {result.status}; verified=false; attempts={result.attempts}]")
        if result.status == "echo":
            print("No model called.")
        if result.error_code:
            print(result.error_code)
        print(safe_display(result.message))
        if result.usage is not None:
            print("Provider-reported usage (returned response): " + json.dumps(result.usage))
        elif result.mode == "live":
            print("Usage unknown.")
    return result.exit_code


def run():
    """Implementing run is the first day's CLI exercise."""
    if not 1 <= STAGE <= 5:
        return render(error("configuration"), "--json" in sys.argv)
    try:
        args = parser().parse_args()
    except UsageError:
        return render(error("invalid_command"), "--json" in sys.argv)
    if args.command == "evaluate":
        if STAGE < 5:
            return render(error("not_implemented"), args.json)
        from .evaluation import evaluate
        report = evaluate()
        if args.json:
            print(json.dumps(report, ensure_ascii=False, allow_nan=False))
        else:
            for case in report["cases"]:
                print(case["id"], "PASS" if case["passed"] else "FAIL")
            print(f'{report["passed"]}/{report["total"]} passed; fixture={report["fixture"]}; live=not_run')
        return 0 if report["ok"] else 1
    mode = "live" if args.live else "fixture"
    try:
        question = validate_question(args.question)
    except ValueError:
        return render(error("invalid_input", mode), args.json)
    if args.echo and args.live:
        return render(error("configuration", mode), args.json)
    if STAGE < 2 or args.echo:
        if args.live or args.accept_cost or args.model or args.budget is not None:
            return render(error("configuration", mode), args.json)
        return render(echo(question), args.json)

    from .models import FixtureModel, ModelFailure, key, load_fixture
    from .service import ask
    if args.live:
        if (STAGE < 4 or not args.accept_cost or not args.model or
                key(question) not in load_fixture()[1]):
            return render(error("configuration", mode), args.json)
        from .live import OpenAIResponsesModel
        try:
            model = OpenAIResponsesModel(os.environ.get("OPENAI_API_KEY"), args.model)
        except ModelFailure:
            return render(error("configuration", mode), args.json)
    else:
        if args.accept_cost or args.model:
            return render(error("configuration"), args.json)
        model = FixtureModel()
    if STAGE < 4 and args.budget is not None:
        return render(error("configuration", mode), args.json)
    budget = args.budget if args.budget is not None else (1 if args.live else 2)
    return render(ask(question, model, mode=mode, budget=budget), args.json)


def main():
    try:
        return run()
    except NotImplementedError:
        return render(error("not_implemented"), "--json" in sys.argv)
    except Exception:
        # CLI boundary: no raw secret-containing exceptions or stack traces.
        return render(error("model_error", "live" if "--live" in sys.argv else "fixture"),
                      "--json" in sys.argv)
