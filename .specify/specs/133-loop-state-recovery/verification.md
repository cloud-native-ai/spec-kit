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
  file = 131 paths (tracked 128 + untracked 2 + scope-closure.txt; final refresh at T051/T052).
- classification: EAS-named 27/27 present; spec-subtree evidence class 75;
  driver slot `baseline-failed.txt` 1; driver-authorized repair fixture
  `tests/unit/test_loop_state_engine.py` 1 (implement-repair-r1, fixture-only);
  framework stage-accounting 27; **VIOLATION 0**.
- literal containment reading: literal allowed set (27 EAS ∪ named spec-subtree
  evidence class) = 102; delta = 29 on the disclosed driver/framework classes;
  no unauthorized feature-authored path; no product/docs/existing-spec surface
  touched.
- invariants: no other spec dirs or feature details changed; no Feature 133
  row; only `loop-state.py` (and mirror) modified on the executable surface;
  stdlib + git CLI only; no daemon/service/new command; no auto push/merge/kill/
  delete/worktree-removal; `schema_version=1` additive-only; no history rewrite.
- gitignore-gate: `check-ignore --stdin` over all 131 paths → 131/131
  `not-ignored` (intended deliverables / dated records; no scratch); classify
  readings recorded at commit time in the evidence below.

## Success Criteria evaluation (T051 closure)

SC-001_status=pass
SC-001_value=check-spine contract decidable: legal v1 spine -> exit 0 result=pass reason=valid violations=[]; invalid fixtures -> exit 1 result=failed reason=spine-invalid with distinguishable code/field/detail across all 23 closed codes; unreadable required input / --out inside protected dirs -> exit 2 with no file; identity branch/base checks in temp git repo; read-only mtime audit green; legacy spine rejects in check-spine while snapshot degrades schema=legacy; check-spine contract 8 tests + unit matrix 5 tests green; self-test 64 passed/0 failed with 23 violation fixtures
SC-001_note=final path: check-spine contract + unit matrix + self-test evidence test-evidence/us2-check-spine.txt, test-evidence/guard-suite.txt, test-evidence/self-test.txt

SC-002_status=pass
SC-002_value=two new forms and ladder insertion decidable: heartbeat-stalled fixture fires with detector 065b and loop_state stays RUNNING; lifecycle-spine-violation fixture fires suggesting stalled/reentry-required and action=stop (inserted after watch, before DONE/verify); live heartbeat-stalled stays watch; inverse samples (fresh heartbeat / no pid / exit record; live pid or fresh heartbeat excludes violation) pinned; eight-form vocabulary closed; 065a six forms unchanged; 065a snapshot regression control 1 passed; unit 3 named tests + US6 boundary guard green
SC-002_note=final path: test_heartbeat_stalled_warning_and_inverse_samples, test_lifecycle_spine_violation_and_exclusions, test_interruption_order_i1_i8_and_ladder_insertion, test_form_and_envelope_compatibility_boundary, test_065a_snapshot_regression_control; evidence test-evidence/us1-interruptions.txt, test-evidence/guard-suite.txt

SC-003_status=pass
SC-003_value=dry-run/--apply and zero-write actions decidable: recover default dry-run writes nothing (state + spine bytes unchanged), reports action/reason and identical steps[]; verify/none with --apply return already-applied applied=false zero write; watch --apply refreshes only watchbeat-<line>-<stage> event=watch-return, fresh repeat already-applied, unknown window refused(window-unknown) exit 1 for dry-run and --apply; repeat resume/retry/stop idempotent already-applied with no second commit/isolation/count drift; flag legality matrix exit 2; envelope fields/result closed set/exit ladder verified; self-test recover dry-run/watch/lock checks green
SC-003_note=final path: contract recover envelope/dry-run/flags/watch-verify-none tests + integration idempotency/out tests + self-test; evidence test-evidence/us3-recover.txt, test-evidence/guard-suite.txt, test-evidence/self-test.txt

