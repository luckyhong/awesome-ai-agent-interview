"""Tiny offline retrieval exercise: a match is not evidence of answerability.

Baseline: character overlap. Revised gate: a small, explicit bilingual
intent/answerability fixture. It deliberately abstains on out-of-scope wording.
No embeddings, vector database or model call are used.
"""
from collections import Counter
import re


DOCS = {
    "policy": "退款期限是签收后三十天，吊牌要在。",
    "food": "食堂今天供应红烧肉。",
    "ship": "包裹从杭州仓发出。",
}
DOCS_EN = {
    "policy": "The refund window is 30 days from receipt; tags must remain attached.",
    "food": "The cafeteria is serving braised pork today.",
    "ship": "The package ships from the Hangzhou warehouse.",
}
ALIASES = {
    "policy": ("退款期限", "退款期限多久", "签收后多久能退", "退款条件", "refund window", "refund deadline", "refund conditions"),
    "food": ("食堂今天吃什么", "今天食堂供应什么", "cafeteria menu", "what is for lunch"),
    "ship": ("包裹从哪发出", "发货仓库", "where does the package ship from", "shipping warehouse"),
}


def score(query, text):
    q = Counter(query)
    d = Counter(text)
    return sum(min(q[t], d[t]) for t in q)


def retrieve(query, k=1):
    ranked = sorted(DOCS.items(), key=lambda item: score(query, item[1]), reverse=True)
    return ranked[:k]


def baseline_answer(query):
    hits = retrieve(query, k=1)
    if not hits or score(query, hits[0][1]) == 0:
        return "资料里没找到"
    return f"根据 {hits[0][0]}：{hits[0][1]}"


def normalize(query):
    return re.sub(r"[?!？！，。,.]", "", query.strip().casefold()).strip()


def answer(query):
    """Conservative closed-set fixture: abstain unless an intent is supported."""
    q = normalize(query)
    en = q.isascii() and bool(q)
    matches = [doc for doc, aliases in ALIASES.items() if q in aliases]
    if len(matches) != 1:
        return "No supporting evidence found" if en else "资料里没找到"
    doc = matches[0]
    return f"Source {doc}: {DOCS_EN[doc]}" if en else f"根据 {doc}：{DOCS[doc]}"


if __name__ == "__main__":
    for q in ("退款期限", "明天天气", "退款手续费是多少", "refund window", "refund fee"):
        print(q)
        print("  baseline:", baseline_answer(q))
        print("  guarded: ", answer(q))
