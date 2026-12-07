# Verification input — Feature 117 (T032)

Assembled 2026-12-07 at HEAD `41c1211fe` (implementation commits; records pending). `verification.md` is derived from this file by `/speckit.implement` and is not written here.

Clause accounting: `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/117-plan-fact-impact` → `status: ok` — claimed 43, FR 12/12, 785 baseline-internal uncovered (0 beyond the frozen baseline); complete output `test-evidence/clause-coverage-implement.txt`. SC coverage is read from `feature-ref.md` (6/6) and the tasks Requirement Coverage Map.

| SC | Path | Status | Command | Evidence pointer |
|----|------|--------|---------|------------------|
| SC-001 | final | pass | `run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q` (through the single entry with the pinned interpreter) | `test-evidence/us1-green.txt` (16 passed, rc 0); `test-evidence/seeded-fixture.txt` (3 passed, rc 0); red phase `test-evidence/red-t010.txt` |
| SC-002 | final | pass | `run-tests.sh <rehearsal copy>/tracked/test_feature.py -q` after applying the declared re-pin set to the temp copy | `test-evidence/sc002-rehearsal.txt` (3 passed, rc 0; 3/3 declared re-pins applied; 0 task rows added; 0 unplanned re-pins) |
| SC-003 | supporting | pass | `run-tests.sh` over the four contract modules | `test-evidence/sc003-four-modules.txt` (48 passed, rc 0); red phases `red-t010.txt`, `red-t014.txt`, `red-t019.txt`, `red-t023.txt`; green phases `us1-green.txt`, `us2-green.txt`, `us3-green.txt`, `us-workflow-green.txt` |
| SC-004 | supporting | pass | fixture judgments through `tests/fixtures/plan-fact-impact/fixture_support.py` | `test-evidence/sc004-fixture-judgments.txt` (standard/reduced accepted, missing-declaration red, unclaimed red, reduced tasks clean, lifecycle present + registration row + none) |
| SC-005 | supporting | pass | `git diff --name-status <baseline>..HEAD` set comparison, byte-identity outside the set, scanner/mirror/locale readings | `test-evidence/sc005-containment-read.txt`; full transcript `test-evidence/stability-containment.txt`; boundaries `test-evidence/stability-boundaries.txt` |
| SC-006 | supporting | pass | `run-tests.sh tests/contract/test_planned_delivery_projection_contract.py -q` | `test-evidence/us3-green.txt` (9 passed, rc 0); fixture legs inside the module (with-hits / no-hits / mechanical zero-copy grep) |

## Smoke record (final-path criteria: SC-001, SC-002)

- smoke_command: `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py -q`
- smoke_exit_code: 0
- smoke_evidence_path: `test-evidence/smoke-117.txt` (19 passed, non-empty)
- smoke_comparison: `test-evidence/sc002-rehearsal.txt`

## Deferred tasks

deferred_tasks= (empty) — no `[~]` rows in tasks.md.