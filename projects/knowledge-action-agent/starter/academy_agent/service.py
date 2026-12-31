"""The application makes the Result; a provider can suggest only kind and text."""
from .contracts import Result, error, validate_question
from .models import RawReply, ModelFailure
from .stage import STAGE
import time


def _single(model, question, timeout):
    # TODO D02: call model once and map failures
    raise NotImplementedError('D02: call model once and map failures')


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
    # TODO D02-D04: implement the application result and extend the dispatch
    raise NotImplementedError('D02-D04: implement the application result and extend the dispatch')
