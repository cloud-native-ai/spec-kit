# Quickstart run — 133-loop-state-recovery (T050)

**Date**: 2026-12-18 (implement pkg4) · worktree root relative

Pre-write gitignore-gate reading:

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/133-loop-state-recovery/notes/quickstart-run.md
{"results":[{"path":".specify/specs/133-loop-state-recovery/notes/quickstart-run.md","verdict":"not-ignored"}]}
rc=1 (intended deliverable / dated record; allowed per gitignore-discipline §6)
```

All commands run from the worktree root through the unique test entry
`scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/bin/python3` (or the
literal quickstart CLI commands for S-10).

## S-2 — check-spine pass/fail/exit-2

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_pass_fail_and_exit_ladder
rc=0

```text
============================== 1 passed in 6.65s ===============================
```

## S-3 — two new forms via snapshot fixtures

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py::test_heartbeat_stalled_warning_and_inverse_samples tests/unit/test_loop_state_spine_recovery.py::test_lifecycle_spine_violation_and_exclusions tests/unit/test_loop_state_spine_recovery.py::test_interruption_order_i1_i8_and_ladder_insertion tests/integration/test_loop_state_recovery_matrix.py::test_065a_snapshot_regression_control
rc=0

```text
======================= 4 passed, 192 warnings in 8.96s ========================
```

## S-4 — recover dry-run zero write

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py::test_recover_dry_run_zero_write_and_envelope
rc=0

```text
============================== 1 passed in 6.73s ===============================
```

## S-5 — resume + salvage gate

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py::test_resume_explicit_path_commit_and_refusals tests/integration/test_loop_state_recovery_matrix.py::test_salvage_gate_writes_before_commit tests/integration/test_loop_state_recovery_matrix.py::test_implement_uncommitted_code_rewrites_to_retry
rc=0

```text
============================== 3 passed in 8.34s ===============================
```

## S-6 — retry isolation

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py::test_retry_isolation_dir_and_partial_failure
rc=0

```text
============================== 1 passed in 7.47s ===============================
```

## S-7 — stop handoff

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py::test_stop_handoff_four_elements_and_rebuild
rc=0

```text
============================== 1 passed in 8.01s ===============================
```

## S-8 — watch refresh + verify/none

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py::test_watch_verify_none_zero_write_matrix
rc=0

```text
============================== 1 passed in 8.18s ===============================
```

## S-9 — lock contention/--break-lock (+ action-changed)

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py::test_lock_contention_stale_lock_and_break_lock tests/integration/test_loop_state_recovery_matrix.py::test_action_changed_refusal_no_side_effects
rc=0

```text
============================== 2 passed in 7.12s ===============================
```

Mapping note: quickstart S-9 names the single guard
`test_lock_contention_break_lock_and_action_changed`; the implementation
splits that coverage across `test_lock_contention_stale_lock_and_break_lock`
and `test_action_changed_refusal_no_side_effects` (both executed above,
2 passed).

## S-10 — mirror + help grep

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_recovery_contract.py::test_mirror_and_docs_owner_pins
rc=0

```text
============================== 1 passed in 6.30s ===============================
```

Literal quickstart mirror/help commands:

```text
$ python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver
scope --only: skills/external/sdd-loop-driver
ok    skills/external/ == .specify/skills/ (35 files, byte-identical)
$ python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver
scope --only: skills/external/sdd-loop-driver
ok    skills/external/ == .specify/skills/ (35 files, byte-identical)
rc=0
$ python3 skills/external/sdd-loop-driver/scripts/loop-state.py --help | grep -E -- '--apply|--salvage|--evidence|--window|--lock-wait|--break-lock'
... [--retry-limit RETRY_LIMIT] [--apply] [--salvage]
                    [--evidence EVIDENCE] [--window WINDOW]
                    [--lock-wait LOCK_WAIT] [--break-lock]
  --apply               execute the recovery plan (default is dry-run)
  --salvage             explicitly record salvage acceptance (with --evidence)
  --evidence EVIDENCE   salvage evidence reference (repeatable; with --salvage)
  --window WINDOW       watchbeat window seconds (watch action only)
  --lock-wait LOCK_WAIT bounded recovery lock wait seconds (default 2.0)
  --break-lock          move a stale lock into attempts/ and retry (with --apply)
grep_rc=0
```

## Teardown

- Every scenario ran against pytest `tmp_path` fixtures (temp state dirs,
  temp git repositories and temp spec dirs) created and removed by the test
  runner; no `/tmp/demo` fixture was left behind and no caller-repository
  state was written.
- The mirror `--write` in S-10 reported zero drift (35 files byte-identical)
  and left the worktree unchanged apart from this intended note.
- Full guard-suite re-run for all scenarios:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py`
  → 54 passed / 0 failed (`test-evidence/guard-suite.txt`).
