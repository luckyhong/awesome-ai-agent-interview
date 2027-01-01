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
    task_id(task)
    store.grant_check(actor, actor.identity, course)
    result = run_agent(f"Can I get the Course {course} certificate?", session_factory(actor.identity))
    if result["status"] != "answer":
        raise Refused("evidence_missing")
    payload = {"schema":"learning-report-v1", "action":"save_report", "owner":actor.identity,
               "task":task, "course":course, "eligible":result["eligible"], "facts":result["facts"]}
    return {"payload":payload, "digest":digest_for(payload)}


def decide(store, actor, course, task, digest, decision, *, clock=clock_seconds,
           session_factory=ToolSession):
    # Called only by the application's user-facing confirmation path.
    # No model tool exposes this method or accepts a confirmed=true field.
    task_id(task)
    check_digest(digest)
    if decision not in ("approve", "cancel"):
        raise Refused("invalid_decision")
    with store.transaction():
        store.grant_check(actor, actor.identity, course)
        existing = store.db.execute("SELECT * FROM intents WHERE owner=? AND task=?",
                                    (actor.identity, task)).fetchone()
        if existing:
            if existing["course"] != course or existing["digest"] != digest:
                raise Refused("conflict")
            if existing["state"] == "committed":
                raise Refused("already_committed")
            if decision == "cancel":
                store.db.execute("UPDATE intents SET state='cancelled' WHERE owner=? AND task=?",
                                 (actor.identity, task))
                return {"status":"cancelled"}
            # A replay can never refresh an approval or undo cancellation.
            raise Refused("already_decided")
        current = preview(store, actor, course, task, session_factory=session_factory)
        if current["digest"] != digest:
            raise Refused("preview_changed")
        state = "approved" if decision == "approve" else "cancelled"
        expires = now_seconds(clock) + TTL
        store.db.execute("INSERT INTO intents VALUES (?,?,?,?,?,?,?)",
                         (actor.identity,task,course,digest,canonical(current["payload"]),expires,state))
        return {"status":state, "expires":expires}
