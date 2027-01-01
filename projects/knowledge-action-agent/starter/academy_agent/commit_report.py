"""D19: one local effect and receipt in the same transaction."""
from .authorization import Refused, task_id
from .approval import check_digest, clock_seconds, now_seconds, preview, canonical
from .tools import ToolSession


def receipt(store, actor, course, task, digest):
    raise NotImplementedError("TODO: receipt")


def execute(store, actor, course, task, digest, *, clock=clock_seconds,
            session_factory=ToolSession, before_commit=None, after_commit=None):
    raise NotImplementedError("TODO: execute")
