# Verification input — 116-red-run-evidence

Assembled 2026-12-02 during `/speckit.implement` (T026). This file carries the inputs
`verification.md` was populated from: one row per success criterion with its status, the
command(s) that produced the reading, and the evidence pointer(s). `SC-001` and `SC-002`
sit on the `final` path and carry `pass` with a smoke record.

deferred_tasks=

## Smoke record

- `smoke_command=env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py`
- `smoke_exit_code=0` (10 passed)
- `smoke_evidence_path=.specify/specs/116-red-run-evidence/test-evidence/smoke.txt`

## Success criteria

| SC | Path | Status | Command(s) | Evidence pointers |
|----|------|--------|------------|-------------------|
| SC-001 | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -k "owner or fixture" -q`（drill: same after mutation/restore） | `test-evidence/us1-green.txt`, `test-evidence/sc001-mutation-drill.txt`, `test-evidence/us1-mirror.txt` |
| SC-002 | final | pass | `bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -q`; gate-row extraction run in `-k "carrier or gate or pointers"` | `test-evidence/red-first-guard-run.txt`, `test-evidence/us2-green.txt` |
| SC-003 | supporting | pass | `grep -rnE '^red_run_[a-z_]+=\|^## Red-run record — ' shared/ templates/ skills/`（排除 owner/载体） | `test-evidence/sc003-pointer-scan.txt`, `test-evidence/sc003-pointer-scan-post-review.txt`, `test-evidence/us3-green.txt` |
| SC-004 | supporting | pass | six-guard re-run + `comm -13 baseline-failed.txt current-failed.txt`; carrier key-line parity | `baseline-failed.txt`, `test-evidence/current-failed.txt`, `test-evidence/additivity-regression.txt`, `test-evidence/additivity-guards.txt` |
| SC-005 | supporting | pass | `python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal`; six `cmp` pairs; `python3 scripts/python/regen-command-copies.py --check` | `test-evidence/distribution-parity.txt`, `test-evidence/us1-mirror.txt`, `test-evidence/us2-mirror.txt`, `test-evidence/us3-mirror.txt` |
| SC-006 | supporting | pass | GATE-5 self-check over `verification.md`（block scan + A–E + RUN→READ） | `test-evidence/red-first-guard-run.txt`, `test-evidence/red-block-consistency.txt`, `notes/red-first-evidence.md`, `test-evidence/gate5-self-check.txt` |

## Gate reads captured this run

- GATE-1: `test-evidence/gate1-validate-tasks.txt`
- GATE-2: `test-evidence/gate2-pre-analyze.txt`
- GATE-3: `test-evidence/gate3-coverage.txt`
- GATE-4: covered by this file's SC-001/SC-002 final-path `pass` rows + the smoke record above
- GATE-5: `test-evidence/gate5-self-check.txt`
- GATE-6: `test-evidence/additivity-guards.txt`, `additivity-engines.txt`, `distribution-parity.txt`, `change-set.txt`, `additivity-regression.txt`
- GATE-7: `test-evidence/gate7-open-tasks.txt`