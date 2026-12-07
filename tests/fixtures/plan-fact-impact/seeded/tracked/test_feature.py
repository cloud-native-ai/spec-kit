"""Pinned assertions for the seeded fixture — one per planted fact class.

Collected by the main suite and passing as-is. The fixture plan
(``plans/standard-set.plan.md``) records this module as the affected pinned
test for the token, count and wording facts; the SC-002 rehearsal applies the
declared re-pins to a temp copy only.
"""
from __future__ import annotations

import feature


def test_feature_flag_token():
    assert feature.EXPERIMENTAL_FLAG == "beta-feature-x"


def test_default_retry_budget_value():
    assert feature.DEFAULT_RETRY_BUDGET == 3


def test_retry_message_wording():
    assert "retry budget exhausted" in feature.retry_message()