"""D27: bounded, in-memory trace of measured local operations, no secret fields."""
from contextlib import contextmanager
import time
import uuid

STEPS = frozenset({"fixture_case", "eligibility", "preview", "decision", "enqueue",
                   "worker", "events", "receipt", "restart", "denied"})


class Trace:
    def __init__(self):
        self.trace_id = uuid.uuid4().hex
        self.spans = []

    @contextmanager
    def span(self, operation):
        if operation not in STEPS or len(self.spans) >= 32:
            raise ValueError("unsupported trace operation or budget")
        start = time.perf_counter_ns()
        seq = len(self.spans) + 1
        record = {}
        self.spans.append(None)
        try:
            yield record
        except BaseException:
            record["result"] = "error"
            raise
        finally:
            # No payload, arbitrary exception string, headers, user/task IDs or
            # provider tokens. Permit only known labels on the exported record.
            result = record.get("result", "ok")
            self.spans[seq-1] = {"seq":seq,"operation":operation,
                                 "result":result if result in ("ok","refused","error") else "error",
                                 "elapsed_ms":round((time.perf_counter_ns()-start)/1e6, 3)}

    def export(self):
        return {"trace_id": self.trace_id, "mode": "local_fixture",
                "model_tokens": None, "provider_cost": None,
                "spans": [dict(row) for row in self.spans if row is not None]}
