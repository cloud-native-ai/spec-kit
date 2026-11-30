"""Demo module: gains one behavioral branch; the run ledger anchors it."""

VALUE = 1


def render():
    if VALUE > 0:
        return "demo"
    return "zero"