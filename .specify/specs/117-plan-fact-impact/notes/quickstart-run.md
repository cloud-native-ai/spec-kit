# Quickstart run — Scenarios 0–6 (2026-12-07)

## Scenario 0 — pre-implementation baseline re-read
Command: python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
exit=0
Reading equals the T001 capture and the plan-time record (30; 22/7/1; 0 violations).

Command: python3 scripts/python/sync-mirrors.py --check | head -3
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (440 files, byte-identical)
exit=0 (zero drift)

## Scenario 1 — sweep a feature's facts before plan finalization
Fixture transcript carrier: tests/fixtures/plan-fact-impact/plans/standard-set.plan.md
sweep_problems: []
F1 rc= 0 hit-paths: {'tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py': 1, 'tests/fixtures/plan-fact-impact/seeded/tracked/feature.py': 1}
F2 rc= 0 hit-paths: {'tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py': 1}
F3 rc= 0 hit-paths: {'tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py': 1, 'tests/fixtures/plan-fact-impact/seeded/tracked/feature.py': 1}
exit=0

## Scenario 2 — finalize the expected artifact set at the plan checkpoint
form: standard | members: 7 | lifecycle: present
problems: []
exit=0

## Scenario 3 — map both sources to owning task rows
coverage rows: 10 | sources: ['affected-pinned-test', 'expected-artifact']
problems: []
exit=0

## Scenario 4 — project the plan into the feature detail
with-hits problems: [] | copy violations: []
no-hits problems: [] | copy violations: []
exit=0

## Scenario 5 — reduced set
reduced form: reduced problems: []
reduced tasks problems: []
exit=0

## Scenario 6 — lifecycle target readings
with target reading: present
registration row: True
no-target reading: none
exit=0

## Teardown
git status --porcelain tests/fixtures/plan-fact-impact/ -> 0 lines (the rehearsal touched only its temp workdir; no live fixture changed).
0

Missing-declaration red leg (anti-vacuity):
missing-declaration problems: ["expected exactly one '### Expected Artifact Set' subsection, found 0"]
exit=0
