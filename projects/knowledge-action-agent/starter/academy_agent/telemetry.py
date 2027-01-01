"""D27: implement a bounded trace without recording raw inputs or secrets."""
from contextlib import contextmanager


class Trace:
    def __init__(self):
        raise NotImplementedError("D27: create correlation ID and bounded span buffer")

    @contextmanager
    def span(self, operation):
        raise NotImplementedError("D27: measure elapsed time; record controlled result even on failure")
        yield

    def export(self):
        raise NotImplementedError("D27: export only fixed fields")
