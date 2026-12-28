# Verification — Driver Stability Hardening (Feature 114)

**Baseline commit**: `f06b23ac4` (tasks/checklist stage) | **Date**: 2026-11-29

## Success criteria readings

SC-001_status=pass
SC-001_value=pass — integration-tree comparison rule C-101/C-102 is asserted by test_post_merge_gate_blocks_before_flip and ordered before the flip in dispatch-recipes Recipe 4
SC-002_status=pass
SC-002_value=pass — seeded merged-tree-red fixture assertion: the gate blocks the flip and names new failures (contract test)
SC-003_status=pass
SC-003_value=pass — test_implement_status_gate_required + test_review_base_carried_and_named + test_u1_ambiguous_spec_fails_closed
SC-004_status=pass
SC-004_value=pass — test_runtime_root_ignored_clean_status; .tmp/ ignore confirmed in both template and installed copy
SC-005_status=pass
SC-005_value=pass — test_attribution_envelope_run_field + test_watcher_reads_own_when_run_present + test_envelope_backward_compat_no_verdict_change (12 new tests, exit 0)
SC-006_status=pass
SC-006_value=pass — affected selection 9 failed names, all a strict subset of the frozen 107 baseline (`.specify/specs/107-decision-governance/baseline-failed.txt`); zero new names (test-evidence/affected-failed-names.txt)
SC-007_status=pass
SC-007_value=pass — test_driver_contract_diff_zero; SKILL.md untouched (pointers only)

## Joint acceptance rows

RS-001_joint_acceptance=pass — envelope tests run stage-runner.sh with and without a run id; pid/status/heartbeat carry run=<id> and the watcher reads own; old format keeps the legacy path.
RS-002_joint_acceptance=pass — new contract tests executed through scripts/bash/run-tests.sh (SPECKIT_PYTHON=/usr/local/bin/python3), 12 passed.
RS-003_joint_acceptance=pass — the same runner invocation is the single test entry; no interpreter-level calls used.
RS-004_joint_acceptance=pass — owner pointers verified by static assertions (artifact-commit-step named in stage-prompts; acceptance-hardening untouched); no second rule table.

## Regression

Affected selection (driver skill structure, loop-state unit, workspace isolation, new tests): 9 failed names, all present in the frozen baseline (`test-evidence/affected-failed-names.txt`); new tests 12 passed (`test-evidence/green-new-tests.txt`).

## Smoke record

smoke_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_attribution_envelope.py tests/contract/test_driver_stability_process.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/114-driver-stability-hardening/test-evidence/review-smoke.txt

## Red-first record

The red state was reconstructed against the pre-change driver (commit `f06b23ac4` reverted in a scratch worktree of `b69a5d4e2`; tests kept): 10 failed / 2 passed, exit 1 — `test-evidence/red-first-reconstruction.txt`. The original red observation (same counts) was not persisted; this reconstruction is the recorded teeth check.