SC-004_status=pass
SC-004_value=resume/salvage decidable: explicit-path commit set only stage-owned uncommitted files with commit message carrying run/attempt; path-out-of-stage / unmerged-entries / missing-context refusals leave no commit/lock residue; implement uncommitted code rewrites to retry(implement-code-uncommitted); no empty commit on no-change; missing sentinel without valid salvage -> retry(salvage-not-recorded) requires_salvage=true; --salvage --evidence locatable reclassifies to resume(salvage-accepted) writing spine_salvage accepted/evidence/at before commit; unlocatable evidence refused exit 1; ANOMALY last line exit 2; attempt-unknown rechecked after reclassification; repeat resume already-applied without second commit
SC-004_note=final path: integration resume/salvage/implement/salvage-reclassification tests + self-test salvage gate; evidence test-evidence/guard-suite.txt, test-evidence/us3-recover.txt, test-evidence/self-test.txt

SC-005_status=pass
SC-005_value=retry isolation decidable: status/pid/heartbeat/hook/watchbeat carriers moved via os.replace into state-dir/attempts/<attempt>-<run>-<epoch>/ with unique suffix, log/spec/worktree untouched, deletion count 0; missing carrier ok; attempt increment and spine_state=retrying written only after all moves succeed; partial move failure -> failed exit 1 with moved[]/remaining[] and no increment; repeat already-applied; next dispatch reads zero old carriers; mutation drill (ii) removing retry moves turned test_retry_isolation_dir_and_partial_failure red
SC-005_note=final path: integration test_retry_isolation_dir_and_partial_failure + self-test recover-retry-isolation + mutation drill (ii); evidence test-evidence/guard-suite.txt, test-evidence/mutation-drills.txt, test-evidence/self-test.txt

SC-006_status=pass
SC-006_value=stop handoff and no-kill decidable: --apply writes stalled spine (+stall reason/evidence/stage/recovery record) then unique handoff-<line>-<epoch>.md with four elements (derived=true, locatable intermediates, 2-3 dispositions), watcher snapshot fields, process_action=none, spine_handoff_path; success exit 0; no signal/zero deletion/zero worktree removal; live TIMEOUT and stale-unisolated require explicit decision flag; repeat stop already-applied or rebuilds missing handoff; mutation-free stop test + self-test stop handoff green
SC-006_note=final path: integration test_stop_handoff_four_elements_and_rebuild + self-test recover-stop-handoff; evidence test-evidence/guard-suite.txt, test-evidence/us4-locks.txt, test-evidence/self-test.txt

