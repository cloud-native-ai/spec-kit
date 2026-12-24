# Red-first Evidence — Feature 139 (implement pkg1)

**Date**: 2026-12-24
**Stage**: implement (pkg1, T007 red-run barrier)
**Run ID**: r20261224T151500Z-139a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/139-efficiency-retrospective`

Both red runs were executed after T005/T006 (new guard + re-pin) and before any implementation edit (T008 onwards); each raw capture holds the command, its complete output and its exit status captured at run time.

## Red-run record — tests/contract/test_retrospective_closure_contract.py (new guard T005)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_retrospective_closure_contract.py --serial
red_run_exit_code=1
red_run_failing_count=18
red_run_failing_names=tests/contract/test_retrospective_closure_contract.py::test_clue_record_invalid_subclaim_missing_and_outcome_mutation, tests/contract/test_retrospective_closure_contract.py::test_concurrency_single_unit_rejected_and_multi_unit_accepted, tests/contract/test_retrospective_closure_contract.py::test_delivery_index_missing_segment_or_unresolvable_path, tests/contract/test_retrospective_closure_contract.py::test_framework_map_retrospective_registration_row_shape_and_neutrality, tests/contract/test_retrospective_closure_contract.py::test_record_gap_invalid_and_gap_list_mismatch, tests/contract/test_retrospective_closure_contract.py::test_record_json_field_key_and_domain_invalid, tests/contract/test_retrospective_closure_contract.py::test_record_pairing_and_pointer_invalid, tests/contract/test_retrospective_closure_contract.py::test_record_runtime_evidence_invalid_static_source_rejected, tests/contract/test_retrospective_closure_contract.py::test_reexam_not_triggered_placeholder_deleted_blocks, tests/contract/test_retrospective_closure_contract.py::test_reexam_triggered_empty_evidence_and_feasibility_mutation, tests/contract/test_retrospective_closure_contract.py::test_repair_index_and_entry_set_mismatch, tests/contract/test_retrospective_closure_contract.py::test_routing_branch_status_invalid_and_missing_reason, tests/contract/test_retrospective_closure_contract.py::test_routing_tampered_disposition_reports_recompute_mismatch, tests/contract/test_retrospective_closure_contract.py::test_scope_domain_invalid_and_spec_without_records, tests/contract/test_retrospective_closure_contract.py::test_scope_table_malformed_and_count_mismatch, tests/contract/test_retrospective_closure_contract.py::test_script_interface_help_version_and_unknown_option, tests/contract/test_retrospective_closure_contract.py::test_script_owner_domain_mutation_flips_decision_and_no_embedded_closed_sets, tests/contract/test_retrospective_closure_contract.py::test_script_valid_bundle_passes_with_all_deliverable_segments
red_run_evidence_path=.specify/specs/139-efficiency-retrospective/test-evidence/red-run-new-guard.txt

## Red-run record — tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows (re-pinned test T006)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows --serial
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows
red_run_evidence_path=.specify/specs/139-efficiency-retrospective/test-evidence/red-run-repinned-framework-map.txt
