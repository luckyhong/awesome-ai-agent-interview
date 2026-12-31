"""D04: bounded transport attempts, not a guarantee of cost or completion."""
import math
from .models import ModelFailure, RawReply


def invoke(model, question, *, budget, timeout, wait):
    """Return (reply, failure code, attempt count).

    Only a positively identified rejected request with an allowed Retry-After
    may retry. The timeout is a per-transport I/O limit, not a wall-clock SLA.
    """
    # TODO D04: bounded attempts and explicit failure codes
    raise NotImplementedError('D04: bounded attempts and explicit failure codes')
