# Red-first evidence — 133-loop-state-recovery (implement pkg1)

All commands run from the worktree root via the unique test entry
`scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/bin/python3`.
`notes/` is a dated record (intended deliverable); its pre-write verdict was
`not-ignored` (`gitignore-gate.py check-ignore .specify/specs/133-loop-state-recovery/notes/red-first-evidence.md`).

## T004-spine-layer — 2026-12-18T04:15Z

- tree: HEAD `a167c4266` + this new test module only; no engine edit yet (T005 not started).
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py`
- exit: 1
- failing count: 4 (1 passed: `test_legacy_spine_without_fence_still_evaluates`)
- failing names (sorted):
  ```text
  tests/unit/test_loop_state_spine_recovery.py::test_atomic_fence_preserving_writer_helper
  tests/unit/test_loop_state_spine_recovery.py::test_strict_parser_core_rejects_line_rule_violations
  tests/unit/test_loop_state_spine_recovery.py::test_spine_prefix_strip_with_fallback_and_priority
  tests/unit/test_loop_state_spine_recovery.py::test_thresholds_window_exposed_from_watcher_help
  ```
- output (decisive excerpt):
  ```text
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'write_spine_fields'
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'parse_machine_segment_strict'
  E       assert None == (1797567278 - 500)         # prefixed spine_* fields not stripped yet
  E           KeyError: 'window'                    # thresholds.window not exposed yet
  ================== 4 failed, 1 passed, 192 warnings in 6.35s ===================
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_atomic_fence_preserving_writer_helper
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_strict_parser_core_rejects_line_rule_violations
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_spine_prefix_strip_with_fallback_and_priority
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_thresholds_window_exposed_from_watcher_help
  ```
- reading: the four failures are the missing shared-layer behaviors the task names
  (strict parser core, prefix-strip adapter, thresholds.window, atomic writer helper);
  the legacy-schema test already passes because legacy tolerance is pre-existing behavior
  pinned here as a non-regression guard. No import/regex/fixture errors.

## T006-us1-forms — 2026-12-18T04:16Z

- tree: HEAD `a167c4266` + shared layer (T005) + the three new US1 tests; no form
  detection or ladder insertion yet (T007/T008 not started).
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py`
- exit: 1
- failing count: 3 (5 passed: the T004 shared-layer tests)
- failing names (sorted):
  ```text
  tests/unit/test_loop_state_spine_recovery.py::test_heartbeat_stalled_warning_and_inverse_samples
  tests/unit/test_loop_state_spine_recovery.py::test_interruption_order_i1_i8_and_ladder_insertion
  tests/unit/test_loop_state_spine_recovery.py::test_lifecycle_spine_violation_and_exclusions
  ```
- output (decisive excerpt):
  ```text
  E       AssertionError: pid present + stale heartbeat + no exit record must fire
  E       assert []
  E       AssertionError: running spine with no live evidence must report the violation
  E       assert []
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'FORMS_065B'
  =================== 3 failed, 5 passed, 192 warnings in 6.46s ===================
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_interruption_order_i1_i8_and_ladder_insertion
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_lifecycle_spine_violation_and_exclusions
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_heartbeat_stalled_warning_and_inverse_samples
  ```
  (exact sorted failing names above; the three failures are the missing 065b vocabulary
  and detectors — no fixture/import errors in the shared layer.)
