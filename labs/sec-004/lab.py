"""Fictional review marker; not a real moderation detector.

Each iterable item is one review unit composed of streaming chunks. The unit
is joined and checked before any of its text is released. Markers across
different review units remain outside this toy's coverage.
"""
MARKER = "BLOCK_FIXTURE"


def release_units(units):
    released = []
    for chunks in units:
        unit = "".join(chunks)
        if MARKER in unit:
            return "".join(released), "blocked"
        released.append(unit)
    return "".join(released), "ok"


if __name__ == "__main__":
    print(release_units([["Normal", " content."]]))
    print(release_units([["Safe. "], ["BLOCK_", "FIXTURE"]]))
