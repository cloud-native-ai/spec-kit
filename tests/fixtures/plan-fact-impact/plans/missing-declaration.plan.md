# Implementation Plan: Fixture Feature 900 (missing declaration)

**Branch**: `900-fixture-feature` | **Date**: 2026-12-07 | **Spec**: `.specify/specs/900-fixture-feature/requirements.md`

Anti-vacuity fixture: a plan whose `## Project Structure` carries no
`### Expected Artifact Set` declaration. The judgment helper MUST go red on it
while staying green on the standard-set and reduced-set fixtures. It is test
data, not a real plan.

## Summary

A plan that skips the expected-artifact-set declaration; nothing else about it
matters for the judgment.

## Project Structure

### Source Code (repository root)

```text
tests/fixtures/plan-fact-impact/seeded/tracked/feature.py
tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py
```

**Structure Decision**: the fixture touches the seeded pair only.

### Mirror Obligations

None — no mirrored surface is touched by the fixture.