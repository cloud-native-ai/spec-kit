# Implementation Plan: Fixture Lifecycle Feature 901

**Branch**: `901-fixture-lifecycle` | **Date**: 2026-12-07 | **Spec**: `.specify/specs/901-fixture-lifecycle/requirements.md`

Fixture plan naming the closure-registry-shaped lifecycle target as a standard
member. It is test data, not a real plan.

## Summary

The fixture repository declares a closure registry; the plan names it as a
standard member with its registration rule.

## Project Structure

### Source Code (repository root)

```text
tests/fixtures/plan-fact-impact/lifecycle/registered-widget.md
```

### Expected Artifact Set

**Declaration form**: `standard`

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `tests/fixtures/plan-fact-impact/lifecycle/registered-widget.md` | feature-delivery | create | the widget this fixture adds |
| `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` | lifecycle-target | modify | one row per file; registration rule owner: this registry's header rule |

**Lifecycle target**: present — fixture closure registry `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md`; registration rule owner `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` § header rule (one row per file).