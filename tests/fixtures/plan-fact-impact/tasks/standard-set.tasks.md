# Tasks: Fixture Feature 900 (standard set)

**Requirement ID**: 900
**Requirement Key**: `900-fixture-feature`
**Input**: Design documents from `.specify/specs/900-fixture-feature/`

Fixture tasks shape for the Feature 117 judgment helpers: a complete
plan-derived coverage map over the standard-set plan. It is test data.

## Phase 1: Fixture Tasks

- [X] T901 Execute the token re-pin in `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py`
- [X] T902 Execute the count re-pin in `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py`
- [X] T903 Execute the wording re-pin in `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py`
- [X] T904 Produce `.specify/specs/900-fixture-feature/requirements.md`
- [X] T905 Produce `.specify/specs/900-fixture-feature/plan.md`
- [X] T906 Produce `.specify/specs/900-fixture-feature/quickstart.md`
- [X] T907 Update `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py`
- [X] T908 Update `.specify/features.md`
- [X] T909 Update `.specify/features/900-fixture-feature.md`

## Plan-Derived Coverage

*Every affected pinned test and every expected-artifact-set member maps to at
least one owning task row.*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | affected-pinned-test | `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_feature_flag_token` | execute re-pin | T901 | token assertion |
| 2 | affected-pinned-test | `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_default_retry_budget_value` | execute re-pin | T902 | count assertion |
| 3 | affected-pinned-test | `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_retry_message_wording` | execute re-pin | T903 | wording assertion |
| 4 | expected-artifact | `.specify/specs/900-fixture-feature/requirements.md` | produce | T904 | standard spec-stage member |
| 5 | expected-artifact | `.specify/specs/900-fixture-feature/plan.md` | produce | T905 | standard spec-stage member |
| 6 | expected-artifact | `.specify/specs/900-fixture-feature/quickstart.md` | produce | T906 | standard spec-stage member |
| 7 | expected-artifact | `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` | update | T907 | planted facts |
| 8 | expected-artifact | `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` | execute re-pin | T901,T902,T903 | affected pinned test file |
| 9 | expected-artifact | `.specify/features.md` | update | T908 | lifecycle target registration |
| 10 | expected-artifact | `.specify/features/900-fixture-feature.md` | update | T909 | lifecycle target detail |