SC-007_status=pass
SC-007_value=lock/concurrency/atomic-write decidable: same-line recover-<line>.lock O_CREAT|O_EXCL with holder pid/start/run_id/at/action/stage; bounded --lock-wait contention -> result=locked exit 1 detail.holder (locked distinct from already-applied); stale lock never auto-cleared; --break-lock moves old lock into attempts/lock-<epoch>-<line>/ (never unlink then retries; post-lock action-changed -> refused(action-changed) exit 1 detail.current_action no side effects; two-line concurrent apply isolated with no shared aggregate; atomic spine write temp+fsync+os.replace with prose byte-identical; recovery record pending->applied/failed visible; recover --out realpath boundary; mutation drill (i)/(iii) red
SC-007_note=final path: integration lock/action-changed/two-line/atomic/record/out tests + self-test lock contention/break-lock + unit pure lock/isolation tests; evidence test-evidence/us4-locks.txt, test-evidence/guard-suite.txt, test-evidence/mutation-drills.txt

SC-008_status=pass
SC-008_value=docs and dual identity consistent: SKILL.md Hard Requirements carry four lifecycle rules + recover dry-run/--apply discipline + state-awareness pointer; references/state-awareness.md documents new forms, check-spine rules + 23-code pointer, recovery actions/closed sets/lock/isolation/handoff/spine_recovery_* fields, lifecycle+watchbeat, keeps Derived Mapping and Stage Artifact Map verbatim, client-neutral; docs page updated with real capabilities and owner pointer; stage-prompts minimal pointer with retry_limit/timeout defaults untouched; watch-model.md carries no recovery rules; sync-mirrors --check rc 0 (35 files byte-identical); four touched source/mirror pairs cmp rc 0; new daemon/external dependency count 0
SC-008_note=supporting path: doc/owner-reference/mirror pin tests (10 passed recovery contract incl. mirror/docs pins) + driver skill contract 23 passed/2 frozen-baseline failures; evidence test-evidence/us5-docs.txt, test-evidence/us6-docs-mirror.txt

SC-009_status=pass
SC-009_value=tests/mutation/no-regression decidable: four new guard modules 54 passed/0 failed; existing test_loop_state_contract.py 28 passed/0 failed after T041 single-point re-pin (disclosed); 7-module baseline comparison current 11 failures all in frozen baseline (285 entries), LC_ALL=C comm -13 empty (0 new); three mutation drills each turned a named test red and were sha256-verified restored; watch-target.sh --self-test 39 passed/0 failed; 065a snapshot/Registry control 1 passed; --self-test 64 passed/0 failed (recover key paths + check-spine 23 codes, REFUSAL_OWNER loop gone)
SC-009_note=supporting path: mutation-drills.txt, guard-suite.txt, baseline-diff.txt, self-test.txt, us6-065a-regression.txt, us6-compat.txt; full suite not re-run beyond frozen E2 baseline (targeted-set-v1 budget)

SC-010_status=partial
SC-010_value=verbatim Input preserved (test-evidence/verbatim-check.txt PASS; verbatim-check-implement.txt PASS); scope closure change set 131 = EAS 27/27 + spec-subtree evidence class 75 + driver slot baseline-failed.txt 1 + driver-authorized repair fixture (test_loop_state_engine.py, implement-repair-r1) 1 + framework stage-accounting 27; VIOLATION 0; other existing spec dirs and feature details untouched (0); no Feature 133 row; only loop-state.py + mirror executable modified; stdlib + git CLI only; no daemon/service/new command; no auto push/merge/kill/delete/worktree removal; schema_version=1 additive-only; no history rewrite; gitignore-gate check-ignore 131/131 not-ignored
SC-010_note=supporting path honest reading: feature-authored face fully classified and violation-free; literal containment change_set minus (27 EAS U named spec-subtree evidence class) = 29 paths on disclosed driver/framework classes (driver slot 1, authorized repair fixture 1, framework stage-accounting 27; same disclosed form as 127 SC-009 / 129 SC-010); evidence test-evidence/scope-closure.txt; verification.md § Scope readings
SC-010_blocked_at=2026-12-18 (non-environment; literal allowed set = 27 EAS named U named spec-subtree evidence class (test-evidence/, notes/, checklists/, checkpoints/, journal.md, verification.md, coverage-baseline.txt, requirements.md) does not explicitly include framework stage-accounting records, the driver slot baseline-failed.txt, or the driver-authorized implement-repair-r1 fixture edit)
SC-010_reduced_measurement=feature-authored product/evidence face (27 EAS + 75 evidence class) classified; violations 0; forbidden surfaces unchanged (other spec dirs, feature histories, command templates, product surfaces outside EAS); zero new daemon/service/second mechanism/second storage/new command; structural invariants hold; gitignore-gate readings clean
SC-010_reduced_measurement_run=yes
SC-010_why_reduced_insufficient=reduced reading covers this line authored product and evidence changes plus the driver-authorized repair; the literal change_set minus allowed_set = 29 paths (27 framework stage-accounting records, 1 driver slot capture, 1 authorized repair fixture) produced by existing stage/accounting machinery or driver-authorized repair, so literal containment emptiness does not hold for them and the reduced reading cannot substitute
SC-010_unblock=owner revises the requirements/plan/contract allowed-set definition to explicitly include or exclude framework stage-accounting / driver slot / authorized repair fixture paths, or a user ruling waives them; then recompute the literal reading

deferred_tasks=

## Smoke test record

smoke_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py --deselect tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads --deselect tests/contract/test_sdd_loop_driver_skill.py::test_the_goal_team_section_uses_the_binding_model
smoke_exit_code=0
smoke_evidence_path=.specify/specs/133-loop-state-recovery/test-evidence/smoke-2026-12-18.txt

## Completion Gate readings (T052 final re-validation)

All six gate commands from `tasks.md` § Completion Gate were run on the
candidate close-out tree (all 52 task rows `[X]`, `deferred_tasks=` empty).

- **GATE-1** — related guard suite zero NEW failures vs frozen baseline:
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --names-out /tmp/gate1-current.txt tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py tests/unit/test_loop_state_engine.py`
  - reading: rc=1 (pytest failures pre-existing); `11 failed, 154 passed` parallel + `1 passed` declared-serial pass; `failed-name list written /tmp/gate1-current.txt (11 entries) passes=2`; `LC_ALL=C comm -13 <(LC_ALL=C sort baseline-failed.txt) <(LC_ALL=C sort gate1-current.txt)` → empty, rc 0 (0 new names). Verdict: **PASS**.
- **GATE-2** — mirror obligations byte-identical:
  - `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` → `ok skills/external/ == .specify/skills/ (35 files, byte-identical)`, rc 0 (no NEW drift vs T001 baseline);
  - `cmp` four touched pairs (`scripts/loop-state.py`, `references/state-awareness.md`, `SKILL.md`, `references/stage-prompts.md`) each rc 0. Verdict: **PASS**.
- **GATE-3** — no open rows: `grep -cE '^- \[[ >]\]' tasks.md` = 0; `grep -cE '^- \[~\]' tasks.md` = 0 = `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' tasks.md` (0); 52 `[X]` rows; `deferred_tasks=` empty. Verdict: **PASS**.
- **GATE-4** — final-path criteria pass + smoke record: SC-001/SC-002/SC-003/SC-004/SC-005/SC-006/SC-007 all `*_status=pass`; smoke keys each exactly once (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/133-loop-state-recovery/test-evidence/smoke-2026-12-18.txt`), evidence file exists and is non-empty. Verdict: **PASS**.
- **GATE-5** — red-run record complete and valid: awk block scan exits 0 (7 labeled blocks, each five keys exactly once, no key outside a labeled block); exit-code key count 7 equals numeric-nonzero 7; failing-count key count 7 equals positive 7; every `red_run_evidence_path` resolves to an existing non-empty file (notes/red-first-evidence.md); command key count 7 equals non-empty 7; each block's failing_names entry count matches its failing_count (4/3/5/8/10/4/3) and labels match the red-first claims. Verdict: **PASS**.
- **GATE-6** — Gitignore Discipline two checkpoints recorded: T001 `check-ignore` reading in `notes/pre-change-measurements.md` (`not-ignored` intended deliverable) and T049/final `scope-closure.txt` per-path `check-ignore` verdicts for all 131 changed/untracked paths (`131/131 not-ignored`, 0 ignored scratch) + `classify` readings for every staging/commit candidate set (rc 0, all `intended`, denied candidates never staged). Verdict: **PASS**.

Completion Gate verdict: all GATE-1…GATE-6 PASS.

## Joint acceptance (in-scope runtime rows RS-004, RS-005, RS-007)

RS-004_joint_acceptance=pass — check-spine read-only validator + heartbeat-stalled/lifecycle-spine-violation + recover program delivered; four new guard modules 54 passed/0 failed, existing test_loop_state_contract.py 28 passed, --self-test 64 passed/0 failed; evidence test-evidence/guard-suite.txt, test-evidence/self-test.txt, test-evidence/us2-check-spine.txt, test-evidence/us3-recover.txt
RS-005_joint_acceptance=pass — atomic state-spine write / same-line lock / retry isolation / stop handoff verified; integration lock-contention/break-lock/action-changed/two-line/atomic/prose-diff/recovery-record tests green, self-test recover-lock-contention-break-lock / recover-retry-isolation / recover-stop-handoff green; evidence test-evidence/us4-locks.txt, test-evidence/guard-suite.txt, test-evidence/self-test.txt
RS-007_joint_acceptance=pass — deterministic unit/contract/integration guard suite green, three mutation drills each turned a named test red and were sha256-restored, name-level baseline delta comm -13 empty; evidence test-evidence/mutation-drills.txt, test-evidence/baseline-diff.txt, test-evidence/guard-suite.txt

## Status-flip ruling disclosure

Driver ruling (fast-fail adjudication, 2026-12-18): the T049 task-row wording
"status stays `Planned`" conflicts with plan Constitution Check
("`Implemented` 归 `/speckit.implement`"), the feature-integration state
machine (`/speckit.implement` = `Planned → Implemented` via the
Pre-Status-Flip Gate), `acceptance-hardening.md` § Feature Status and driver
U4 (which requires both carriers to read `Implemented`). The single adopted
reading is to flip Feature 065 to `Implemented` at close-out under the
Pre-Status-Flip Gate (Feature 065's remaining scope 065b/065c is delivered by
spec 133). Both lifecycle carriers — `.specify/features.md` (065 row Status)
and `.specify/features/065-loop-interruption-recovery.md` (`**Status**`) —
flip `Planned → Implemented` together in the single implement close-out
commit, with the closure-acceptance-check reading (`verdict=accept`,
`claimed_status=Planned`, `final_path` pass=7/7) recorded in
`test-evidence/closure-verdict.json` and its `CLOSURE_READING_COMMIT` identity
in `test-evidence/stage-evidence-index.md`. The T049 task-row wording is
annotated in place with the same ruling.

DoD-8 void disposition (implement-repair-r3, PKG4-F001): the `tasks.md` DoD-8
premise sentence "Feature 065 状态仍为 `Planned`" is **void** — measured false:
close-out commit `b021a6919` flipped both lifecycle carriers
(`.specify/features.md` 065 row Status and
`.specify/features/065-loop-interruption-recovery.md` `**Status**`) from
`Planned` to `Implemented` under the Pre-Status-Flip Gate, and the owner
`.specify/shared/workflow/feature-integration.md` § Status State Machine assigns
`Planned → Implemented` to `/speckit.implement`. Disposed per Pre-Status-Flip
Gate item 7: cited measurement in this paragraph, inline annotation on the
`**DoD Status**` line (`green-with-void`), and surfacing in the wrap-up
report; the remaining DoD-8 clauses (both carriers synchronized, no Feature 133
row/detail, no push, no automatic kill/merge/evidence deletion/worktree
removal) remain satisfied. The inline annotation on the DoD-8 row in
`tasks.md` carries the same ruling.

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=3ee961a171565325fbab611b25f612746aa9c0ed
HARD_GATE_END_SHA=b021a69191d9f2206a3964cd8952ea8f99660984
`base` 取本线 feature base `3ee961a17`。`end` 行由实现阶段在收尾提交中写入**收尾前的候选树**（即 `CLOSURE_READING_COMMIT`），由驱动 U4 在收尾提交落账后重写为该收尾提交本身并在 `base..end` 上复跑 `tests/contract/test_closure_hard_gate.py`（owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）。被测树的读数身份见 `test-evidence/stage-evidence-index.md`。U4 已于 2026-12-18 将该行重写为收尾提交 `b021a69191d9f2206a3964cd8952ea8f99660984`。
