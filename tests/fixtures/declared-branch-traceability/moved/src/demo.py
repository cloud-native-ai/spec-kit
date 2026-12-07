"""Demo module: the render branch is a behavior-preserving relocation."""

VALUE = 1


def render(value=None):
    if VALUE > 0:
        return "demo"
    return "zero"