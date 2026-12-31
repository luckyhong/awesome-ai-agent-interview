"""The application makes the Result; a provider can suggest only kind and text."""
from .contracts import Result, error, validate_question
from .models import RawReply, ModelFailure
from .stage import STAGE
import time


def _single(model, question, timeout):
    try:
        reply = model.complete(question, timeout)
        return (reply, None, 1) if isinstance(reply, RawReply) else (None, "invalid_response", 1)
    except ModelFailure as exc:
        return None, exc.code, 1
    except Exception:
        return None, "model_error", 1


def trusted_usage(usage, mode):
    if mode != "live" or not isinstance(usage, dict):
        return None
    keys = ("input_tokens", "output_tokens", "total_tokens")
    if not all(type(usage.get(k)) is int and usage[k] >= 0 for k in keys):
        return None
    if usage["total_tokens"] != usage["input_tokens"] + usage["output_tokens"]:
        return None
    return {k: usage[k] for k in keys}


def ask(question, model, *, mode="fixture", budget=2, timeout=10.0, wait=time.sleep):
    if mode not in ("fixture", "live"):
        return error("configuration")
    try:
        question = validate_question(question)
    except ValueError:
        return error("invalid_input", mode)
    if STAGE >= 4:
        from .retry import invoke
        reply, failure, attempts = invoke(model, question, budget=budget, timeout=timeout, wait=wait)
    else:
        reply, failure, attempts = _single(model, question, timeout)
    if failure is not None:
        return error(failure, mode, attempts)
    try:
        if STAGE >= 3:
            from .validation import parse_reply
            kind, text = parse_reply(reply.text)
        else:
            from .preview import parse_preview
            kind, text = parse_preview(reply.text)
    except ModelFailure as exc:
        return error(exc.code, mode, attempts, trusted_usage(reply.usage, mode))
    return Result(kind, text, mode, False, attempts, None, trusted_usage(reply.usage, mode))
