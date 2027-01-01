"""D26 exercise: validate and authorize at the application boundary."""
from .tools import TOOL_NAMES

SCHEMA = {"type": "object", "properties": {"course": {"type": "string", "enum": ["A", "B"]}},
          "required": ["course"], "additionalProperties": False}


class ReadBoundary:
    def __init__(self, path, actor):
        raise NotImplementedError("D26: bind the trusted identity")

    def call(self, name, args):
        raise NotImplementedError("D26: validate, authorize and dispatch")
