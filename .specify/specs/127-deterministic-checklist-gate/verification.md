# Verification Log — 127-deterministic-checklist-gate

baseline_commit=a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe
baseline_tree_clean=clean
baseline_date=2026-12-16
baseline_branch=127-deterministic-checklist-gate

## Red-run record — tests/unit/test_validate_checklist.py + tests/contract/test_checklist_validator.py + tests/contract/test_checklist_gate.py + tests/contract/test_compile_propagation_order.py + tests/contract/test_review_p1_recheck_waiver.py + tests/contract/test_expression_compatibility.py + tests/integration/test_store_layout_migration_us1_us2.py + tests/integration/test_store_layout_migration_us3_us6.py

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py
red_run_exit_code=1
red_run_failing_count=88
red_run_failing_names=tests/contract/test_checklist_gate.py::test_compiled_create_checklist_run_determination_carries_feature,tests/contract/test_checklist_gate.py::test_fresh_init_distribution_receives_updated_assets,tests/contract/test_checklist_gate.py::test_methodology_rule_narratives_and_example_pairs,tests/contract/test_checklist_gate.py::test_methodology_softcap_convergence,tests/contract/test_checklist_gate.py::test_migrate_refusal_reasons_and_docs_point_to_same_literal,tests/contract/test_checklist_gate.py::test_sanitize_materials_layout_guidance_names_repair_entry,tests/contract/test_checklist_gate.py::test_stage_prompts_deterministic_gates_has_checklist_u4_pointer,tests/contract/test_checklist_gate.py::test_template_and_mirror_carry_reader_declarations,tests/contract/test_checklist_gate.py::test_template_derived_checklist_reader_face_and_mutations,tests/contract/test_checklist_validator.py::test_checks_count_sum_and_status_mapping,tests/contract/test_checklist_validator.py::test_exit_codes_0_1_2,tests/contract/test_checklist_validator.py::test_help_four_labels_and_aliases,tests/contract/test_checklist_validator.py::test_human_output_isomorphic_with_json,tests/contract/test_checklist_validator.py::test_json_top_level_schema_strict,tests/contract/test_checklist_validator.py::test_lint_mode_selection_dedup_and_parity,tests/contract/test_checklist_validator.py::test_repeated_stdout_is_byte_identical,tests/contract/test_checklist_validator.py::test_repo_resolution_explicit_and_git_ancestor,tests/contract/test_checklist_validator.py::test_requirements_default_derivation_and_explicit_path,tests/contract/test_checklist_validator.py::test_softcap_over_cap_undeclared_is_warning_only,tests/contract/test_checklist_validator.py::test_undeclared_option_exits_2_before_action,tests/contract/test_checklist_validator.py::test_version_single_line_matches_pyproject,tests/contract/test_checklist_validator.py::test_zero_write_side_effects,tests/contract/test_compile_propagation_order.py::test_manifest_and_compiled_faces_carry_feature_placeholder,tests/contract/test_expression_compatibility.py::test_c1_skill_inventory_is_frozen,tests/contract/test_expression_compatibility.py::test_c1_zero_new_commands,tests/contract/test_expression_compatibility.py::test_c5_non_wiring_files_keep_their_frozen_hashes,tests/contract/test_expression_compatibility.py::test_c5_untouchable_framework_paths_are_unchanged,tests/contract/test_expression_compatibility.py::test_c5_wiring_surface_is_closed,tests/contract/test_expression_compatibility.py::test_c6_feedback_step_edit_is_additive_single_line,tests/contract/test_expression_compatibility.py::test_c9_pre_completion_specs_stay_byte_identical,tests/contract/test_review_p1_recheck_waiver.py::test_create_checklist_calls_the_validator_with_json_evidence,tests/integration/test_store_layout_migration_us1_us2.py::test_dual_content_refuses_with_both_paths_and_leaves_both_trees,tests/integration/test_store_layout_migration_us3_us6.py::test_readonly_target_refuses_permission_denied_without_partial_success,tests/integration/test_store_layout_migration_us3_us6.py::test_residue_lists_every_remaining_path_and_deletes_nothing,tests/unit/test_validate_checklist.py::test_chk_contiguous_clean_sequence_passes,tests/unit/test_validate_checklist.py::test_chk_contiguous_duplicate_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_format_violations_report_each_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_missing_number_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_out_of_order_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_zero_items_exits_2,tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[../outside.txt:1],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:-1],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:0],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:4],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:abc],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/missing.py:1],tests/unit/test_validate_checklist.py::test_file_line_in_root_symlink_passes,tests/unit/test_validate_checklist.py::test_file_line_symlink_escaping_repo_root_is_error,tests/unit/test_validate_checklist.py::test_file_line_unresolvable_repo_root_degrades,tests/unit/test_validate_checklist.py::test_file_line_valid_reference_passes,tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Check],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Confirm],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Test],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Verify],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[vERIFY],tests/unit/test_validate_checklist.py::test_forbidden_leading_no_false_positive_for_checklist_prefix_and_questions,tests/unit/test_validate_checklist.py::test_help_aliases_and_version_single_line,tests/unit/test_validate_checklist.py::test_lint_credential_conflict_pairing_is_red,tests/unit/test_validate_checklist.py::test_lint_credential_consistent_pairing_is_green,tests/unit/test_validate_checklist.py::test_lint_credential_dangling_anchor_is_red,tests/unit/test_validate_checklist.py::test_lint_credential_non_triggered_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_credential_one_way_reference_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_consistent_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_modal_descriptive_sc_is_exempt,tests/unit/test_validate_checklist.py::test_lint_modal_fr_missing_modal_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_fr_sc_tier_mismatch_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_inline_code_span_examples_are_not_matched,tests/unit/test_validate_checklist.py::test_lint_modal_variant_is_red[Should],tests/unit/test_validate_checklist.py::test_lint_modal_variant_is_red[must],tests/unit/test_validate_checklist.py::test_lint_red_fixtures_emit_rule_named_findings_and_exit_1,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_condition_drift_is_red,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_consistent_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_quantifier_drift_is_red,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_subject_drift_is_red,tests/unit/test_validate_checklist.py::test_missing_checklist_file_exits_2,tests/unit/test_validate_checklist.py::test_module_closed_constants_values_and_single_assignment,tests/unit/test_validate_checklist.py::test_soft_cap_declaration_does_not_exempt_other_error_checks,tests/unit/test_validate_checklist.py::test_soft_cap_exactly_at_limit_needs_no_declaration,tests/unit/test_validate_checklist.py::test_soft_cap_over_with_valid_declaration_yields_no_finding,tests/unit/test_validate_checklist.py::test_soft_cap_over_without_declaration_is_warning_only,tests/unit/test_validate_checklist.py::test_structural_mode_checks_fixed_order,tests/unit/test_validate_checklist.py::test_traceability_all_anchor_forms_and_gap_markers_are_traceable,tests/unit/test_validate_checklist.py::test_traceability_dangling_anchor_is_error,tests/unit/test_validate_checklist.py::test_traceability_missing_requirements_exits_2,tests/unit/test_validate_checklist.py::test_traceability_ratio_79_percent_fails,tests/unit/test_validate_checklist.py::test_traceability_ratio_80_percent_passes,tests/unit/test_validate_checklist.py::test_unknown_option_exits_2,tests/unit/test_validate_checklist.py::test_zero_write_and_deterministic_repeated_output
red_run_evidence_path=.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt

