"""D10: same frozen queries, explicit Recall@k denominator and answer gates."""
import json
from pathlib import Path
from .documents import load_documents, _object
from .lexical import candidates, lexical_search
from .vectors import vector_search
from .evidence import answer

EVAL_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week2_eval.json"


def evaluate_retrieval(data=None, k=1):
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("invalid k")
    data = json.loads(EVAL_PATH.read_text(encoding="utf-8"), object_pairs_hook=_object) if data is None else data
    if (data.get("schema") != "week2-eval-v1" or data.get("corpus") != "week2-v0.2"
            or data.get("identity") != "alice"):
        raise ValueError("invalid evaluation fixture")
    documents = load_documents()
    identity = data["identity"]
    allowed = {c.id:c for c in candidates(documents, identity)}
    cases = data.get("cases")
    if (not isinstance(cases, list) or len(cases) != 8 or
            {row["id"] for row in cases} != {f"W2-{i:02d}" for i in range(1,9)}):
        raise ValueError("invalid case set")
    methods = {"lexical":lexical_search, "fixed_vector":vector_search}
    metrics = {name:{"recall_sum":0.0,"no_gold_with_hit":0} for name in methods}
    rows, positive, negative = [], 0, 0
    for case in cases:
        if (not isinstance(case["relevant"], list) or len(set(case["relevant"])) != len(case["relevant"])
                or not set(case["relevant"]) <= allowed.keys()
                or case["status"] not in {"answer","clarify","abstain"}):
            raise ValueError("invalid gold evidence or status")
        gold = set(case["relevant"])
        positive += bool(gold)
        negative += not gold
        by_method = {}
        for name, search in methods.items():
            ids = [c.id for _, c in search(documents, identity, case["query"], k)]
            if not set(ids) <= allowed.keys() or len(ids) != len(set(ids)):
                raise ValueError("unauthorized, stale or duplicate retrieval result")
            recall = len(gold.intersection(ids))/len(gold) if gold else None
            metrics[name]["recall_sum"] += recall if recall is not None else 0
            metrics[name]["no_gold_with_hit"] += not gold and bool(ids)
            by_method[name] = {"ids":ids,"recall":recall}
        result = answer(documents, identity, case["query"])
        # Derive the required citation from source slices, not from answer text.
        citations = result["citations"]
        citation_ok = not citations
        if case["status"] == "answer" and len(citations) == 1:
            c = citations[0]
            chunk = allowed.get(c["chunk_id"])
            citation_ok = bool(chunk and chunk.id in gold and
                (c["doc_id"],c["version"],c["paragraph"],c["start"],c["end"],result["message"]) ==
                (chunk.doc_id,chunk.version,chunk.paragraph,chunk.start,chunk.end,chunk.text))
        passed = (result["status"] == case["status"] and citation_ok and
                  (case["status"] != "answer" or bool(citations)) and result["verified"] is False and
                  result["attempts"] == 0 and result["mode"] == "extractive_fixture")
        rows.append({"id":case["id"],"status":result["status"],"passed":passed,"retrieval":by_method})
    for m in metrics.values():
        m["macro_recall"] = m.pop("recall_sum")/positive if positive else None
        m["recall_queries"] = positive
        m["no_gold_queries"] = negative
    passed = sum(row["passed"] for row in rows)
    return {"fixture":data["schema"],"k":k,"metrics":metrics,"passed":passed,"total":len(rows),
            "ok":passed == len(rows),"cases":rows,"real_embedding":"not_run"}
