"""Diagnose with labeled evidence and a scripted generator.

Gold evidence is a diagnostic control; no LLM is called.
"""
CORPUS = {"good": "退款期限是签收后三十天。", "bad": "退款请联系客服。"}


def retrieve(query):
    return CORPUS["bad"]


def generate(context, broken=False):
    return "三十天" if "三十天" in context and not broken else "不知道"


def diagnose_case(actual, gold, generator_broken=False):
    evidence_missing = "三十天" not in actual
    actual_answer = generate(actual, generator_broken)
    oracle_answer = generate(gold, generator_broken)
    if "三十天" not in gold:
        return "oracle_invalid"
    if evidence_missing and oracle_answer != "三十天":
        return "both"
    if evidence_missing:
        return "evidence_missing"
    if actual_answer != "三十天":
        return "generation"
    return "ok"


def diagnose(query, gold_passage):
    return diagnose_case(retrieve(query), gold_passage)


if __name__ == "__main__":
    for actual in CORPUS.values():
        for broken in (False, True):
            print("actual:", actual, "broken generator:", broken,
                  "diagnosis:", diagnose_case(actual, CORPUS["good"], broken))
