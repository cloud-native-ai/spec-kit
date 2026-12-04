# Verification Input — 121-stateful-skills

**Purpose**: assemble the per-SC status, commands and evidence pointers that the closure judgement and `/speckit.review` read. The record carrier is `verification.md`; this file is the working input for T035.

## Feature smoke

- command: `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_definition.py tests/contract/test_stateful_skill_attribute.py tests/contract/test_stateful_skill_notice.py tests/contract/test_stateful_skill_surfaces.py tests/integration/test_stateful_skill_fresh_init.py`
- exit code: 0 (65 + 16 passed across the parallel/serial passes)
- evidence: `test-evidence/smoke.txt`

## SC statuses

| SC | Path | Status | Command (summary) | Evidence |
|----|------|--------|-------------------|----------|
| SC-001 | final | pass | definition guard via the single entry + 11-mutation drill | `test-evidence/us1-green.txt`; `test-evidence/sc001-mutation-drill.txt` |
| SC-002 | final | pass | attribute guard (122-file scan unit; pair legs; illegal-value inverse samples) | `test-evidence/us2-green.txt` |
| SC-003 | final | pass | notice guard + four-quadrant runtime drill | `test-evidence/us3-green.txt`; `test-evidence/stateful-notice-drill.md` |
| SC-004 | final | pass | mirror checks, copy regen check, fresh-init guard, shape gate (improve exception recorded) | `test-evidence/us2-mirror.txt`; `test-evidence/us4-fanout.txt`; `test-evidence/us4-fresh-init.txt`; `test-evidence/shape-gate.txt` |
| SC-005 | supporting | pass | container audit (32 diff paths, zero FR-012 members) + three-scanner comparison (difference set empty) | `test-evidence/sc005-container-audit.txt`; `test-evidence/scanner-comparison-t031.txt` |
| SC-006 | supporting | pass | mutation drill (boundaries/disambiguation legs) + second-definition count zero with planted inverse | `test-evidence/sc001-mutation-drill.txt`; `test-evidence/us4-surfaces.txt` |
| SC-007 | supporting | pass | surfaces guard pointer resolution list + dead-pointer inverse | `test-evidence/us4-surfaces.txt` |

## Completion-gate re-validation

- GATE-1 validate-tasks: PASS 0 error / 0 warning (`test-evidence/gate-revalidation.txt`).
- GATE-2 pre-analyze `--stage tasks`: decision=pass errors=0; 3 missing-path advisories all name the retired `.specify/templates/commands/` path (explicitly recorded as retired in plan/tasks).
- GATE-3 clause coverage: `UNCOVERED:` 0, `UNCOVERED-FR:` 0, zero 121-scope names beyond the frozen baseline.
- GATE-4: SC-001…SC-004 `pass` rows + smoke triple present; closure verdict recorded below.
- GATE-5: red-run block five keys × 1; 57 failing names listed with count 57; evidence path exists and is non-empty (`test-evidence/red-first-guard-run.txt`).
- GATE-6: mirrors/copies/compile-embeds/probe/handlers/shape/container checks recorded in `us3-fanout.txt`, `us4-fanout.txt`, `shape-gate.txt`, `sc005-container-audit.txt`; touched existing guards re-run with `--names-out` and the name-level diff is empty (`polish-existing-gates.txt`, `current-failed.txt`).
- GATE-7: zero open tasks after the T035 flip.

## Targeted-set run and attribution (implement-stage E3)

- selection: `targeted-set-v1` (stage_base 6ad89a031) — 609 test files; transcript `test-evidence/implement-targeted-run.txt`; E3 row `test-evidence/implement-stage-status.jsonl`.
- after the T032 maintenance repairs, the residual new-vs-baseline failures are five, all environment-attributable and none in the touched-guard batch:
  - `test_script_interface_contract.py::test_t078_no_command_gate_or_second_checker_was_added`, `::test_t078_the_new_executable_artifacts_are_exactly_what_c32_names` — the guard resolves its feature base via `git merge-base HEAD <upstream>` / `master`; the private clone carries neither (own-branch-only topology).
  - `test_settlement_preservation.py::test_test_budget_keeps_one_baseline_and_at_most_one_closure_slot` — reads `.specify/state/background-silent-failure.md`, an untracked state file of another line present only in the shared tree.
  - `test_non_disposable_contract.py::test_t089_a_full_run_is_byte_identical_on_git_status`, `test_script_interface_contract.py::test_c15_the_engine_writes_nothing_inside_the_repository` — pass when run alone; flaky under the 192-worker parallel corpus load.

## Deferred tasks

deferred_tasks=

## Docs-sync evaluation (DoD-7)

本特性不改 `docs/`（内容建设属 Out of Scope）。概念的可达性由命令模板指针（`templates/commands/skills.md` + 四个每工具副本）、三创作面义务、模板与清单、framework-map 登记行承接；`docs/` 的补写留给后续文档特性。