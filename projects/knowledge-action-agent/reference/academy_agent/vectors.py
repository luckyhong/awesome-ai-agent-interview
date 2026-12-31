"""D09: cosine over hand-authored vectors, never a real model embedding."""
import json
import hashlib
import re
import math
from pathlib import Path
from .lexical import candidates
from .documents import _object
from .contracts import validate_question

VECTOR_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week2_vectors.json"


def vector(value):
    if (not isinstance(value, list) or len(value) != 3 or
            any(type(n) not in {int, float} or abs(n) > 1 or not math.isfinite(n) for n in value)
            or not any(value)):
        raise ValueError("invalid fixed vector")
    return tuple(value)


def cosine(a, b):
    a, b = vector(list(a)), vector(list(b))
    return sum(x*y for x,y in zip(a,b)) / (math.hypot(*a) * math.hypot(*b))


def load_vectors(path=VECTOR_PATH):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_object)
    if (not isinstance(data, dict) or set(data) != {"schema", "corpus", "chunks", "queries"}
            or data["schema"] != "fixed-vectors-v1" or data["corpus"] != "week2-v0.2"
            or not isinstance(data["chunks"], dict) or not isinstance(data["queries"], dict)):
        raise ValueError("incompatible vector fixture")
    chunks = {}
    for key, row in data["chunks"].items():
        if (not isinstance(row, dict) or set(row) != {"vector", "text_sha256"}
                or not isinstance(row["text_sha256"], str)
                or not re.fullmatch(r"[0-9a-f]{64}", row["text_sha256"])):
            raise ValueError("invalid chunk vector record")
        chunks[key] = (vector(row["vector"]), row["text_sha256"])
    return chunks, {k:vector(v) for k,v in data["queries"].items()}


def vector_search(documents, identity, query, k=3, *, table=None):
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("invalid k")
    query = validate_question(query)
    chunks, queries = load_vectors() if table is None else table
    eligible = candidates(documents, identity)
    if query not in queries:
        return ()
    hits = []
    for c in eligible:
        if c.id in chunks:
            values, digest = chunks[c.id]
            if hashlib.sha256(c.text.encode("utf-8")).hexdigest() == digest:
                hits.append((cosine(queries[query], values), c))
    return tuple(sorted((hit for hit in hits if hit[0] > 0),
                        key=lambda hit: (-hit[0], hit[1].id))[:k])
