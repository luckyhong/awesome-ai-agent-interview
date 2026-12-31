"""D02 only: simple decoder before the stricter D03 exercise."""
import json
from .contracts import MAX_TEXT
from .models import ModelFailure


def parse_preview(raw):
    """Basic shape checks. D03 replaces this, including duplicate-key detection."""
    try:
        obj = json.loads(raw)
        if (not isinstance(obj, dict) or obj.get("kind") not in
                ("answer", "clarify", "abstain") or
                not isinstance(obj.get("text"), str) or
                not obj["text"].strip() or len(obj["text"]) > MAX_TEXT):
            raise ValueError
        obj["text"].encode("utf-8")
        return obj["kind"], obj["text"]
    except (TypeError, ValueError, RecursionError, UnicodeError) as exc:
        raise ModelFailure("invalid_response") from exc
