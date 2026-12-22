# Verification Log — 135-path-time-positioning

<!--
  Seeded from .specify/templates/verification-log-template.md at implement entry (PKG-1, 2026-12-22).
  The key=value block is the record; the shape and vocabulary are owned by
  shared/workflow/acceptance-hardening.md § Verification Vocabulary.
  PKG-1 records the implement entry baseline and the T010 red-run record; SC statuses are closed at T086.
-->

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=ad0130a15034d2949841f56586e26082b82babadc83
baseline_date=2026-12-22
baseline_branch=135-path-time-positioning
baseline_tree_clean=dirty
# Entry-baseline note: git status --porcelain at capture showed only `?? .specify/specs/135-path-time-positioning/journal.md`
# (observer-owned; never read/written/committed by this line) — honest capture reads `dirty`.

baseline_fr_count=23
baseline_sc_count=10
baseline_clause_count=62
baseline_eas_member_count=74
baseline_contract_yaml_lines=121
baseline_declaration_facts_count=52
baseline_framework_map_lines=81
baseline_skill_md_count=61

# -- /speckit.implement results --

implementation_date=2026-12-22
post_change_commit=pending (implement stage in progress; PKG-1 does not close the feature)

post_change_package=pkg1 (T001–T011: Setup + Foundational tests/red-run/baseline)

# -- Success Criteria evaluation (closed at T086) --

SC-001_status=unknown
SC-001_value=pending (PKG-1: owner guard authored; implementation not yet landed)
SC-001_note=Measured at implement close (T086); PKG-1 authored tests/contract/test_path_time_positioning_owner.py only.

SC-002_status=unknown
SC-002_value=pending (PKG-1: grammar guard authored; implementation not yet landed)
SC-002_note=Measured at implement close (T086); PKG-1 authored tests/contract/test_path_time_positioning_grammar.py only.

SC-003_status=unknown
SC-003_value=pending (PKG-1: engine guard authored; engine not yet landed)
SC-003_note=Measured at implement close (T086); PKG-1 authored tests/contract/test_path_time_positioning_engine.py only.

SC-004_status=unknown
SC-004_value=pending (PKG-1: engine guard authored; engine not yet landed)
SC-004_note=Measured at implement close (T086); PKG-1 authored tests/contract/test_path_time_positioning_engine.py only.

SC-005_status=unknown
SC-005_value=pending (PKG-1: owner/wiring guards authored; implementation not yet landed)
SC-005_note=Measured at implement close (T086).

SC-006_status=unknown
SC-006_value=pending (PKG-1: wiring/init guards authored; implementation not yet landed)
SC-006_note=Measured at implement close (T086).

SC-007_status=unknown
SC-007_value=pending (PKG-1: declarations/wiring/init guards authored; implementation not yet landed)
SC-007_note=Measured at implement close (T086).

SC-008_status=unknown
SC-008_value=pending (PKG-1: red-first run and implement-entry failure-name baseline captured)
SC-008_note=Measured at implement close (T086).

SC-009_status=unknown
SC-009_value=pending (PKG-1: wiring/init guards authored; docs-sync/glossary at T087)
SC-009_note=Measured at implement close (T086).

SC-010_status=unknown
SC-010_value=pending (PKG-1: T003 verbatim re-check PASS; scope closure at T088)
SC-010_note=Measured at implement close (T086); **Input** re-verified byte-identical at T003.

# -- Declared-branch traceability reading --

declared_branch_counts=not-evaluated (implement stage in progress; re-derived at Completion Gate T090)
declared_branch_untraceable=none
declared_branch_inventory=none

# -- Joint acceptance (in-scope runtime-stack rows) --

RS-001_joint_acceptance=unknown
RS-002_joint_acceptance=unknown
RS-003_joint_acceptance=unknown
RS-004_joint_acceptance=unknown

# -- Deferred tasks (mirrors `[~]` rows in tasks.md) --

deferred_tasks=
deferred_reason_summary=none

# -- Free-form notes --

notes=PKG-1 records: T001 pre-change measurements (notes/pre-change-measurements.md), T002 coverage baseline/accounting, T003 verbatim re-check, T004–T009 six guard modules authored, T010 red-first run, T011 implement-entry failure-name baseline.

