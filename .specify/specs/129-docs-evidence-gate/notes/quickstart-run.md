# Quickstart run — 129-docs-evidence-gate (T033)

Date: 2026-12-16 · Worktree: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate · Branch: 129-docs-evidence-gate · HEAD: 6bdacf373

Scenarios executed: S-2 (read-only baseline commands), S-3 (gate-then-commit fixture sequence through guard node-ids), S-4 (validate baseline lifecycle fixture sequence through guard node-ids). S-1 is a command-free flow walkthrough (no execution).

## S-2 — read-only baseline commands

```bash
$ python3 .specify/scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0
```

Reading: rc=0; six mirrors byte-identical and six projection checks ok (matches the plan-phase baseline, no drift after the four source edits + sync).

```bash
$ python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .
{
  "violations": []
}
rc=0
```

Reading: rc=0; default validate output stays {"violations": []} (no baseline auto-loaded or probed; docs/.speckit/validate-baseline.json absent in this repo).

## S-3 — gate-then-commit fixture sequence (guard class (e) node-ids)

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py::test_c25e_gate_then_commit_end_to_end tests/contract/test_docs_evidence_gate.py::test_c25e_stale_and_malformed_annotation_fail_gate tests/contract/test_docs_evidence_gate.py::test_c25e_new_out_of_baseline_structure_violation_fails_gate
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_docs_evidence_gate.py::test_c25e_gate_then_commit_end_to_end tests/contract/test_docs_evidence_gate.py::test_c25e_stale_and_malformed_annotation_fail_gate tests/contract/test_docs_evidence_gate.py::test_c25e_new_out_of_baseline_structure_violation_fails_gate
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [3 items]

...                                                                      [100%]
============================== 3 passed in 6.44s ===============================
rc=0
```

Reading: 3/3 passed — the fixture executes write → pre-commit evidence gate (untracked doc passes with HEAD baseline) → commit → same-day rerun parity → pointer-only commit rerun still passes; stale/malformed annotations and out-of-baseline structure violations make the gate non-zero.

## S-4 — validate baseline lifecycle fixture sequence (guard class (d) node-ids)

```bash
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py::test_c25d_default_validate_unchanged_and_ignores_baseline_file tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_initial_freeze tests/contract/test_docs_evidence_gate.py::test_c25d_validate_with_baseline_known_exit_zero tests/contract/test_docs_evidence_gate.py::test_c25d_new_violation_reported_exit_one tests/contract/test_docs_evidence_gate.py::test_c25d_identity_change_is_new_and_old_entry_stale tests/contract/test_docs_evidence_gate.py::test_c25d_fixed_violation_leaves_stale_entry_visible tests/contract/test_docs_evidence_gate.py::test_c25d_missing_and_malformed_baseline_input_errors tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_lifecycle_note_and_idempotence tests/contract/test_docs_evidence_gate.py::test_c25d_allow_special_flows_through_classification
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_docs_evidence_gate.py::test_c25d_default_validate_unchanged_and_ignores_baseline_file tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_initial_freeze tests/contract/test_docs_evidence_gate.py::test_c25d_validate_with_baseline_known_exit_zero tests/contract/test_docs_evidence_gate.py::test_c25d_new_violation_reported_exit_one tests/contract/test_docs_evidence_gate.py::test_c25d_identity_change_is_new_and_old_entry_stale tests/contract/test_docs_evidence_gate.py::test_c25d_fixed_violation_leaves_stale_entry_visible tests/contract/test_docs_evidence_gate.py::test_c25d_missing_and_malformed_baseline_input_errors tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_lifecycle_note_and_idempotence tests/contract/test_docs_evidence_gate.py::test_c25d_allow_special_flows_through_classification
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [9 items]

.........                                                                [100%]
============================== 9 passed in 6.78s ===============================
rc=0
```

Reading: 9/9 passed — default validate unchanged; explicit update-baseline freezes current violations (added=all, removed/retained surface); validate --baseline classifies known/new with exit 0/1; identity change counts as new and old entry stale; fixed violation leaves stale visible; missing/malformed baseline is an input error (exit 2); update lifecycle preserves notes and is idempotent; --allow-special flows through classification.

## Teardown

none — every fixture lives in pytest tmp_path and is removed by pytest; repo docs/.speckit/validate-baseline.json was not created (default validate read-only).
