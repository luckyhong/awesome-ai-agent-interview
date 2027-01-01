"""Separate offline retrieval entry point; week-one ask/evaluate stay unchanged."""
import argparse
import json
import sys
from .stage import STAGE
from .contracts import validate_question


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("documents")
    sub.add_parser("chunks")
    search = sub.add_parser("search")
    search.add_argument("query")
    search.add_argument("--method", choices=("lexical", "fixed-vector"), default="lexical")
    search.add_argument("--k", type=int, default=3)
    ask = sub.add_parser("answer")
    ask.add_argument("query")
    ev = sub.add_parser("evaluate")
    ev.add_argument("--k", type=int, default=1)
    args = parser.parse_args()
    minimum = {"documents":6,"chunks":7,"search":8,"answer":10,"evaluate":10}[args.command]
    if args.command == "search" and args.method == "fixed-vector":
        minimum = 9
    if not minimum <= STAGE <= 30:
        return {"error":"finish_required_stage"}, 1
    from .documents import load_documents, visible_documents
    documents = load_documents()
    # No CLI identity flag: a fixed, trusted teaching context, NOT login.
    identity = "alice"
    if args.command == "documents":
        return [{"doc_id":d.doc_id,"version":d.version} for d in visible_documents(documents,identity)], 0
    if args.command == "chunks":
        from .chunks import chunk_documents
        return [{"id":c.id,"text":c.text} for c in chunk_documents(visible_documents(documents,identity))], 0
    if args.command == "search":
        from .lexical import lexical_search
        if args.method == "fixed-vector":
            from .vectors import vector_search
            search = vector_search
        else:
            search = lexical_search
        hits = search(documents,identity,validate_question(args.query),args.k)
        return {"method":args.method,"hits":[{"id":c.id,"score":score,"text":c.text} for score,c in hits]}, 0
    if args.command == "answer":
        from .evidence import answer
        return answer(documents,identity,args.query), 0
    from .retrieval_eval import evaluate_retrieval
    report = evaluate_retrieval(k=args.k)
    return report, 0 if report["ok"] else 1


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        result, code = run()
    except (ValueError, OSError, KeyError, TypeError):
        result, code = {"error":"invalid_input_or_fixture"}, 2
    except NotImplementedError:
        result, code = {"error":"finish_required_stage"}, 1
    print(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
