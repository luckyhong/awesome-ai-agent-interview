"""D24: replay durable per-task event IDs; no model tokens or write effects."""
import json
import time

from .authorization import Refused
from .queue import _job


def read_events(store,actor,task,after):
    if type(after) is not int or not 0<=after<=2**63-1:
        raise Refused("invalid_cursor")
    with store.transaction():
        row=_job(store,actor,task)
        last=store.db.execute("SELECT coalesce(max(seq),0) FROM job_events WHERE owner=? AND task=?",
                              (actor.identity,task)).fetchone()[0]
        if after>last:
            raise Refused("invalid_cursor")
        events=[dict(r) for r in store.db.execute(
            """SELECT seq,state,reason FROM job_events
               WHERE owner=? AND task=? AND seq>? ORDER BY seq""",(actor.identity,task,after))]
        return events,row["state"] in ("succeeded","failed","cancelled")


def encode_event(row):
    return f'id: {row["seq"]}\nevent: state\ndata: {json.dumps(row,ensure_ascii=False,separators=(",",":"))}\n\n'


def stream(path,actor,task,after,initial,*,wait=2):
    from .storage import Store
    rows,terminal=initial
    deadline=time.monotonic()+wait
    while True:
        for row in rows:
            yield encode_event(row)
            after=row["seq"]
        if terminal or time.monotonic()>=deadline:
            return
        time.sleep(.10)
        with Store(path) as store:
            try:
                rows,terminal=read_events(store,actor,task,after)
            except Refused:
                # Headers are already sent. Close; a reconnect receives the
                # proper 404/401. Never fabricate a successful terminal event.
                return
