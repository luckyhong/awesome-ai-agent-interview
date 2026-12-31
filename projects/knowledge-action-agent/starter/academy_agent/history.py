"""D14: retain trusted context and complete consecutive call/result groups."""
import copy
import json


class ContextBudgetError(Exception):
    pass


def encoded_length(pinned, groups):
    # Teaching budget: Unicode characters of compact JSON, not model tokens.
    return len(json.dumps({"pinned": pinned, "groups": groups}, ensure_ascii=False,
                          allow_nan=False, separators=(",", ":")))


def build_context(pinned, groups, limit):
    raise NotImplementedError("TODO: build_context")