# -- /speckit.implement results --

implementation_date=2026-12-16

# -- Smoke test record (exactly one per feature) --

smoke_command=env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py
smoke_exit_code=0
smoke_evidence_path=.specify/specs/127-deterministic-checklist-gate/test-evidence/smoke-2026-12-16.txt

## Success Criteria evaluation (T046)

SC-001_status=pass
SC-001_value=deterministic validator delivered and decidable: T037 new guards 77 passed (unit fixtures for chk-contiguous / traceability / forbidden-leading / file-line / soft-cap red+green, exit codes 0/1/2, help/version/unknown-option, zero-write, constants; contract CLI/JSON-schema/exit-code/determinism); T041 related suite 415 passed / 7 failed all in frozen baseline (comm -13 empty); smoke 77 passed rc 0
SC-001_note=final path: red/green fixtures + interface probes + unique test entrance
SC-001_evidence=test-evidence/us7-new-guards.txt; test-evidence/us7-related-suite.txt; test-evidence/us2-guard-run.txt; test-evidence/smoke-2026-12-16.txt

SC-002_status=pass
SC-002_value=three mechanical lints decidable via --lint: red/green fixtures and lint interface parity green (us3-guard-run 17 passed; us3-lint-interface 1 passed; T037 77 passed incl. lint fixtures and methodology rule narratives/example pairs); closed vocabularies/thresholds single definition = engine module constants, methodology cites path+constant name only
SC-002_note=final path: lint red/green fixtures + interface contract + owner page assertions
SC-002_evidence=test-evidence/us3-guard-run.txt; test-evidence/us3-lint-interface.txt; test-evidence/us4-guard-run.txt; test-evidence/us7-new-guards.txt

