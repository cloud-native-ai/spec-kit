# Red-First Evidence — 118-implement-branch-traceability (T007)

Tests Mode ON gate (Constitution Principle IV): the two new contract modules were authored
BEFORE the checker, the owner-skill text and the template slots, and were confirmed failing.
No implementation line (T008–T011) may start before this record exists.

## Command (verbatim)

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_declared_branch_check.py tests/contract/test_declared_branch_traceability.py -q
```

Runner mode line (captured by the entry):

```text
# test runner: /usr/local/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_declared_branch_check.py tests/contract/test_declared_branch_traceability.py -q
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
```

## Real output (decisive excerpt; full capture `test-evidence/red-first-run.txt`)

```text
FFFFFFFFFFFF                                                             [100%]
=========================== short test summary info ============================
FAILED tests/contract/test_declared_branch_traceability.py::test_step0_capture_and_step8_rederive
FAILED tests/contract/test_declared_branch_traceability.py::test_reading_slots_and_gate_semantics
FAILED tests/contract/test_declared_branch_traceability.py::test_allowed_set_drift_guard
FAILED tests/contract/test_declared_branch_traceability.py::test_owner_single_declaration_and_mirror_parity
FAILED tests/contract/test_declared_branch_traceability.py::test_existing_gate_literals_preserved
FAILED tests/contract/test_declared_branch_check.py::test_mirror_deduplication_counts_source_once
FAILED tests/contract/test_declared_branch_check.py::test_ledger_coverage_and_anchor_resolution
FAILED tests/contract/test_declared_branch_check.py::test_cli_surface_and_exit_codes
FAILED tests/contract/test_declared_branch_check.py::test_inventory_determinism_and_capture_failure
FAILED tests/contract/test_declared_branch_check.py::test_moved_and_excluded_rows
FAILED tests/contract/test_declared_branch_check.py::test_untraceable_named_escalation
FAILED tests/contract/test_declared_branch_check.py::test_candidate_enumeration_and_id_stability
12 failed in 6.30s
```

Representative failure message (each case names its own missing behaviour; none dies on an
index error):

```text
E       AssertionError: Step 0 MUST capture `baseline_commit` into the run's verification.md before the first task (C-201)
E       AssertionError: the declared-branch checker is missing at scripts/python/declared-branch-check.py; cannot verify candidate enumeration and skipped_files[] derivation yet (contract C-101…C-112 lands with tasks T008/T009)
E       AssertionError: the reading marker 'Declared-branch traceability reading' is missing — the owner skill's Step 8 bullet and the verification template's reading section MUST both carry it (C-202/C-203, T010/T011)
```

## Exit status

```text
EXIT=1
```

Red-first gate satisfied: 12 failed / 0 passed at the pre-implementation tree
(`GIT_COMMIT=47f228fc8` + uncommitted test modules and overlays).