"""D18: read-only preview; explicit approval of an exact, current snapshot."""
import hashlib
import json
import re
import time

from .authorization import Refused, task_id
from .agent_loop import run_agent
from .tools import ToolSession

TTL = 300  # fixture seconds


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",",":"), allow_nan=False)


def digest_for(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def check_digest(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise Refused("invalid_digest")


def now_seconds(clock):
    value = clock()
    if type(value) is not int or not 0 <= value < 2**63 - TTL:
        raise Refused("invalid_clock")
    return value


def clock_seconds():
    return int(time.time())


def preview(store, actor, course, task, *, session_factory=ToolSession):
    raise NotImplementedError("TODO: preview")


def decide(store, actor, course, task, digest, decision, *, clock=clock_seconds,
           session_factory=ToolSession):
    # Called only by the application's user-facing confirmation path.
    # No model tool exposes this method or accepts a confirmed=true field.
    raise NotImplementedError("TODO: decide")
