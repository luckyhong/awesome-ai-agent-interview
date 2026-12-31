"""In-process gateway quota exercise. No model, network or durable state."""
from threading import Lock


class Ledger:
    def __init__(self, limits):
        self.limits = dict(limits)
        if any(type(v) is not int or v < 0 for v in self.limits.values()):
            raise ValueError("nonnegative integer limits required")
        self.records = {}
        self.lock = Lock()

    def used(self, tenant):
        with self.lock:
            return self._used(tenant)

    def _used(self, tenant):
        return sum(r[1] for (t, _), r in self.records.items() if t == tenant)

    def reserve(self, tenant, request, estimate):
        if type(estimate) is not int or estimate <= 0:
            raise ValueError("positive integer estimate required")
        key = tenant, request
        with self.lock:
            if key in self.records:
                # Never grants a second execution on retry; caller should inspect.
                return False
            if tenant not in self.limits or self._used(tenant) + estimate > self.limits[tenant]:
                return False
            self.records[key] = ("reserved", estimate)
            return True

    def settle(self, tenant, request, actual):
        """An unknown actual amount leaves the reservation in place."""
        key = tenant, request
        if actual is not None and (type(actual) is not int or actual < 0):
            raise ValueError("nonnegative integer usage required")
        with self.lock:
            state, amount = self.records[key]
            if state == "settled":
                if actual != amount:
                    raise ValueError("conflicting receipt")
                return
            if actual is None:
                self.records[key] = ("unknown", amount)
            else:
                self.records[key] = ("settled", actual)


if __name__ == "__main__":
    ledger = Ledger({"a": 1000, "b": 1000})
    print(ledger.reserve("a", "first", 700), ledger.reserve("a", "second", 700))
    ledger.settle("a", "first", 500)
    print("remaining", 1000 - ledger.used("a"))
