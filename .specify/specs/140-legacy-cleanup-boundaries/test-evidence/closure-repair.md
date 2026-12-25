# Closure-repair — Feature 140 (2026-12-25)

## Root cause

Closure full-suite comparison (baseline 291 failed vs final 287 failed, `comm -13`) found one
feature-caused new failure:

- `tests/contract/test_store_layout_live_refs.py::test_tests_literal_confined_to_declared_set`
- Failure message: `test files carry the retired-root literal outside the declared legacy/guard set: ['tests/fixtures/ai_tools_support.py']`

Feature 140 added `.copilotignore` history fixtures to `tests/fixtures/ai_tools_support.py`.
`RETIRED_CLAUDEIGNORE_LEGACY_CONTENT` there is the retired `.claudeignore` template content and
carries the retired-root literal `.specify/memory` (`!.specify/memory/`, line 139). Feature 105's
L-3 confinement test allows that literal only in declared legacy fixture carriers / guard files,
and `tests/fixtures/ai_tools_support.py` was not in the allowlist.

## Change

- `tests/contract/test_store_layout_live_refs.py:88-89` — added
  `tests/fixtures/ai_tools_support.py` to `LEGACY_TEST_FILES` (legacy fixture carrier, same family
  as `tests/fixtures/migrate-097/builders.py`), with a one-line comment noting it carries the
  retired literal inside the old `.claudeignore` template content fixture (Feature 140).
- No assertion was deleted or relaxed; no other file changed.

## Verification readings

### 1. Repaired file (serial)

Command:
`SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_store_layout_live_refs.py --serial`

Exit code: 0

```
tests/contract/test_store_layout_live_refs.py ....                       [100%]
============================== 4 passed in 0.23s ===============================
```

### 2. Feature 140 contract suites (no regression)

Command:
`SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py tests/contract/test_legacy_cleanup_single_source_guard_contract.py tests/contract/test_legacy_asset_cleanup_contract.py --workers 4`

Exit code: 0

```
4 workers [26 items]
..........................                                               [100%]
======================= 26 passed, 10 warnings in 19.44s =======================
```

### 3. Mirror check

Command: `python3 .specify/scripts/python/sync-mirrors.py --check`

Exit code: 0 — all mirror projections `ok` / byte-identical (this repair touched no mirrored source).
