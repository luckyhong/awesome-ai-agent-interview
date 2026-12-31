"""D03: validate untrusted model output before making an application result."""
import json
from .contracts import MAX_TEXT, MAX_RESPONSE_BYTES
from .models import ModelFailure


def unique_object(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise ValueError("duplicate key")
        obj[name] = value
    return obj


def reject_constant(_):
    raise ValueError("nonfinite number")


def parse_reply(raw):
    try:
        if not isinstance(raw, str) or len(raw.encode("utf-8")) > MAX_RESPONSE_BYTES:
            raise ValueError
        obj = json.loads(raw, object_pairs_hook=unique_object,
                         parse_constant=reject_constant)
        if not isinstance(obj, dict) or set(obj) != {"kind", "text"}:
            raise ValueError
        kind, text = obj["kind"], obj["text"]
        if kind not in ("answer", "clarify", "abstain"):
            raise ValueError
        if not isinstance(text, str) or not text.strip() or len(text) > MAX_TEXT:
            raise ValueError
        text.encode("utf-8")  # rejects unpaired surrogate escapes
        return kind, text
    except (TypeError, ValueError, RecursionError, UnicodeError) as exc:
        raise ModelFailure("invalid_response") from exc
