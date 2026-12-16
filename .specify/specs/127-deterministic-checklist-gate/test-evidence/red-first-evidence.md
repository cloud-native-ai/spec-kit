# Red-first evidence — 127-deterministic-checklist-gate (implement PKG-1, T006)

**Date**: 2026-12-16
**Stage**: implement / Foundational (T006)
**Tree state**: pre-implementation (engine `scripts/python/validate-checklist.py` absent; template reader
lines, methodology convergence, skill wiring, driver pointer and migrate repair texts still absent;
only the T003/T004/T005 tests and the T001/T002 evidence exist).
**Raw capture**: `.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt`
(full command, full stdout+stderr, `exit_status=1`, captured in one run at the moment of observation).

## Red-run record — tests/unit/test_validate_checklist.py + tests/contract/test_checklist_validator.py + tests/contract/test_checklist_gate.py + tests/contract/test_compile_propagation_order.py + tests/contract/test_review_p1_recheck_waiver.py + tests/contract/test_expression_compatibility.py + tests/integration/test_store_layout_migration_us1_us2.py + tests/integration/test_store_layout_migration_us3_us6.py

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py
red_run_exit_code=1
red_run_failing_count=88
red_run_failing_names=tests/contract/test_checklist_gate.py::test_compiled_create_checklist_run_determination_carries_feature,tests/contract/test_checklist_gate.py::test_fresh_init_distribution_receives_updated_assets,tests/contract/test_checklist_gate.py::test_methodology_rule_narratives_and_example_pairs,tests/contract/test_checklist_gate.py::test_methodology_softcap_convergence,tests/contract/test_checklist_gate.py::test_migrate_refusal_reasons_and_docs_point_to_same_literal,tests/contract/test_checklist_gate.py::test_sanitize_materials_layout_guidance_names_repair_entry,tests/contract/test_checklist_gate.py::test_stage_prompts_deterministic_gates_has_checklist_u4_pointer,tests/contract/test_checklist_gate.py::test_template_and_mirror_carry_reader_declarations,tests/contract/test_checklist_gate.py::test_template_derived_checklist_reader_face_and_mutations,tests/contract/test_checklist_validator.py::test_checks_count_sum_and_status_mapping,tests/contract/test_checklist_validator.py::test_exit_codes_0_1_2,tests/contract/test_checklist_validator.py::test_help_four_labels_and_aliases,tests/contract/test_checklist_validator.py::test_human_output_isomorphic_with_json,tests/contract/test_checklist_validator.py::test_json_top_level_schema_strict,tests/contract/test_checklist_validator.py::test_lint_mode_selection_dedup_and_parity,tests/contract/test_checklist_validator.py::test_repeated_stdout_is_byte_identical,tests/contract/test_checklist_validator.py::test_repo_resolution_explicit_and_git_ancestor,tests/contract/test_checklist_validator.py::test_requirements_default_derivation_and_explicit_path,tests/contract/test_checklist_validator.py::test_softcap_over_cap_undeclared_is_warning_only,tests/contract/test_checklist_validator.py::test_undeclared_option_exits_2_before_action,tests/contract/test_checklist_validator.py::test_version_single_line_matches_pyproject,tests/contract/test_checklist_validator.py::test_zero_write_side_effects,tests/contract/test_compile_propagation_order.py::test_manifest_and_compiled_faces_carry_feature_placeholder,tests/contract/test_expression_compatibility.py::test_c1_skill_inventory_is_frozen,tests/contract/test_expression_compatibility.py::test_c1_zero_new_commands,tests/contract/test_expression_compatibility.py::test_c5_non_wiring_files_keep_their_frozen_hashes,tests/contract/test_expression_compatibility.py::test_c5_untouchable_framework_paths_are_unchanged,tests/contract/test_expression_compatibility.py::test_c5_wiring_surface_is_closed,tests/contract/test_expression_compatibility.py::test_c6_feedback_step_edit_is_additive_single_line,tests/contract/test_expression_compatibility.py::test_c9_pre_completion_specs_stay_byte_identical,tests/contract/test_review_p1_recheck_waiver.py::test_create_checklist_calls_the_validator_with_json_evidence,tests/integration/test_store_layout_migration_us1_us2.py::test_dual_content_refuses_with_both_paths_and_leaves_both_trees,tests/integration/test_store_layout_migration_us3_us6.py::test_readonly_target_refuses_permission_denied_without_partial_success,tests/integration/test_store_layout_migration_us3_us6.py::test_residue_lists_every_remaining_path_and_deletes_nothing,tests/unit/test_validate_checklist.py::test_chk_contiguous_clean_sequence_passes,tests/unit/test_validate_checklist.py::test_chk_contiguous_duplicate_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_format_violations_report_each_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_missing_number_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_out_of_order_reports_line,tests/unit/test_validate_checklist.py::test_chk_contiguous_zero_items_exits_2,tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[../outside.txt:1],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:-1],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:0],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:4],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/app.py:abc],tests/unit/test_validate_checklist.py::test_file_line_bad_references_are_errors[src/missing.py:1],tests/unit/test_validate_checklist.py::test_file_line_in_root_symlink_passes,tests/unit/test_validate_checklist.py::test_file_line_symlink_escaping_repo_root_is_error,tests/unit/test_validate_checklist.py::test_file_line_unresolvable_repo_root_degrades,tests/unit/test_validate_checklist.py::test_file_line_valid_reference_passes,tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Check],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Confirm],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Test],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[Verify],tests/unit/test_validate_checklist.py::test_forbidden_leading_hits_are_errors[vERIFY],tests/unit/test_validate_checklist.py::test_forbidden_leading_no_false_positive_for_checklist_prefix_and_questions,tests/unit/test_validate_checklist.py::test_help_aliases_and_version_single_line,tests/unit/test_validate_checklist.py::test_lint_credential_conflict_pairing_is_red,tests/unit/test_validate_checklist.py::test_lint_credential_consistent_pairing_is_green,tests/unit/test_validate_checklist.py::test_lint_credential_dangling_anchor_is_red,tests/unit/test_validate_checklist.py::test_lint_credential_non_triggered_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_credential_one_way_reference_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_consistent_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_modal_descriptive_sc_is_exempt,tests/unit/test_validate_checklist.py::test_lint_modal_fr_missing_modal_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_fr_sc_tier_mismatch_is_red,tests/unit/test_validate_checklist.py::test_lint_modal_inline_code_span_examples_are_not_matched,tests/unit/test_validate_checklist.py::test_lint_modal_variant_is_red[Should],tests/unit/test_validate_checklist.py::test_lint_modal_variant_is_red[must],tests/unit/test_validate_checklist.py::test_lint_red_fixtures_emit_rule_named_findings_and_exit_1,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_condition_drift_is_red,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_consistent_sample_is_green,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_quantifier_drift_is_red,tests/unit/test_validate_checklist.py::test_lint_scope_predicate_subject_drift_is_red,tests/unit/test_validate_checklist.py::test_missing_checklist_file_exits_2,tests/unit/test_validate_checklist.py::test_module_closed_constants_values_and_single_assignment,tests/unit/test_validate_checklist.py::test_soft_cap_declaration_does_not_exempt_other_error_checks,tests/unit/test_validate_checklist.py::test_soft_cap_exactly_at_limit_needs_no_declaration,tests/unit/test_validate_checklist.py::test_soft_cap_over_with_valid_declaration_yields_no_finding,tests/unit/test_validate_checklist.py::test_soft_cap_over_without_declaration_is_warning_only,tests/unit/test_validate_checklist.py::test_structural_mode_checks_fixed_order,tests/unit/test_validate_checklist.py::test_traceability_all_anchor_forms_and_gap_markers_are_traceable,tests/unit/test_validate_checklist.py::test_traceability_dangling_anchor_is_error,tests/unit/test_validate_checklist.py::test_traceability_missing_requirements_exits_2,tests/unit/test_validate_checklist.py::test_traceability_ratio_79_percent_fails,tests/unit/test_validate_checklist.py::test_traceability_ratio_80_percent_passes,tests/unit/test_validate_checklist.py::test_unknown_option_exits_2,tests/unit/test_validate_checklist.py::test_zero_write_and_deterministic_repeated_output
red_run_evidence_path=.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt

