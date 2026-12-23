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

## T010-us2-unit-matrix — 2026-12-18T04:18Z

- tree: HEAD `e080ced26` (shared layer + US1 forms/ladder) + the five new T010 matrix
  tests; the strict validator (`validate_spine_text`, T013) is not implemented yet.
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py`
- exit: 1
- failing count: 5 (8 passed: T004 shared-layer + T006 US1 tests)
- failing names (sorted):
  ```text
  tests/unit/test_loop_state_spine_recovery.py::test_check_spine_legal_segments_pass_with_zero_violations
  tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_fence_and_line_violations
  tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_required_state_salvage_conflict
  tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_state_and_type_violations
  tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_violation_rule_order
  ```
- output (decisive excerpt):
  ```text
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'validate_spine_text'
  =================== 5 failed, 8 passed, 192 warnings in 6.85s ===================
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_check_spine_legal_segments_pass_with_zero_violations
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_fence_and_line_violations
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_required_state_salvage_conflict
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_state_and_type_violations
  FAILED tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_violation_rule_order
  ```
- reading: all five failures are the single missing US2 validator core (T013); the
  shared-layer and US1 tests stay green. No fixture/import errors.

## T011-us2-contract — 2026-12-18T04:19Z

- tree: HEAD `e080ced26` + the new contract module; `check-spine` still returns the
  065a structured refusal (T012..T016 not started).
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_check_spine_contract.py`
- exit: 1
- failing count: 8 (0 passed)
- failing names (sorted):
  ```text
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_envelope_fields_and_violation_shape
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_identity_checks_in_temp_git_repo
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_identity_skipped_when_repo_absent_or_unreadable
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_out_realpath_boundary
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_pass_fail_and_exit_ladder
  tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_readonly_mtime_and_content_audit
  tests/contract/test_loop_state_check_spine_contract.py::test_closed_23_code_table_names_verbatim
  tests/contract/test_loop_state_check_spine_contract.py::test_legacy_spine_split_check_spine_rejects_snapshot_degrades
  ```
- output (decisive excerpt):
  ```text
  E       AssertionError: VIOLATION_CODES must carry the closed 23-code table verbatim, in order
  E       assert [] == ['machine-seg...ine-key', ...]
  E       AssertionError: assert 'not-implemented-in-065a' == 'spine-invalid'
  E       AssertionError: assert 1 == 0   # refusal envelope returned where pass was expected
  ============================== 8 failed in 6.34s ===============================
  ```
- reading: all eight failures are the not-yet-implemented check-spine CLI/validator
  (T012..T016); the module is a clean red-first contract guard with no fixture or import
  errors.

## T018-t019-us3-recovery-contract-and-matrix — 2026-12-18T04:37Z

- tree: HEAD `b456c6cc2` (US2 green) + the two new US3 test modules; `recover`
  is still unimplemented (`unreachable action: recover`, and the six recovery
  flags are not yet declared), so the recover paths exit 2/are not routed.
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py --names-out /tmp/red-us3-names.txt`
- exit: 1
- failing count: 10 (2 passed: `test_recover_flags_legality_matrix` passed
  vacuously because the undeclared flags already exit 2, and
  `test_065a_snapshot_regression_control` pins existing 065a behavior)
- failing names (sorted):
  ```text
  tests/contract/test_loop_state_recovery_contract.py::test_recover_dry_run_zero_write_and_envelope
  tests/contract/test_loop_state_recovery_contract.py::test_recover_envelope_fields_and_exit_ladder
  tests/contract/test_loop_state_recovery_contract.py::test_recover_no_run_identity_refused
  tests/contract/test_loop_state_recovery_contract.py::test_watch_verify_none_zero_write_matrix
  tests/integration/test_loop_state_recovery_matrix.py::test_implement_uncommitted_code_rewrites_to_retry
  tests/integration/test_loop_state_recovery_matrix.py::test_missing_and_unknown_evidence_stays_missing_or_unknown
  tests/integration/test_loop_state_recovery_matrix.py::test_resume_explicit_path_commit_and_refusals
  tests/integration/test_loop_state_recovery_matrix.py::test_retry_isolation_dir_and_partial_failure
  tests/integration/test_loop_state_recovery_matrix.py::test_salvage_gate_writes_before_commit
  tests/integration/test_loop_state_recovery_matrix.py::test_stop_handoff_four_elements_and_rebuild
  ```
- output (decisive excerpt):
  ```text
  E       AssertionError: error: unrecognized option: --apply
  E       assert 2 == 0
  E       AssertionError: error: unreachable action: recover
  ======================= 10 failed, 2 passed in 7.75s ========================
  ```
- reading: all ten failures are the not-yet-implemented `recover` CLI surface
  and actions (T020..T026); the red-first guards build their fixtures cleanly
  with no import or fixture errors. `notes/red-first-evidence.md` check-ignore
  verdict before this write: `not-ignored` (intended deliverable).

## T027-us4-locks — 2026-12-18T05:01:36Z

- tree: HEAD `b0b491050` + the T027 red-first guards only; US4 lock,
  break-lock, action-changed re-evaluation and stale-unisolated ladder row are
  not implemented yet (T028..T031 not started).
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/integration/test_loop_state_recovery_matrix.py --names-out /tmp/red-us4-names.txt`
- exit: 1
- failing count: 4 (31 passed: US1/US2/US3 guards plus the already-satisfied
  atomic-writer/recovery-record/idempotency/refusal re-assertion guards)
