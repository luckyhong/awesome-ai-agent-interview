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
    raise NotImplementedError("TODO: load_documents")


def visible_documents(documents, identity):
    raise NotImplementedError("TODO: visible_documents")
