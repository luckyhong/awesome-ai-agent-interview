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
    question = validate_question(question)
    visible = visible_documents(documents, identity)
    scopes = {m.lower() for m in COURSE.findall(question)}
    base = {"mode": "extractive_fixture", "verified": False, "attempts": 0, "citations": []}
    # This narrow task only quotes course policy, not individual eligibility.
    if not POLICY.search(question) or re.search(r"alice|bob|eligible|资格|我能|是否|能否|能拿|can i|\bmy\b", question, re.I):
        return dict(base, status="abstain", message="No supported policy question.")
    if len(scopes) != 1:
        return dict(base, status="clarify", message="Specify one course.")
    if not RULE.fullmatch(question.strip()):
        return dict(base, status="abstain", message="Only certificate rule lookup is supported.")
    expected = f"course-{next(iter(scopes))}-policy"
    # Search already authorized active data; scope before selecting evidence.
    scoped = tuple(doc for doc in visible if doc.doc_id == expected and doc.visibility == "public")
    hits = lexical_search(scoped, identity, question, k=10)
    # The teaching policy is one complete paragraph. A partial match cannot
    # establish the conjunction of all requirements. Longer policies abstain.
    if len(scoped) == 1 and len(scoped[0].paragraphs) == 1:
        for _, chunk in hits:
            paragraph = scoped[0].paragraphs[0]
            if chunk.start == 0 and chunk.end == len(paragraph) and chunk.text == paragraph:
                return dict(base, status="answer", message=chunk.text, citations=[{
                    "doc_id": chunk.doc_id, "version": chunk.version, "paragraph": chunk.paragraph,
                    "start": chunk.start, "end": chunk.end, "chunk_id": chunk.id}])
    return dict(base, status="abstain", message="No complete current policy evidence.")
