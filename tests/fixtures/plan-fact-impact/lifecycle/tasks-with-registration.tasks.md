# Tasks: Fixture Lifecycle Feature 901

**Requirement ID**: 901
**Requirement Key**: `901-fixture-lifecycle`
**Input**: Design documents from `.specify/specs/901-fixture-lifecycle/`

Fixture tasks shape paired with `plan-with-target.md`: the coverage map carries
the lifecycle target's registration row. It is test data.

## Phase 1: Fixture Tasks

- [X] T911 Create the widget `tests/fixtures/plan-fact-impact/lifecycle/registered-widget.md`
- [X] T912 Register the widget in `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md`

## Plan-Derived Coverage

*Every affected pinned test and every expected-artifact-set member maps to at
least one owning task row.*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/registered-widget.md` | produce | T911 | the widget this fixture adds |
| 2 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` | update | T912 | lifecycle target registration row |