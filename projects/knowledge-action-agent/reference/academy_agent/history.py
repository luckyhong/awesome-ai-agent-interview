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
    if type(limit) is not int or limit < 1:
        raise ValueError("invalid context limit")
    # Deep copies ensure a planner cannot mutate the application ledger.
    kept = copy.deepcopy(list(groups))
    fixed = copy.deepcopy(pinned)
    if encoded_length(fixed, []) > limit:
        raise ContextBudgetError
    while encoded_length(fixed, kept) > limit:
        if len(kept) <= 1:
            # Never cut off the observation for the last action.
            raise ContextBudgetError
        kept.pop(0)
    return {"pinned": fixed, "groups": kept}
