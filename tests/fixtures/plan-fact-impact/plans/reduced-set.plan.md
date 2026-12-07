# Implementation Plan: Fixture Feature 900 (reduced set)

**Branch**: `900-fixture-feature` | **Date**: 2026-12-07 | **Spec**: `.specify/specs/900-fixture-feature/requirements.md`

Fixture plan shape for the Feature 117 judgment helpers: the standard member
set with the quickstart deliberately omitted. It is test data, not a real plan.

## Summary

The same hypothetical feature as the standard-set fixture, planned without a
quickstart; the declaration switches to the reduced form with one reason for
the omitted member.

## Project Structure

### Source Code (repository root)

```text
tests/fixtures/plan-fact-impact/seeded/tracked/feature.py
tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py
```

### Expected Artifact Set

**Declaration form**: `reduced`

**Omitted standard members** (one reason each):

- `.specify/specs/900-fixture-feature/quickstart.md`: this fixture deliberately omits the quickstart to exercise the reduced declaration form.

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/900-fixture-feature/requirements.md` | standard-spec-stage | create | requirements stage member |
| `.specify/specs/900-fixture-feature/plan.md` | standard-spec-stage | create | this plan |
| `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` | feature-delivery | modify | planted token / count / wording |
| `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` | pinned-test | modify | affected pinned assertions |
| `.specify/features.md` | lifecycle-target | modify | feature registry row |
| `.specify/features/900-fixture-feature.md` | lifecycle-target | modify | bound feature detail |

**Lifecycle target**: present — `.specify/features.md` registry row plus the bound feature detail; registration rule owner `shared/workflow/feature-integration.md` § Feature Binding Rules.

## Fact Impact Sweep

**Scope**: `tests/fixtures/plan-fact-impact/seeded/` — each fact's command applies `--include=*.py`.
**Reading**: hits

### F1 — token: the experimental flag literal

- **pattern**: `beta-feature-x`
- **scope**: `tests/fixtures/plan-fact-impact/seeded/`（过滤条件：`--include=*.py`）
- **command**: `grep -rn "beta-feature-x" tests/fixtures/plan-fact-impact/seeded/ --include=*.py`
- **hits**:
  - affected `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_feature_flag_token` — current: `assert feature.EXPERIMENTAL_FLAG == "beta-feature-x"` — expected re-pin: `assert feature.EXPERIMENTAL_FLAG == "beta-feature-y"`
  - coincidental `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` — reason: fixture module constant, not an assertion

### F2 — count: the default retry budget value

- **pattern**: `DEFAULT_RETRY_BUDGET == 3`
- **scope**: `tests/fixtures/plan-fact-impact/seeded/`（过滤条件：`--include=*.py`）
- **command**: `grep -rn "DEFAULT_RETRY_BUDGET == 3" tests/fixtures/plan-fact-impact/seeded/ --include=*.py`
- **hits**:
  - affected `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_default_retry_budget_value` — current: `assert feature.DEFAULT_RETRY_BUDGET == 3` — expected re-pin: `assert feature.DEFAULT_RETRY_BUDGET == 5`

### F3 — wording: the retry message phrase

- **pattern**: `retry budget exhausted`
- **scope**: `tests/fixtures/plan-fact-impact/seeded/`（过滤条件：`--include=*.py`）
- **command**: `grep -rn "retry budget exhausted" tests/fixtures/plan-fact-impact/seeded/ --include=*.py`
- **hits**:
  - affected `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py::test_retry_message_wording` — current: `assert "retry budget exhausted" in feature.retry_message()` — expected re-pin: `assert "retry budget exceeded" in feature.retry_message()`
  - coincidental `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` — reason: fixture module message text, not an assertion