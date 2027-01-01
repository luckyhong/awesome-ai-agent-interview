"""D24: replay durable per-task event IDs; no model tokens or write effects."""
import json
import time

from .authorization import Refused
from .queue import _job


def read_events(store,actor,task,after):
    raise NotImplementedError("TODO: read_events")


def encode_event(row):
    return f'id: {row["seq"]}\nevent: state\ndata: {json.dumps(row,ensure_ascii=False,separators=(",",":"))}\n\n'


def stream(path,actor,task,after,initial,*,wait=2):
    raise NotImplementedError("TODO: stream")
    yield  # keep generator contract
