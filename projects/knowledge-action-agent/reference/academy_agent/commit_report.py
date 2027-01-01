"""D19: one local effect and receipt in the same transaction."""
from .authorization import Refused, task_id
from .approval import check_digest, clock_seconds, now_seconds, preview, canonical
from .tools import ToolSession


def receipt(store, actor, course, task, digest):
    task_id(task)
    check_digest(digest)
    store.grant_check(actor, actor.identity, course)
    row = store.db.execute(
        """SELECT r.digest, i.course FROM receipts r JOIN intents i
           ON r.owner=i.owner AND r.task=i.task WHERE r.owner=? AND r.task=?""",
        (actor.identity,task)).fetchone()
    if not row or row["course"] != course:
        raise Refused("denied")
    if row["digest"] != digest:
        raise Refused("conflict")
    return {"status":"committed","task":task,"digest":digest}


def execute(store, actor, course, task, digest, *, clock=clock_seconds,
            session_factory=ToolSession, before_commit=None, after_commit=None):
    task_id(task)
    check_digest(digest)
    with store.transaction():
        store.grant_check(actor, actor.identity, course)
        intent = store.db.execute("SELECT * FROM intents WHERE owner=? AND task=?",
                                  (actor.identity,task)).fetchone()
        if not intent:
            raise Refused("denied")
        if intent["course"] != course or intent["digest"] != digest:
            raise Refused("conflict")
        if intent["state"] == "committed":
            # Reading an existing receipt is not a new execution; approval
            # expiry does not erase history. Current access still required.
            return receipt(store, actor, course, task, digest)
        if intent["state"] != "approved":
            raise Refused("not_approved")
        if now_seconds(clock) >= intent["expires"]:
            raise Refused("expired")
        current = preview(store,actor,course,task,session_factory=session_factory)
        if current["digest"] != digest or canonical(current["payload"]) != intent["payload"]:
            raise Refused("preview_changed")
        store.db.execute("INSERT INTO reports VALUES (?,?,?,?,?)",
                         (actor.identity,task,course,digest,intent["payload"]))
        store.db.execute("INSERT INTO receipts VALUES (?,?,?)",(actor.identity,task,digest))
        store.db.execute("UPDATE intents SET state='committed' WHERE owner=? AND task=?",
                         (actor.identity,task))
        if before_commit is not None:
            before_commit()
    if after_commit is not None:
        after_commit()
    return {"status":"committed","task":task,"digest":digest}
