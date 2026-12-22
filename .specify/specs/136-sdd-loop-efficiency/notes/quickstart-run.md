# Quickstart Rehearsal — 136-sdd-loop-efficiency (T042)

- **Date**: 2026-12-23 (UTC 2026-12-22)
- **Line / Run / Attempt**: `136-sdd-loop-efficiency` / `r20261222T154500Z-136a` / `implement-wp08`
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/136-sdd-loop-efficiency` (branch `136-sdd-loop-efficiency`)
- **Rehearsal HEAD**: `a1284c314cfd805680b051a92539195cc28994db` (post US1–US6 packages; working tree adds only this package's evidence files and the untracked observer `journal.md`)
- **Entry note (premise drift, disclosed, quickstart.md not modified)**: `quickstart.md` spells the runner as `.specify/scripts/bash/run-tests.sh`; this rehearsal used the canonical entry `scripts/bash/run-tests.sh` required by `AGENTS.md` (project instructions override). The two files are byte-identical mirrors — `sync-mirrors.py --check` reports `projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok` (rc 0, S-6/S-7 below). All scenarios ran through the single entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`; never a bare pytest/interpreter.
- **Scope note**: T042 forbids a full-suite run here; S-10's two `--full` slots are recorded from the implement-start baseline slot (T004) and deferred to the driver/integrator closure slot.
- **Teardown**: no scratch directory was created under `.specify/.tmp/`; all raw captures went to an out-of-repo ephemeral directory and were summarized here; no repo file outside this package's `owned_paths` was written.

## S-1 — Direction 1 stage-prompt discipline and guard (planned-post-implement)

- **Command**:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q`
- **Exit code**: `0`
- **Key reading**: runner header `mode=serial reason=explicit tier=fast excluded_slow=0`; `10 passed in 0.08s`; raw capture saved as `test-evidence/smoke-evidence.txt` (294 bytes, sha256 `2bcc896133bc259d3145549f82c0b21ea7b49c76b7d5f650b1f377c7d57ca9c6`).
- **Verdict**: PASS — five discipline clauses and the `token-efficiency.md` pointer are carried and asserted; mutation proof (removing clause (c) turns `test_pd02_c_reads_needed_ranges_not_whole_file_reposts` red, restored sha256 `7ddbef3d…c656`) recorded in `test-evidence/mutation-drills.md` and `test-evidence/us1-mutation.txt`.

## S-2 — Direction 2 context budget and real `check-spine` fixtures (planned-post-implement)

- **Command**:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q`
- **Exit code**: `0`
- **Key reading**: `mode=serial reason=explicit`; `26 passed in 1.50s` (raw evidence: `test-evidence/us2-guard.txt`). Real `loop-state.py --action check-spine` fixtures: complete `reentry-required` handoff returns rc 0 `result=pass` `reason=valid` `violations=[]`; non-`spine_` key or missing required key returns rc 1 with `schema-unsupported`/`state-missing`/`missing-required-field`/`non-spine-key`; `snapshot` read-only and `recover` default dry-run zero-write.
- **Verdict**: PASS — mutation (removing the 80% trigger line) turns `test_cb05_threshold_80_single_owner_literal` red and restores byte-identically (`b79a9b01…27ce`; `test-evidence/mutation-drills.md`).

## S-3 — Direction 3 WG-19 gate positive/negative fixtures (planned-post-implement)

- **Command**:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py -q`
- **Exit code**: `0`
- **Key reading**: `mode=parallel workers=4 dist=load`; `246 passed, 8 warnings in 0.95s`. These modules generate the fixture plan JSONs and pin the quickstart's example invocation shape (`python3 skills/external/sdd-loop-driver/scripts/wp-gate.py --plan-json <tmp>/plan-shared-tree.json --stage plan --check plan --repo .`): shared-tree pair without `serial_reason_code` → exit 1 / `verdict=reject` / finding `serial-unjustified`; `write_isolation: worktree` or closed-set reason + non-empty evidence → exit 0 / `verdict=admit`; missing fact → exit 2. Wider guard selection with `test_sdd_loop_driver_wp_model.py` + `test_non_regression_070.py` recorded `313 passed` (`test-evidence/us3-guard.txt`).
- **Verdict**: PASS.

## S-4 — Direction 3 pure evidence/doc package merge criterion (planned-post-implement)

- **Command**:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_package_merge.py -q`
- **Exit code**: `0`
- **Key reading**: `mode=serial reason=explicit`; `29 passed in 0.08s` (test-only `merge_packages()` model: 3→1 bounded merge, verifier dispatch count < original package count and exactly one fresh-context E6 verifier/verdict per merged package, non-whitelisted/out-of-bounds/cycle fixtures `decision="no-merge"`, fail-closed on missing/malformed/ambiguous verdict). Paired coordination run `147 passed` (`test-evidence/us4-guard.txt`).
- **Verdict**: PASS.

