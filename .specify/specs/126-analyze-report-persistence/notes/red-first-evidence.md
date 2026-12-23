# Red-first evidence — 2026-12-23 (T004)

**Run**: the guard module `tests/contract/test_analyze_report_persistence.py` was run
before any implementation or content edit, on the tree where the owner page, checker
script and wiring edits are still absent. Every failure reason is a missing-subject
assertion (`artifact missing: ...`); no import, regex or fixture error occurred.

- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py`
- exit: 1
- failing count: 37
- passing count: 2 (`test_c33_eas_drift_guard_literal_pin`, `test_existing_protected_guard_pins_preserved`)
- failing names (sorted, de-duplicated):
  ```text
  tests/contract/test_analyze_report_persistence.py::test_c01_c02_c03_owner_carrier_rules
  tests/contract/test_analyze_report_persistence.py::test_c04_missing_carrier_is_never_read_as_zero_finding
  tests/contract/test_analyze_report_persistence.py::test_c05_c06_checker_leaves_analysis_artifacts_unchanged
  tests/contract/test_analyze_report_persistence.py::test_c05_owner_read_only_boundary_rules
  tests/contract/test_analyze_report_persistence.py::test_c06_owner_proof_timing_rules
  tests/contract/test_analyze_report_persistence.py::test_c07_c08_c09_c10_owner_ledger_rules
  tests/contract/test_analyze_report_persistence.py::test_c07_id_shape_uniqueness_and_dup_id
  tests/contract/test_analyze_report_persistence.py::test_c08_minimal_fields_and_conditional_requirements
  tests/contract/test_analyze_report_persistence.py::test_c09_locus_grammar_invalid_forms
  tests/contract/test_analyze_report_persistence.py::test_c10_disposition_closed_set_and_reason
  tests/contract/test_analyze_report_persistence.py::test_c11_c12_c13_owner_cross_round_rules
  tests/contract/test_analyze_report_persistence.py::test_c11_c18_authority_verbatim_stale_and_reanchor
  tests/contract/test_analyze_report_persistence.py::test_c11_c18_no_authority_branch_unverified_and_first_authority
  tests/contract/test_analyze_report_persistence.py::test_c11_cross_round_negatives
  tests/contract/test_analyze_report_persistence.py::test_c11_retained_rejected_excluded_and_no_digest_required
  tests/contract/test_analyze_report_persistence.py::test_c11_two_round_id_continuity_and_closed_row_retention
  tests/contract/test_analyze_report_persistence.py::test_c12_c_h_only_residue_row_set_equality
  tests/contract/test_analyze_report_persistence.py::test_c13_delta_buckets_disjoint_and_new_fixed_only_new
  tests/contract/test_analyze_report_persistence.py::test_c14_c15_owner_round_record_rules
  tests/contract/test_analyze_report_persistence.py::test_c14_round_json_required_fields_and_incremental_persistence
  tests/contract/test_analyze_report_persistence.py::test_c15_prior_round_directory_bytes_unchanged
  tests/contract/test_analyze_report_persistence.py::test_c16_c17_digest_schema_and_match
  tests/contract/test_analyze_report_persistence.py::test_c18_digest_missing_and_invalid_entries
  tests/contract/test_analyze_report_persistence.py::test_c18_digest_stale_variants
  tests/contract/test_analyze_report_persistence.py::test_c19_checker_defaults_and_input_errors
  tests/contract/test_analyze_report_persistence.py::test_c19_checker_help_version_and_unknown_option
  tests/contract/test_analyze_report_persistence.py::test_c28_a_report_and_ledger_four_files_parseable
  tests/contract/test_analyze_report_persistence.py::test_c28_a_zero_finding_round_persists_explicit_verdict
  tests/contract/test_analyze_report_persistence.py::test_fr020_d_coverage_command_form_and_stale_count_zero
  tests/contract/test_analyze_report_persistence.py::test_fr020_e_fresh_init_distribution
  tests/contract/test_analyze_report_persistence.py::test_fr020_e_owner_single_definition_point
  tests/contract/test_analyze_report_persistence.py::test_fr020_e_pointer_list_and_consumer_pointers
  tests/contract/test_analyze_report_persistence.py::test_structure_checker_mirror_byte_identical
  tests/contract/test_analyze_report_persistence.py::test_structure_driver_pointer_and_docs_alignment
  tests/contract/test_analyze_report_persistence.py::test_structure_framework_map_and_pinned_literals
  tests/contract/test_analyze_report_persistence.py::test_structure_mirrors_and_command_copies_clean
  tests/contract/test_analyze_report_persistence.py::test_structure_owner_mirror_byte_identical
  ```
- raw capture (command, complete output, exit status):
  `.specify/specs/126-analyze-report-persistence/test-evidence/red-first-2026-12-16.txt`
- pointer copy for pkg1 gate: `.specify/specs/126-analyze-report-persistence/test-evidence/red-run-pkg1.txt`
