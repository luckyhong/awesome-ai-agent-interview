"""Tool calling: validate requests and authorization before side effects.

A small provider-neutral protocol, not a vendor SDK or a general JSON Schema
validator. The only side effect in the demo is appending to an in-memory list.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Call:
    id: str
    name: str
    args: object


def dispatch(calls, *, allowed, approvals, receipts, saved):
    """Return one result per call ID. Simulate positive integer order IDs.

    approvals maps each approved call ID to its exact (name, order_id);
    approvals and allowed are trusted app inputs, not model-supplied fields.
    IDs are unique within a batch; malformed envelopes are rejected as a batch.
    In-memory receipts only illustrate deduplication in this demo.
    """
    if any(not isinstance(c, Call) or not isinstance(c.id, str) or not c.id for c in calls):
        raise ValueError("each call needs a non-empty ID")
    if len({c.id for c in calls}) != len(calls):
        raise ValueError("duplicate ID in batch")
    results = []
    for call in calls:
        result = None
        if not isinstance(call.name, str) or call.name not in {"lookup_order", "save_note"}:
            result = {"error": "unknown_tool"}
        elif not isinstance(call.args, dict) or set(call.args) != {"order_id"} or type(call.args["order_id"]) is not int or call.args["order_id"] <= 0:
            result = {"error": "invalid_arguments"}
        elif call.name not in allowed:
            result = {"error": "forbidden"}
        else:
            key = (call.name, call.args["order_id"])
            if call.id in receipts:
                previous, response = receipts[call.id]
                result = dict(response) if previous == key else {"error": "id_conflict"}
            elif call.name == "save_note" and approvals.get(call.id) != key:
                result = {"error": "approval_required"}
            else:
                if call.name == "save_note":
                    saved.append(call.args["order_id"])
                    result = {"status": "saved"}
                else:
                    result = {"status": "found", "order_id": call.args["order_id"]}
                receipts[call.id] = (key, dict(result))
        results.append({"call_id": call.id, **result})
    return results


if __name__ == "__main__":
    saved, receipts = [], {}
    calls = [Call("a", "lookup_order", {"order_id": 7}), Call("b", "save_note", {"order_id": 7})]
    print(dispatch(calls, allowed={"lookup_order", "save_note"}, approvals={}, receipts=receipts, saved=saved))
    print("writes:", saved)
    print(dispatch([calls[1]], allowed={"save_note"}, approvals={"b": ("save_note", 7)}, receipts=receipts, saved=saved))
    print("writes:", saved)
