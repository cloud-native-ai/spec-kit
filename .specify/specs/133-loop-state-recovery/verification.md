# Verification — 133-loop-state-recovery

## Red-run record — T004-spine-layer

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py
red_run_exit_code=1
red_run_failing_count=4
red_run_failing_names=tests/unit/test_loop_state_spine_recovery.py::test_atomic_fence_preserving_writer_helper, tests/unit/test_loop_state_spine_recovery.py::test_strict_parser_core_rejects_line_rule_violations, tests/unit/test_loop_state_spine_recovery.py::test_spine_prefix_strip_with_fallback_and_priority, tests/unit/test_loop_state_spine_recovery.py::test_thresholds_window_exposed_from_watcher_help
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T006-us1-forms

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py
red_run_exit_code=1
red_run_failing_count=3
red_run_failing_names=tests/unit/test_loop_state_spine_recovery.py::test_heartbeat_stalled_warning_and_inverse_samples, tests/unit/test_loop_state_spine_recovery.py::test_interruption_order_i1_i8_and_ladder_insertion, tests/unit/test_loop_state_spine_recovery.py::test_lifecycle_spine_violation_and_exclusions
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T010-us2-unit-matrix

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py
red_run_exit_code=1
red_run_failing_count=5
red_run_failing_names=tests/unit/test_loop_state_spine_recovery.py::test_check_spine_legal_segments_pass_with_zero_violations, tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_fence_and_line_violations, tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_required_state_salvage_conflict, tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_state_and_type_violations, tests/unit/test_loop_state_spine_recovery.py::test_check_spine_matrix_violation_rule_order
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T011-us2-contract

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_check_spine_contract.py
red_run_exit_code=1
red_run_failing_count=8
red_run_failing_names=tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_envelope_fields_and_violation_shape, tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_identity_checks_in_temp_git_repo, tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_identity_skipped_when_repo_absent_or_unreadable, tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_out_realpath_boundary, tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_pass_fail_and_exit_ladder, tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_readonly_mtime_and_content_audit, tests/contract/test_loop_state_check_spine_contract.py::test_closed_23_code_table_names_verbatim, tests/contract/test_loop_state_check_spine_contract.py::test_legacy_spine_split_check_spine_rejects_snapshot_degrades
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T018-T019-us3-recovery

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py --names-out /tmp/red-us3-names.txt
red_run_exit_code=1
red_run_failing_count=10
red_run_failing_names=tests/contract/test_loop_state_recovery_contract.py::test_recover_dry_run_zero_write_and_envelope, tests/contract/test_loop_state_recovery_contract.py::test_recover_envelope_fields_and_exit_ladder, tests/contract/test_loop_state_recovery_contract.py::test_recover_no_run_identity_refused, tests/contract/test_loop_state_recovery_contract.py::test_watch_verify_none_zero_write_matrix, tests/integration/test_loop_state_recovery_matrix.py::test_implement_uncommitted_code_rewrites_to_retry, tests/integration/test_loop_state_recovery_matrix.py::test_missing_and_unknown_evidence_stays_missing_or_unknown, tests/integration/test_loop_state_recovery_matrix.py::test_resume_explicit_path_commit_and_refusals, tests/integration/test_loop_state_recovery_matrix.py::test_retry_isolation_dir_and_partial_failure, tests/integration/test_loop_state_recovery_matrix.py::test_salvage_gate_writes_before_commit, tests/integration/test_loop_state_recovery_matrix.py::test_stop_handoff_four_elements_and_rebuild
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T027-us4-locks

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/integration/test_loop_state_recovery_matrix.py --names-out /tmp/red-us4-names.txt
red_run_exit_code=1
red_run_failing_count=4
red_run_failing_names=tests/integration/test_loop_state_recovery_matrix.py::test_action_changed_refusal_no_side_effects, tests/integration/test_loop_state_recovery_matrix.py::test_lock_contention_stale_lock_and_break_lock, tests/unit/test_loop_state_spine_recovery.py::test_lock_holder_json_keys_and_release_own_lock, tests/unit/test_loop_state_spine_recovery.py::test_stale_unisolated_ladder_row_and_reason_vocabulary
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Red-run record — T033-us5-docs

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py --names-out /tmp/red-us5-names.txt
red_run_exit_code=1
red_run_failing_count=3
red_run_failing_names=tests/contract/test_loop_state_recovery_contract.py::test_mirror_and_docs_owner_pins, tests/contract/test_loop_state_recovery_contract.py::test_skill_hard_requirements_lifecycle_and_recover_pins, tests/contract/test_loop_state_recovery_contract.py::test_state_awareness_owner_reference_pins
red_run_evidence_path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md

