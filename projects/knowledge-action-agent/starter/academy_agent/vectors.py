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
    raise NotImplementedError("TODO: vector")


def cosine(a, b):
    raise NotImplementedError("TODO: cosine")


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
    raise NotImplementedError("TODO: vector_search")
