"""Synthetic trace metadata with concurrent spans. No actual model or OTel."""
SAFE_FIELDS = ("id", "parent", "kind", "start", "end", "status", "version")
SPAN_FIXTURE = [
    {"id": "t", "parent": None, "kind": "task", "start": 0, "end": 100,
     "status": "failed", "version": "v1", "raw": "PRIVATE_FIXTURE"},
    {"id": "a", "parent": "t", "kind": "retrieval", "start": 5, "end": 75,
     "status": "ok", "version": "idx1", "raw": "PRIVATE_FIXTURE"},
    {"id": "b", "parent": "t", "kind": "retrieval", "start": 10, "end": 75,
     "status": "ok", "version": "idx1"},
]


def export(spans):
    sanitized = []
    ids = {span["id"] for span in spans}
    if len(ids) != len(spans):
        raise ValueError("duplicate span ID")
    for span in spans:
        if any(key not in span for key in SAFE_FIELDS):
            raise ValueError("missing required metadata")
        if span["parent"] is not None and span["parent"] not in ids:
            raise ValueError("missing parent")
        if span["end"] < span["start"]:
            raise ValueError("invalid duration")
        sanitized.append({key: span[key] for key in SAFE_FIELDS})
    return sanitized


def report(spans):
    clean = export(spans)
    roots = [x for x in clean if x["parent"] is None]
    if len(roots) != 1:
        raise ValueError("expected one task root")
    root = roots[0]
    return {"root_duration": root["end"]-root["start"], "outcome": root["status"],
            "child_duration_sum": sum(s["end"]-s["start"] for s in clean if s["parent"] == root["id"])}


if __name__ == "__main__":
    print(report(SPAN_FIXTURE))
    print(export(SPAN_FIXTURE))
