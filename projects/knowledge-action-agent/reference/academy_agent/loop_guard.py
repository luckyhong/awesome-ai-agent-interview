"""D15: separate repeated observation from the ordinary budget bound."""


def stalled(groups):
    # One read and one identical reread are allowed. Only three consecutive
    # identical successful call/result groups signal no observed progress.
    if len(groups) < 3:
        return False
    a, b, c = groups[-3:]
    return c["result"]["status"] == "ok" and a == b == c