SC-003_status=pass
SC-003_value=template/methodology gaps closed: templates/checklist-template.md + mirror carry non-empty **Readers**:/**Reading scenario** declarations (template-reader-check reader=pass; 4 delete-line/clear-value mutation probes reader-declaration-missing exit 1); soft-cap convergence (**Overflow**: + SOFT_CAP_ITEMS, no second numeric hard cap) and rule/example narratives on shared/guidelines/checklist-methodology.md (+ mirror); guards green in T027 (4 passed) and T037 (77 passed); unit soft-cap fixtures green
SC-003_note=final path: reader face + mutation probes + owner page reflection
SC-003_evidence=test-evidence/template-reader-check.txt; test-evidence/us4-guard-run.txt; test-evidence/us7-new-guards.txt

SC-004_status=pass
SC-004_value=checklist workflow wiring: create-checklist calls validate-checklist.py with --json and records verdict/evidence path; boundary adjudicated in test-evidence/boundary-record.txt (pre-analyze --stage stays requirements/plan/tasks; driver checklist U4 pointer added); compiled create-checklist Wrap-up Run Determination line carries --feature <FEATURE>; compile-embeds --check 87 units zero drift; T033 subset 6 passed; T037/T041 green
SC-004_note=final path: wiring invocation + boundary record + compiled face propagation
SC-004_evidence=test-evidence/us5-guard-run.txt; test-evidence/boundary-record.txt; test-evidence/compiled-fanout.txt; test-evidence/us7-new-guards.txt

SC-005_status=pass
SC-005_value=adjacent repairs landed: skills/internal/sanitize-materials/SKILL.md (+ mirror) names /speckit.sanitize --lane layout in layout/migration guidance; src/specify_cli/__init__.py two unknown-residue refusal reasons and docs/reference/commands/migrate.md row point to the same literal; 3 pinned migration assertions + guard subset green (T036 5 passed; T041 related suite 415 passed / 7 baseline failures)
SC-005_note=supporting path: literal grep + guard tests + pinned migrations
SC-005_evidence=test-evidence/us6-guard-run.txt; test-evidence/us7-related-suite.txt

SC-006_status=pass
SC-006_value=distribution and mirror closure: compile-embeds --check 87 units zero drift (rc 0); regen-command-copies --check rc 0 (108 per-tool copies); sync-mirrors --check rc 0 six pairs byte-identical (141 scripts files); 7 touched source/mirror pairs cmp rc 0; fresh specify init fixture receives updated checklist-template.md, checklist-methodology.md and validate-checklist.py; fan-out enumeration guard green
SC-006_note=supporting path: three --check readings + cmp + fresh init fixture
SC-006_evidence=test-evidence/mirror-parity.txt; test-evidence/init-distribution.txt; test-evidence/compiled-fanout.txt; test-evidence/quickstart-run.md

SC-007_status=pass
SC-007_value=new guards green (77 passed); wider related guard suite after review-repair-r1: 12 modules (original 10 + tests/contract/test_stage_class_wiring.py + tests/contract/test_humanize_command_surface.py) 584 passed / 10 failed all within frozen baseline-failed.txt (285 entries), comm -13 empty (zero new failure names); byte pins re-measured same trip with no weakened assertions (test_stage_class_wiring.py BASELINE_SHA256 7 stage rows + docs UNCHANGED_SHA256; test_humanize_command_surface.py test_wc13_stage_class_pin_remeasured re-asserts the same pins; strip/sha assertion strength unchanged); seven affected pinned tests re-pinned same trip with no weakened assertions (5 T005-authored assertions green; 2 comment-only size refreshes); script-interface-check violations=0 for scripts/python/validate-checklist.py, its mirror and run-determination.py; existing validators untouched
SC-007_note=supporting path: name-level baseline comparison + pinned re-pin + script-interface reading
SC-007_evidence=test-evidence/us7-new-guards.txt; test-evidence/us7-repin.txt; test-evidence/us7-related-suite.txt; test-evidence/review-repair-r1-guard-run.txt; test-evidence/out-of-scope-preservation.txt

SC-008_status=pass
SC-008_value=commission verbatim: five **Input** quotes in requirements.md equal dispatch brief §1.1/§1.2 character-for-character (60/101/222/161/220 chars; ALL_VERBATIM True); requirements.md FR/SC/Input unchanged since requirements commit and untouched during implement (FR 28 / SC 9)
SC-008_note=supporting path: character-for-character comparison + unchanged diff
SC-008_evidence=test-evidence/verbatim-check.txt; test-evidence/verbatim-check-tasks.txt

SC-009_status=partial
SC-009_value=change set 415 = EAS-declared 292 + evidence-sink-class 96 + framework-stage-accounting 27; violations 0; literal allowed set 388; literal outside 27 all framework-stage-accounting (new stage records; 0 pre-existing paths changed outside allowed set); existing specs and historical checklists untouched; structural invariants hold (15 py syntax / 12 json parse clean, 0 added unexpanded placeholders, 87 compiled units + 108 copies + 60 mirrors consistent, 7/7 mirror cmp); scan-confirmation-gates total 30 / violations 0 (baseline 30, delta 0)
SC-009_note=supporting path honest reading: feature-authored face fully classified (violations 0); 27 framework stage-accounting paths (exec-quant records, feedback entries, closeout receipts, session records, observer instance registration, journal.md) sit outside the literal allowed set
SC-009_evidence=test-evidence/scope-closure.txt; test-evidence/out-of-scope-preservation.txt
SC-009_blocked_at=2026-12-16 (non-environment; SC-009 literal allowed set = EAS 292 members U evidence-sink path families (test-evidence/, checkpoints/, checklists/, coverage-baseline.txt, baseline-failed.txt) does not explicitly include framework stage-accounting records, driver observer instance registration, or observer journal.md)
SC-009_reduced_measurement=feature-authored product/evidence face (292 EAS + 96 evidence-sink) classified; violations 0; forbidden surfaces unchanged; structural invariants all hold; zero new daemon/service/linter-registry/second rule copy
SC-009_reduced_measurement_run=yes
SC-009_why_reduced_insufficient=reduced reading covers only the feature-authored face; the literal change set still contains 27 framework stage-accounting paths outside the literal allowed set (written by existing wrap-up/observer machinery), so the literal containment change_set minus allowed_set = empty does not hold for them
SC-009_unblock=owner revises requirements/plan/contract allowed-set definition to explicitly include or exclude framework stage-accounting / observer instance / journal paths, or a user ruling waives them; then recompute under the literal reading

## Joint acceptance (in-scope runtime-stack rows RS-007..RS-012)

RS-007_joint_acceptance=pass（checklist deterministic validator engine: unit fixtures + CLI/JSON contract + exit codes 0/1/2 green; T037 77 passed — us7-new-guards.txt / smoke-2026-12-16.txt）
RS-008_joint_acceptance=pass（three mechanical lint rules: red/green fixtures + interface parity green — us3-guard-run.txt / us3-lint-interface.txt / us7-new-guards.txt）
RS-009_joint_acceptance=pass（checklist template readers + pointer convergence: reader face pass + mutation red; template guards green — template-reader-check.txt / us4-guard-run.txt）
RS-010_joint_acceptance=pass（methodology owner page: soft-cap convergence + rule narratives + red/green examples; us4-guard-run 4 passed, T037 green — us4-guard-run.txt / us7-new-guards.txt）
RS-011_joint_acceptance=pass（create-checklist / sanitize-materials / driver wiring + boundary record + compiled fan-out: us5 6 passed, us6 5 passed — us5-guard-run.txt / us6-guard-run.txt / boundary-record.txt / compiled-fanout.txt）
RS-012_joint_acceptance=pass（targeted guards + affected pinned tests same-trip re-pin without weakening: related suite 415 passed / 7 baseline failures, comm -13 empty; 3 new modules 77 passed — us7-new-guards.txt / us7-repin.txt / us7-related-suite.txt）

## Stage evidence verification (T046)

Verified under .specify/specs/127-deterministic-checklist-gate/test-evidence/: seven stage jsonl files exist with E3 stage-status rows
(requirements.jsonl / clarify.jsonl / plan.jsonl / tasks.jsonl / checklist.jsonl / analyze.jsonl: 1 row each status=not-run-docs-only;
implement.jsonl: seq 1 E2 baseline row + stage-status rows for pkg1/pkg2/pkg3/pkg4 status=ran). Evidence files for all tasks exist and are non-empty.

## Completion Gate readings

**T047 — Completion Gate final re-validation (2026-12-16; tasks T001–T046 all [X]; closure rows T047/T048 exempt; commands from tasks.md § Completion Gate)**

### GATE-1 — targeted + related guard suite zero NEW failures

Command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_feedback_step_reference_form.py tests/contract/test_docs_step_injection.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py --names-out .specify/.tmp/127-pkg4-gate1-names.txt`

Reading:
```text
================= 7 failed, 415 passed, 576 warnings in 16.91s =================
# failed-name list written: .specify/.tmp/127-pkg4-gate1-names.txt (7 entries) passes=1
# exit_code: 1 (pytest failures pre-existing; every failed name present in frozen baseline)
$ LC_ALL=C comm -13 <(LC_ALL=C sort .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt) <(LC_ALL=C sort .specify/.tmp/127-pkg4-gate1-names.txt)
# (empty; gate1_comm_lines=0)
```
PASS — zero new failure names vs frozen baseline (285 names).

Review-repair-r1 wider related-suite re-reading (2026-12-16; F4 byte pins re-measured; GATE-1 module list updated to 12 modules = original 10 + `tests/contract/test_stage_class_wiring.py` + `tests/contract/test_humanize_command_surface.py`):

Command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_feedback_step_reference_form.py tests/contract/test_docs_step_injection.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py tests/contract/test_stage_class_wiring.py tests/contract/test_humanize_command_surface.py --names-out .specify/.tmp/127-review-repair-r1-names.txt`

Reading:
```text
================ 10 failed, 584 passed, 576 warnings in 12.92s =================
# failed-name list written: .specify/.tmp/127-review-repair-r1-names.txt (10 entries) passes=1
# exit_code: 1 (pytest failures pre-existing; every failed name present in frozen baseline)
$ LC_ALL=C comm -13 <(LC_ALL=C sort .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt) <(LC_ALL=C sort .specify/.tmp/127-review-repair-r1-names.txt)
# (empty; new_failures_count=0)
```
PASS — zero new failure names vs frozen baseline (285 names); full capture: `test-evidence/review-repair-r1-guard-run.txt`.

### GATE-2 — mirror obligations byte-identical

```text
$ python3 scripts/python/probe-utils.py --action compile-embeds --check
compile-embeds --check: 87 units, zero drift
rc=0
$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
rc=0 (six pairs byte-identical; six projection lines ok)
$ cmp scripts/python/validate-checklist.py .specify/scripts/python/validate-checklist.py          # rc 0
$ cmp scripts/python/run-determination.py .specify/scripts/python/run-determination.py            # rc 0
$ cmp templates/checklist-template.md .specify/templates/checklist-template.md                    # rc 0
$ cmp shared/guidelines/checklist-methodology.md .specify/shared/guidelines/checklist-methodology.md  # rc 0
$ cmp skills/internal/create-checklist/SKILL.md .specify/skills/internal/create-checklist/SKILL.md   # rc 0
$ cmp skills/internal/sanitize-materials/SKILL.md .specify/skills/internal/sanitize-materials/SKILL.md # rc 0
$ cmp skills/external/sdd-loop-driver/references/stage-prompts.md .specify/skills/sdd-loop-driver/references/stage-prompts.md  # rc 0
# cmp_all_rc=0
```
PASS — no NEW drift vs T001 pre-edit baseline; all seven touched pairs `cmp` rc 0.

### GATE-3 — no open/claimed task rows at the Pre-Status-Flip point

T047 reading with closure rows T047/T048 exempt:
```text
$ grep -cE '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md
2
$ grep -E '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md | grep -cvE 'T04[78] '
0
```
PASS — all task rows other than closure rows T047/T048 are `[X]` (zero open is NOT required at this step; T048 confirms the literal reading returns 0 before the flip).
T048 confirmation (candidate close-out tree): `$ grep -cE '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md` → 0 (all rows T001…T048 read `[X]`); SC-001…SC-009 status lines all present (9/9).

### GATE-4 — every final-path criterion pass + smoke record present

```text
$ grep -E '^SC-00[1-9]_status=' verification.md  -> 9/9 SC-001..SC-009 status lines present
final-path SC-001..SC-004 status readings -> pass (see § Success Criteria evaluation blocks above)
smoke record: command present once (count=1); exit code 0 present once (count=1); evidence path present once
ev = .specify/specs/127-deterministic-checklist-gate/test-evidence/smoke-2026-12-16.txt -> exists: True non-empty: True
```
PASS — final-path SC-001/SC-002/SC-003/SC-004 each `SC-NNN_status=pass`; exactly one smoke record with exit 0 and existing non-empty evidence file.

### GATE-5 — red-run record complete and valid

```text
$ awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/127-deterministic-checklist-gate/verification.md
# rc=0 (one labeled block; each of five keys exactly once; none outside)
(B) grep -cE '^red_run_exit_code=' == grep -cE '^red_run_exit_code=[1-9][0-9]*$'  -> 1 == 1
(C) grep -cE '^red_run_failing_count=' == grep -cE '^red_run_failing_count=[1-9][0-9]*$'  -> 1 == 1
(D) red_run_evidence_path=.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt -> test -s rc 0 (exists, non-empty)
(E) grep -cE '^red_run_command=' == grep -cE '^red_run_command=.+'  -> 1 == 1
names/count agreement: declared_count=88 names_entries=88 agreement=True sorted_dedup=True
label: tests/unit/test_validate_checklist.py + tests/contract/test_checklist_validator.py + tests/contract/test_checklist_gate.py + tests/contract/test_compile_propagation_order.py + tests/contract/test_review_p1_recheck_waiver.py + tests/contract/test_expression_compatibility.py + tests/integration/test_store_layout_migration_us1_us2.py + tests/integration/test_store_layout_migration_us3_us6.py (covers the same test set as the red-first capture)
```
PASS — red-run record complete, valid, count/names agree (88), evidence file exists and is non-empty.

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c
HARD_GATE_END_SHA=edcfc39c041164c5e3ee4dcf8162a5d6a941e0db
（`end` 已由驱动 U4 在收尾提交落账后重写为被校验收尾提交本身 `edcfc39c0`；其第一父 = `CLOSURE_READING_COMMIT` = `840f4cc74`。）
`base` 取本线 feature base `3152eaa21`（`requirements.md` 首次落盘提交 `4f3d4bfd0` 的基线参照物；`4f3d4bfd0` 的第一父提交为 observer 实例提交 `dee4b77db`，其第一父即 `3152eaa21`）。`end` 行由实现阶段在收尾提交中写入**收尾前的候选树**（即 `CLOSURE_READING_COMMIT`），由驱动 U4 在收尾提交落账后重写为该收尾提交本身并在 `base..end` 上复跑 `tests/contract/test_closure_hard_gate.py`（owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）。被测树的读数身份见 `test-evidence/stage-evidence-index.md`。
