"""D08: small, transparent bilingual lexical baseline."""
import re
from .documents import visible_documents
from .chunks import chunk_documents
from .contracts import validate_question

# Latin words/numbers and adjacent Han characters. Not a production tokenizer.
PATTERN = re.compile(r"[a-z0-9]+|[\u3400-\u9fff]+")


def tokens(text):
    raise NotImplementedError("TODO: tokens")


def candidates(documents, identity):
    return chunk_documents(visible_documents(documents, identity))


def lexical_search(documents, identity, query, k=3):
    raise NotImplementedError("TODO: lexical_search")
