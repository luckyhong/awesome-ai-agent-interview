"""Fixed document table. len() reports characters, not model tokens."""
DOCS = {
    "退款": "退款期限是三十天。" * 8,
    "物流": "包裹从杭州发出。" * 8,
    "发票": "发票在订单页下载。" * 8,
}


def stuff_all():
    return "".join(DOCS.values())


def just_in_time(topics):
    requested = list(dict.fromkeys(topics))
    present = {topic: DOCS[topic] for topic in requested if topic in DOCS}
    missing = [topic for topic in requested if topic not in DOCS]
    return {"text": "".join(present.values()), "found": list(present),
            "missing": missing, "complete": bool(requested) and not missing}


if __name__ == "__main__":
    print("全量字符数:", len(stuff_all()))
    for topics in (["退款"], ["退款", "物流"], ["退款", "考试"], []):
        r = just_in_time(topics)
        print(topics, len(r["text"]), r["found"], r["missing"], r["complete"])
