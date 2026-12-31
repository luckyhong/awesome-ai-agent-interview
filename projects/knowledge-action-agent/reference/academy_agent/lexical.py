"""D08: small, transparent bilingual lexical baseline."""
import re
from .documents import visible_documents
from .chunks import chunk_documents
from .contracts import validate_question

# Latin words/numbers and adjacent Han characters. Not a production tokenizer.
PATTERN = re.compile(r"[a-z0-9]+|[\u3400-\u9fff]+")


def tokens(text):
    result = set()
    for word in PATTERN.findall(text.casefold()):
        if "\u3400" <= word[0] <= "\u9fff":
            result.update(word[i:i+2] for i in range(len(word)-1))
            if len(word) == 1:
                result.add(word)
        else:
            result.add(word)
    return result - {"a", "b", "the", "and", "is", "what", "for", "to", "in", "of", "how", "course", "课程"}


def candidates(documents, identity):
    return chunk_documents(visible_documents(documents, identity))


def lexical_search(documents, identity, query, k=3):
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("invalid k")
    terms = tokens(validate_question(query))
    hits = [(len(terms & tokens(c.text)), c) for c in candidates(documents, identity)]
    return tuple(sorted((hit for hit in hits if hit[0] > 0),
                        key=lambda hit: (-hit[0], hit[1].id))[:k])