## Red-run record — 135-path-time-positioning
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_owner.py tests/contract/test_path_time_positioning_grammar.py tests/contract/test_path_time_positioning_engine.py tests/contract/test_path_time_positioning_declarations.py tests/contract/test_path_time_positioning_wiring.py tests/integration/test_path_time_positioning_init.py
red_run_exit_code=1
red_run_failing_count=55
red_run_failing_names=tests/contract/test_path_time_positioning_declarations.py::test_contract_yaml_exact_keys_and_mirror_parity,tests/contract/test_path_time_positioning_declarations.py::test_fact_schema_keys_and_members,tests/contract/test_path_time_positioning_declarations.py::test_fact_tamper_and_drift_counterexamples,tests/contract/test_path_time_positioning_declarations.py::test_registration_line_append_only_and_reader_reads,tests/contract/test_path_time_positioning_engine.py::test_batch_ordering_duplicates_and_empty_input,tests/contract/test_path_time_positioning_engine.py::test_cli_flags_option_matrix_help_version_unknown_option,tests/contract/test_path_time_positioning_engine.py::test_closed_result_label_emission_eleven_categories,tests/contract/test_path_time_positioning_engine.py::test_declaration_fact_startup_validation,tests/contract/test_path_time_positioning_engine.py::test_double_run_determinism_and_environment_independence,tests/contract/test_path_time_positioning_engine.py::test_engine_guard_red_fixture_on_failure_categories,tests/contract/test_path_time_positioning_engine.py::test_error_message_templates,tests/contract/test_path_time_positioning_engine.py::test_exit_codes_and_priority,tests/contract/test_path_time_positioning_engine.py::test_explicit_repo_nested_worktree_bare_shallow,tests/contract/test_path_time_positioning_engine.py::test_fail_closed_error_handling,tests/contract/test_path_time_positioning_engine.py::test_json_and_text_output_schemas,tests/contract/test_path_time_positioning_engine.py::test_no_state_explicit_invocation,tests/contract/test_path_time_positioning_engine.py::test_read_only_zero_write_offline_probe,tests/contract/test_path_time_positioning_engine.py::test_rename_case_unicode_unsafe_path_and_not_a_file,tests/contract/test_path_time_positioning_engine.py::test_repository_discovery_and_environment_results,tests/contract/test_path_time_positioning_engine.py::test_single_entry_four_actions,tests/contract/test_path_time_positioning_engine.py::test_structured_input_validation_and_error_partition,tests/contract/test_path_time_positioning_engine.py::test_time_normalization_and_object_type_fixtures,tests/contract/test_path_time_positioning_engine.py::test_workspace_observation_four_values,tests/contract/test_path_time_positioning_grammar.py::test_anchor_syntax_invalid_locator_cases,tests/contract/test_path_time_positioning_grammar.py::test_canonical_form_and_segmentation,tests/contract/test_path_time_positioning_grammar.py::test_closed_escaping_and_literal_characters,tests/contract/test_path_time_positioning_grammar.py::test_content_identity_text_absence_and_structured_cases,tests/contract/test_path_time_positioning_grammar.py::test_grammar_guard_red_fixture_on_illegal_inputs,tests/contract/test_path_time_positioning_grammar.py::test_heading_anchor_matches_pin_audit,tests/contract/test_path_time_positioning_grammar.py::test_line_anchor_resolution_semantics,tests/contract/test_path_time_positioning_grammar.py::test_parse_format_roundtrip_and_format_rejections,tests/contract/test_path_time_positioning_grammar.py::test_path_safety_rejections,tests/contract/test_path_time_positioning_grammar.py::test_pin_audit_compatibility_unchanged,tests/contract/test_path_time_positioning_grammar.py::test_symbol_anchor_and_binary_non_utf8,tests/contract/test_path_time_positioning_grammar.py::test_time_variant_classification_and_rejected_expressions,tests/contract/test_path_time_positioning_owner.py::test_adjacent_concept_boundary_table_13_rows,tests/contract/test_path_time_positioning_owner.py::test_adoption_classification_table_14_rows,tests/contract/test_path_time_positioning_owner.py::test_existing_owners_immutable_and_no_second_definition,tests/contract/test_path_time_positioning_owner.py::test_live_vs_time_frozen_criteria_and_forms,tests/contract/test_path_time_positioning_owner.py::test_owner_chapter_structure_and_fact_groups,tests/contract/test_path_time_positioning_owner.py::test_owner_doc_ownership_and_definition,tests/contract/test_path_time_positioning_owner.py::test_owner_guard_red_fixture_on_mutated_copy,tests/contract/test_path_time_positioning_owner.py::test_writing_discipline_and_no_new_instructions_section,tests/contract/test_path_time_positioning_wiring.py::test_agent_templates_no_direct_time_frozen_content_claims,tests/contract/test_path_time_positioning_wiring.py::test_carrier_family_coverage_and_pointer_only_boundary,tests/contract/test_path_time_positioning_wiring.py::test_command_template_pointer_wiring_and_per_tool_copies,tests/contract/test_path_time_positioning_wiring.py::test_dual_identity_mirrors_and_distribution,tests/contract/test_path_time_positioning_wiring.py::test_existing_owners_and_existing_carriers_compatible,tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows,tests/contract/test_path_time_positioning_wiring.py::test_shared_workflow_pointer_wiring_anchors,tests/contract/test_path_time_positioning_wiring.py::test_skill_pointer_wiring_ten_skills,tests/contract/test_path_time_positioning_wiring.py::test_writing_discipline_and_client_neutrality,tests/integration/test_path_time_positioning_init.py::test_fresh_init_mirrors_byte_identical,tests/integration/test_path_time_positioning_init.py::test_fresh_init_per_tool_command_copies_include_pointer,tests/integration/test_path_time_positioning_init.py::test_fresh_init_receives_owner_fact_engine_and_updated_surfaces
red_run_evidence_path=.specify/specs/135-path-time-positioning/test-evidence/red-first-2026-12-22.txt
