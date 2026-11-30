"""Demo module: gains one behavioral branch that cites an id this feature never defines."""

VALUE = 1


def render():
    if VALUE > 0:
        return "demo"
    return "zero"