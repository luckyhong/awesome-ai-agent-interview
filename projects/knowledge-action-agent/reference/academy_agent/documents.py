"""D06: validate a versioned, synthetic local corpus before indexing."""
from dataclasses import dataclass
import json
from pathlib import Path
import re

CORPUS_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week2_documents.json"
IDENTITIES = frozenset({"alice", "bob"})
ID = re.compile(r"[a-z][a-z0-9-]{0,63}\Z")


@dataclass(frozen=True)
class Document:
    doc_id: str
    version: int
    active: bool
    visibility: str
    paragraphs: tuple[str, ...]


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def load_documents(path=CORPUS_PATH):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_object)
    if (not isinstance(data, dict) or set(data) != {"schema", "documents"}
            or data["schema"] != "week2-v0.2" or not isinstance(data["documents"], list)):
        raise ValueError("invalid corpus")
    documents, keys, active_ids = [], set(), set()
    for row in data["documents"]:
        if (not isinstance(row, dict) or set(row) !=
                {"doc_id", "version", "active", "visibility", "paragraphs"}):
            raise ValueError("invalid document fields")
        doc_id, version, active, visibility, paragraphs = (
            row[k] for k in ("doc_id", "version", "active", "visibility", "paragraphs"))
        if (not isinstance(doc_id, str) or not ID.fullmatch(doc_id)
                or type(version) is not int or version < 1 or type(active) is not bool
                or not isinstance(visibility, str) or visibility not in IDENTITIES | {"public"}
                or not isinstance(paragraphs, list) or not paragraphs
                or any(not isinstance(p, str) or not p.strip() or len(p) > 2000 for p in paragraphs)):
            raise ValueError("invalid document metadata or text")
        for paragraph in paragraphs:
            try:
                paragraph.encode("utf-8")
            except UnicodeError as exc:
                raise ValueError("invalid Unicode") from exc
        key = (doc_id, version)
        if key in keys or (active and doc_id in active_ids):
            raise ValueError("duplicate document/version or active version")
        keys.add(key)
        if active:
            active_ids.add(doc_id)
        documents.append(Document(doc_id, version, active, visibility, tuple(paragraphs)))
    return tuple(documents)


def visible_documents(documents, identity):
    """Identity is supplied by the application, not inferred from questions."""
    if not isinstance(identity, str) or identity not in IDENTITIES:
        raise ValueError("unknown fixture identity")
    return tuple(d for d in documents if d.active and d.visibility in {"public", identity})
