"""D26: transport-independent, read-only contract bound to a trusted actor."""
import sqlite3
from .authorization import Actor, Refused
from .storage import Store
from .tools import ToolSession, TOOL_NAMES, validate_tool, tool_error

SCHEMA = {"type": "object", "properties": {"course": {"type": "string", "enum": ["A", "B"]}},
          "required": ["course"], "additionalProperties": False}


class ReadBoundary:
    def __init__(self, path, actor):
        if not isinstance(actor, Actor):
            raise Refused("denied")
        self.path, self.actor = path, actor
        self.session = ToolSession(actor.identity)

    def call(self, name, args):
        code = validate_tool(name, args)
        if code:
            return tool_error(code)
        try:
            with Store(self.path) as store, store.transaction():
                store.grant_check(self.actor, self.actor.identity, args["course"])
                return self.session.execute(name, args)
        except Refused:
            return tool_error("denied")
        except sqlite3.Error:
            return tool_error("tool_failure")
