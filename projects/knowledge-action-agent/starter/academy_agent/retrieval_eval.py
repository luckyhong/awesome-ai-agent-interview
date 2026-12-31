"""D10: same frozen queries, explicit Recall@k denominator and answer gates."""
import json
from pathlib import Path
from .documents import load_documents, _object
from .lexical import candidates, lexical_search
from .vectors import vector_search
from .evidence import answer

EVAL_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "week2_eval.json"


def evaluate_retrieval(data=None, k=1):
    raise NotImplementedError("TODO: evaluate_retrieval")
