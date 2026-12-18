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
