# Pre-change Measurements — 118-implement-branch-traceability (T003)

Recorded before any source edit of the implement run. One row per measurement: command, value,
evidence path, ISO date.

| # | Measurement | Command | Value | Evidence | Date |
|---|---|---|---|---|---|
| 1 | Entry baseline SHA + tree cleanliness | pointer to `verification.md` § Baseline (`baseline_commit`, `baseline_tree_clean`) — no second copy is kept here | `baseline_commit=4435bb2e1…`, `baseline_tree_clean=clean` | `.specify/specs/118-implement-branch-traceability/verification.md` § Baseline | 2026-11-30 |
| 2 | Mirror drift baseline | `python3 scripts/python/sync-mirrors.py --check` | `EXIT=0`; every pair `ok` (templates 23 / skills-external 440 / skills-internal 140 / agents 20 / scripts 137 / shared 134; six projected pairs `ok`) | `test-evidence/t003-sync-mirrors-check.txt` | 2026-11-30 |
| 3 | Runner `--names-out` interface | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --help` | `EXIT=0`; usage declares `--names-out <file>` and `--full`; side-effects name the sorted FAILED test-id list write | `test-evidence/t003-runner-help.txt` | 2026-11-30 |
| 4 | Pre-edit suite failure-name baseline | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out <spec-dir>/baseline-failed.txt` | recorded in `<spec-dir>/baseline-failed.txt`; full run log at `test-evidence/baseline-suite-run.txt` | `.specify/specs/118-implement-branch-traceability/baseline-failed.txt` | 2026-11-30 |

Notes:

- Row 1 is a pointer: A-04 fixes `verification.md` as the single carrier of the entry baseline; a
  second copy here would be a rival reference point.
- Row 4 is the owner-skill § Test runs baseline form (`--names-out`), captured on the pre-edit tree;
  the phase-boundary and final comparisons run `LC_ALL=C comm -13 baseline current` against it.