"""Seeded fixture module for the Feature 117 fact-impact-sweep rehearsal.

One planted token, one planted count and one planted wording; the paired
``test_feature.py`` pins each one with at least one assertion.
"""

EXPERIMENTAL_FLAG = "beta-feature-x"
DEFAULT_RETRY_BUDGET = 3
RETRY_MESSAGE = "retry budget exhausted after three attempts"


def retry_message():
    return RETRY_MESSAGE