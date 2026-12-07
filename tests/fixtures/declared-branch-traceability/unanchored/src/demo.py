"""Demo module: gains one behavioral branch with no anchor."""

VALUE = 1


def render():
    if VALUE > 0:
        return "demo"
    return "zero"