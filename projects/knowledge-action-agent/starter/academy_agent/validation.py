"""D03: validate untrusted model output before making an application result."""
import json
from .contracts import MAX_TEXT, MAX_RESPONSE_BYTES
from .models import ModelFailure


def unique_object(pairs):
    # TODO D03: detect duplicate keys
    raise NotImplementedError('D03: detect duplicate keys')


def reject_constant(_):
    raise ValueError("nonfinite number")


def parse_reply(raw):
    # TODO D03: strict response validation
    raise NotImplementedError('D03: strict response validation')