## S-5 — Direction 4 invocation convention and representative-subset readings (planned-post-implement)

- **Commands** (all via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`):
  1. `--serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q` → exit `0`; `mode=serial`; `24 passed in 0.09s`.
  2. `--workers 4 tests/contract/test_reanchoring_contract.py tests/contract/test_sdd_workflow_removed.py -q` → exit `0`; `mode=parallel workers=4 dist=load`; `8 passed in 0.52s`.
  3. `tests/contract/test_reanchoring_contract.py tests/contract/test_sdd_workflow_removed.py -q` (default) → exit `0`; `mode=parallel workers=auto dist=load`; `8 passed in 6.29s`.
  4. `--serial tests/contract/test_reanchoring_contract.py::test_owner_document_carries_both_concepts_and_the_tiers -q` → exit `0`; `mode=serial`; `1 passed in 0.05s`.
- **Key reading**: default vs explicit calls have identical result sets and exit codes (8 passed / 0 failed rc 0 both in 2–3; 1 passed rc 0 in 4; the recorded default single-node comparison is `8.07s` vs serial `1.37s` in `test-evidence/us5-invocation-readings.txt`); worker counts controlled (`workers=4`, serial `-n0`). Wall-clock numbers are recorded as comparable readings only, never an absolute threshold. §2.9 owner + 5 caller surfaces are pinned by the 24-test drift guard; mutation (remove `--workers 4`) red → restore recorded in `test-evidence/mutation-drills.md`.
- **Full-slot command of S-5** (`--full --names-out baseline-failed.txt`): NOT re-run here (T042 no-full-suite rule; baseline slot T004 already executed once — see S-10).
- **Verdict**: PASS for the targeted invocations; full-slot leg deferred to the reserved slots.

## S-6 — Mirror sync and zero drift (planned-post-implement)

- **Commands**:
  - `python3 scripts/python/sync-mirrors.py --check` → exit `0`; `OK: all per-tool command copies match the source templates.`; `templates/` 23, `skills/external/` 540, `skills/internal/` 163, `agents/` 20, `scripts/` 145, `shared/` 150 files byte-identical; 6 projections ok.
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_skill.py::test_c18_mirror_pair_no_drift tests/contract/test_sdd_loop_driver_efficiency.py::test_di_05_delivery_and_mirror -q` → exit `0`; `2 passed, 2 warnings in 0.25s`.
- **`--write` steps of S-6**: NOT re-executed in this package because no shipped source file was edited by T042–T046; the four `--write --only ...` commands ran rc 0 at T038 and are recorded in `test-evidence/us6-mirrors.txt` (premise drift note: quickstart lists them as the generation steps of the earlier edit round, not as a per-package recurrence).
- **Verdict**: PASS — zero drift; mirrors not hand-edited.

## S-7 — Phase deterministic gates and read-only baseline (executed-at-plan, re-run here)

- **Commands** (all read-only):
  - `python3 .specify/scripts/python/validate-requirements.py .specify/specs/136-sdd-loop-efficiency/requirements.md` → exit `0`; `status: ok`, `0 error(s), 0 warning(s)`.
  - `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --stage plan --repo .` → exit `0`; `"stage": "plan", "decision": "pass"` (advisory `external-clause` findings only).
  - `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/136-sdd-loop-efficiency` → exit `0`; `status: ok`, `0 error(s), 0 warning(s)`.
  - `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:136-sdd-loop-efficiency"` → exit `0`; `flow_class: execution`, `flow_type: -`, `source: declaration`.
  - `python3 scripts/python/sync-mirrors.py --check` → exit `0` (same reading as S-6).
  - `git status --porcelain` → exit `0`; at that moment only `?? …/journal.md` (untracked observer) and `?? …/test-evidence/smoke-evidence.txt` (this package's evidence) appeared.
- **Verdict**: PASS.

## S-8 — Client neutrality and pinned-test compatibility (planned-post-implement)

- **Command**:
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_shipped_surface_client_neutrality.py tests/contract/test_sdd_loop_driver_skill.py tests/contract/test_loop_state_recovery_contract.py tests/contract/test_loop_state_contract.py tests/contract/test_suite_tier_contract.py tests/contract/test_sdd_loop_driver_efficiency.py tests/contract/test_expression_compatibility.py tests/contract/test_non_regression_070.py tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_skill_delegation_owner_contract.py -q`
- **Exit code**: `1` (only pre-existing frozen-baseline failures)
- **Key reading**: `mode=parallel workers=4 dist=load passes=2`; parallel pass `11 failed, 165 passed, 8 warnings in 40.62s`; serial-exception pass `1 passed, 176 deselected, 2 warnings in 16.61s`; aggregate `166 passed / 11 failed`. All 11 failed ids are present in `baseline-failed.txt` (289 names; `comm -13` empty for this selection): `test_expression_compatibility.py` 7 (c1_skill_inventory, c1_zero_new_commands, c5_non_wiring, c5_untouchable, c5_wiring, c6_feedback_step, c9_pre_completion), `test_sdd_loop_driver_skill.py` 2 (c11_self_containment, goal_team_section), `test_shipped_surface_client_neutrality.py` 1 (shipped_surface_has_no_framework_runtime_references), `test_suite_tier_contract.py` 1 (obligation_11). Zero new neutrality violations; the two stage-prompts SHA-256 pins were re-pinned with new content hashes (assertion structure unchanged; see `test-evidence/us6-neutrality-scope.txt`).
- **Verdict**: PASS (no new failures vs frozen baseline; 11 baseline-known ids only).

## S-9 — EAS containment and scope closure (closure)

- **Commands**:
  - `git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b..HEAD` → exit `0`; 210 committed paths at rehearsal time.
  - `git ls-files --others --exclude-standard` → exit `0`; `.specify/specs/136-sdd-loop-efficiency/journal.md` (observer, not staged) and `.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt` (this package's evidence).
- **Key reading**: the full change set is classified in `test-evidence/scope-closure.txt`: 211 paths total (200 committed + 10 untracked + self at wp07 audit), classes EAS ∪ spec-subtree evidence ∪ stage wrap-up records with VIOLATION 0; the 2 line-setup driver observer instance paths are attributed mechanism artifacts (disclosed, not feature-authored violations). No new skill/command (`git diff --name-status base..HEAD -- skills/` has 0 added files; `templates/` diff 0); `templates/commands/`, per-tool command copies, `.specify/glossary.md`, `scripts/bash/run-tests.sh`, `shared/` all zero diff; no push (branch has no upstream; 0 remote refs); 0 paths containing `135`.
- **Verdict**: PASS (scope closure reading from `test-evidence/scope-closure.txt`, re-confirmed on current tree in `test-evidence/final-surface-check.txt`).

## S-10 — Two full-suite slots (baseline + closure)

- **Status**: NOT executed in T042 (intentional; T042 and `efficiency-model.md` §2 forbid a full-suite run outside the two reserved slots; quickstart S-10 premise says baseline at implement start and closure after review).
- **Baseline slot (E2, already executed at T004)**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt` → rc `1`; `11752 passed / 289 failed / 4 skipped` aggregate (parallel `287 failed, 11736 passed`, serial-exception `2 failed, 16 passed`); `baseline-failed.txt` 289 names sha256 `173115bed8f748a658bf67e6a9814acc402bc63ae308906e29f3134509997c3d`; evidence `test-evidence/baseline-slot.txt`, raw log `test-evidence/e2-baseline-run.txt`.
- **Closure slot**: owned by the driver/integrator after review (writes `final-failed.txt`, then `comm -13 baseline final` must be empty; `audit-test-budget.py --stage-check closure` reading owned by that slot). Not run here.
- **Verdict**: deferred to the reserved closure slot (baseline slot reading recorded); no second full run occurred in implement.
