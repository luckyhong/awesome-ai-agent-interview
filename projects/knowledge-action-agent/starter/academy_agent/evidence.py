"""D10: scope the teaching answer to a verbatim, complete policy passage."""
import re
from .documents import visible_documents
from .lexical import lexical_search
from .contracts import validate_question

COURSE = re.compile(r"(?:course\s+|课程\s*)([a-z])(?![a-z0-9])", re.I)
POLICY = re.compile(r"certificate|credential|证书|结业凭证", re.I)
# Deliberately narrow grammar, not a general intent classifier.
RULE = re.compile(r"(?:what (?:is|are) (?:the )?)?course\s+[a-z]\s+certificate\s+rules?[?？]?|"
                  r"课程\s*[a-z]\s*(?:的)?证书规则(?:是什么)?[?？]?", re.I)


def answer(documents, identity, question):
    raise NotImplementedError("TODO: answer")