- failing names (sorted):
  ```text
  tests/integration/test_loop_state_recovery_matrix.py::test_action_changed_refusal_no_side_effects
  tests/integration/test_loop_state_recovery_matrix.py::test_lock_contention_stale_lock_and_break_lock
  tests/unit/test_loop_state_spine_recovery.py::test_lock_holder_json_keys_and_release_own_lock
  tests/unit/test_loop_state_spine_recovery.py::test_stale_unisolated_ladder_row_and_reason_vocabulary
  ```
- output (decisive excerpt):
  ```text
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'SNAPSHOT_REASON_VOCAB'
  E       AttributeError: module 'loop_state_spine_recovery_engine' has no attribute 'recover_lock_path'
  E       assert 0 == 1        # action-changed: apply succeeded with no lock/drift refusal
  E       AssertionError: ... "result": "applied" ... assert 0 == 1   # lock contention ignored the held lock
  =================== 4 failed, 31 passed, 192 warnings in 8.44s ===================
  ```
- reading: the four failures are exactly the missing US4 behaviors (lock helper
  surface, closed reason vocab + stale-unisolated row, lock contention /
  stale-lock / --break-lock, post-lock drift refusal); no fixture or import
  errors. `notes/red-first-evidence.md` check-ignore verdict before this write:
  `not-ignored` (intended deliverable; `gitignore-gate.py check-ignore` rc 1
  with verdict `not-ignored`).

## T033-us5-docs — 2026-12-18T05:04:32Z

- tree: HEAD `8c40f02bc` (US4 green) + the T033 doc/mirror contract pins only;
  SKILL.md / state-awareness.md / docs page / stage-prompts.md are still in
  their pre-US5 wording and the runtime mirror is unsynced (loop-state.py
  drift from pkg1-pkg3).
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py --names-out /tmp/red-us5-names.txt`
- exit: 1
- failing count: 3 (5 passed: the original US3 recover contract tests)
- failing names (sorted):
  ```text
  tests/contract/test_loop_state_recovery_contract.py::test_mirror_and_docs_owner_pins
  tests/contract/test_loop_state_recovery_contract.py::test_skill_hard_requirements_lifecycle_and_recover_pins
  tests/contract/test_loop_state_recovery_contract.py::test_state_awareness_owner_reference_pins
  ```
- output (decisive excerpt):
  ```text
  E       AssertionError: rule (a): same driver turn        # SKILL.md Hard Requirements not updated
  E         '拒绝态' is contained here: ...                 # state-awareness entry table still has refusal row
  E       AssertionError: assert ('dry-run' in ... )         # docs page still says structured refusal
  =================== 3 failed, 5 passed, 192 warnings in 8.24s ===================
  ```
- reading: the three failures are exactly the missing US5 doc/owner-reference/
  mirror updates (T034..T037); the original US3 contract guards stay green.

## T039-us6-structural-guards — 2026-12-18T05:22:20Z

- tree: HEAD `eaf7b1358` (US5 delivered) + the T039 US6 structural guards
  (`test_form_and_envelope_compatibility_boundary`,
  `test_script_interface_contract_us6_guards`) in
  `tests/contract/test_loop_state_recovery_contract.py`.
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py`
- exit: 0
- passed: 10 (0 failed)
- note: this task's guards target behaviors already delivered by T005–T031
  (C-57 compatibility boundary + Script Interface Contract C-62), so there is
  no red-first state to observe at authoring time. Recorded as an
  authoring-time green run (no red-run block is emitted in `verification.md`,
  which requires a non-zero exit for red-run records). The named node-id run
  (`-k 'test_form_and_envelope_compatibility_boundary or
  test_script_interface_contract_us6_guards' -v`) exits 0 with 2 passed.
  Evidence: `test-evidence/us6-compat-guards.txt`.