## Failure attribution (verified against the capture)

Runner summary: `88 failed, 28 passed, 576 warnings in 12.63s`, `exit_status=1`, zero collection
errors (`ERROR` lines = 0), no import/AttributeError/TypeError/regex/fixture exceptions.

- **54 `tests/unit/test_validate_checklist.py`** — every failure is the missing-subject assertion
  `AssertionError: missing validator engine: .../scripts/python/validate-checklist.py` (engine absent
  before T007).
- **13 `tests/contract/test_checklist_validator.py`** — every failure is the same missing-subject
  assertion `missing validator engine` (engine absent before T007).
- **9 `tests/contract/test_checklist_gate.py`** — each failure names its missing subject/marker:
  - `test_template_and_mirror_carry_reader_declarations` — `templates/checklist-template.md lacks a
    **Readers**: declaration ...` (C-24, before T023);
  - `test_template_derived_checklist_reader_face_and_mutations` — `doc-consistency-check --faces
    reader` reports `reader-declaration-missing` on the derived checklist (C-25, before T023);
  - `test_methodology_softcap_convergence` — `methodology must carry the **Overflow**: declaration
    syntax` (C-26, before T025/T026);
  - `test_methodology_rule_narratives_and_example_pairs` — `methodology must carry a headed rule
    narrative for 'chk-contiguous'` (C-27, before T026);
  - `test_compiled_create_checklist_run_determination_carries_feature` — `compiled create-checklist
    Run Determination line must carry --feature <FEATURE>` (C-33/C-34, before T028/T031);
  - `test_stage_prompts_deterministic_gates_has_checklist_u4_pointer` — `§ Deterministic Gates must
    carry a checklist U4 pointer line ...` (C-30, before T030);
  - `test_sanitize_materials_layout_guidance_names_repair_entry` — `Layout lane guidance must name
    '/speckit.sanitize --lane layout' ...` (C-35, before T034);
  - `test_migrate_refusal_reasons_and_docs_point_to_same_literal` — `the refusal reason starting
    'unknown-residue: the retired container holds ' must name the repair entry ...` (C-36, before
    T035);
  - `test_fresh_init_distribution_receives_updated_assets` — `fresh init template lacks a non-empty
    'Readers' declaration` (C-31, before T023/T025/T040).
  The tenth gate test `test_fanout_enumeration_matches_banner_and_regen_dirs` is a pre-existing
  invariant guard and passed in this red run (28 passed include it).