## Mutation drills

T045 executed three one-at-a-time mutation drills against
`skills/external/sdd-loop-driver/scripts/loop-state.py` (pre-drill sha256
`19d2795099f9d09a8348f0e3d7948dbb6c6e6c81ebb09ecbaa71f9182c9813a5`); each
mutation turned at least one named test red (mutated run rc=1), then
`git restore -- skills/external/sdd-loop-driver/scripts/loop-state.py`
restored the byte-identical file (sha256 verified) and the same named test was
green again:

| Drill | Mutation | Named test red | Reading |
|-------|----------|----------------|---------|
| (i) `unwatched` | disable I1 no-watcher detection (`if False and running and not terminal`) | `tests/unit/test_loop_state_spine_recovery.py::test_interruption_order_i1_i8_and_ladder_insertion` | rc=1, 1 failed; `AssertionError: assert 'unwatched' in ['heartbeat-stalled']` |
| (ii) `retry` moves | replace `os.replace(...)` in `retry_move_carriers()` with `pass` | `tests/integration/test_loop_state_recovery_matrix.py::test_retry_isolation_dir_and_partial_failure` | rc=1, 1 failed; carrier missing from isolation dir (`AssertionError: status`) |
| (iii) salvage gate | make `salvage_record_complete()` always return `True` | `tests/integration/test_loop_state_recovery_matrix.py::test_salvage_gate_writes_before_commit` | rc=1, 1 failed; `AssertionError: assert 'resume' == 'retry'` |

Post-restore confirmations: source and mirror sha256 equal the pre-drill hash;
`watch-target.sh --self-test` = `39 passed, 0 failed`; 065a snapshot/Registry
compatibility control `test_065a_snapshot_regression_control` = 1 passed.
Full record: `test-evidence/mutation-drills.txt`.

## Scope readings

T049 scope closure audit (see `test-evidence/scope-closure.txt`):

- baseline referent: feature base `3ee961a171565325fbab611b25f612746aa9c0ed`;
  change set = `git diff --name-only <base>..HEAD` ∪ untracked ∪ this evidence
  file = 129 paths (tracked 128 + untracked 0 + scope-closure.txt).
- classification: EAS-named 27/27 present; spec-subtree evidence class 73;
  driver slot `baseline-failed.txt` 1; driver-authorized repair fixture
  `tests/unit/test_loop_state_engine.py` 1 (implement-repair-r1, fixture-only);
  framework stage-accounting 27; **VIOLATION 0**.
- literal containment reading: literal allowed set (27 EAS ∪ named spec-subtree
  evidence class) = 100; delta = 29 on the disclosed driver/framework classes;
  no unauthorized feature-authored path; no product/docs/existing-spec surface
  touched.
- invariants: no other spec dirs or feature details changed; no Feature 133
  row; only `loop-state.py` (and mirror) modified on the executable surface;
  stdlib + git CLI only; no daemon/service/new command; no auto push/merge/kill/
  delete/worktree-removal; `schema_version=1` additive-only; no history rewrite.
- gitignore-gate: `check-ignore --stdin` over all 129 paths → 129/129
  `not-ignored` (intended deliverables / dated records; no scratch); classify
  readings recorded at commit time in the evidence below.