- **1 `tests/contract/test_compile_propagation_order.py::test_manifest_and_compiled_faces_carry_feature_placeholder`**
  — `ARG_MANIFEST['determine']['source'] must carry --feature (C-33)` (manifest entry absent before
  T031).
- **1 `tests/contract/test_review_p1_recheck_waiver.py::test_create_checklist_calls_the_validator_with_json_evidence`**
  — `create-checklist MUST invoke .specify/scripts/python/validate-checklist.py after generation
  (C-28)` (validator call absent before T028).
- **1 `tests/integration/test_store_layout_migration_us1_us2.py::test_dual_content_refuses_with_both_paths_and_leaves_both_trees`**
  — `the unknown-residue refusal must name the repair entry (C-36)` (literal absent before T035).
- **2 `tests/integration/test_store_layout_migration_us3_us6.py`** (`test_residue_lists_every_remaining_path_and_deletes_nothing`,
  `test_readonly_target_refuses_permission_denied_without_partial_success`) — same missing repair
  entry literal assertion.
- **7 `tests/contract/test_expression_compatibility.py` failures are pre-existing baseline failures**:
  all 7 failing names are already present in the frozen implement-entry baseline
  `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` (their failure reasons are
  the inherited baseline defect recorded as C-D1 in `research.md`: the 069a hash-manifest path moved
  to `.specify/archive/specs/` and the 069a roster drift predates this feature). No new failure name
  was introduced by the T005-authored allowance entry (`ALLOWED_POST_BASELINE_CHANGES["skills/internal/create-checklist/SKILL.md"]`);
  that assertion lives in `test_c5_non_wiring_files_keep_their_frozen_hashes` and is evaluated once
  the inherited baseline defect is lifted (out of scope per C-D1).

Zero-new-failure check form (owner: implement-feature § Test runs): `comm -13 <spec-dir>/baseline-failed.txt
<post-suite-failed-names.txt>` — in this red run the 81 new failing names are the expected new
assertions; the 7 remaining failures are baseline-internal.
