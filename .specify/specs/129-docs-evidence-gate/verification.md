# Verification Log — 129-docs-evidence-gate

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=ad7785b3d7415c0151057b8d2281424996248c27
baseline_date=2026-12-16
baseline_branch=129-docs-evidence-gate
baseline_tree_clean=clean

# -- /speckit.implement results --

implementation_date=2026-12-16
post_change_commit=pending-pkg4

# -- Red-run record (labeled blocks; exactly when the feature claims red-first) --

## Red-run record — tests/contract/test_docs_evidence_gate.py (C-25 guard suite, implement entry red run)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py
red_run_exit_code=1
red_run_failing_count=23
red_run_failing_names=tests/contract/test_docs_evidence_gate.py::test_c25a_inline_code_only_marker_produces_no_finding,tests/contract/test_docs_evidence_gate.py::test_c25a_prose_offset_after_earlier_inline_code_marker,tests/contract/test_docs_evidence_gate.py::test_c25b_same_day_before_after_commit_parity,tests/contract/test_docs_evidence_gate.py::test_c25b_untracked_fresh_passes_with_head_baseline,tests/contract/test_docs_evidence_gate.py::test_c25b_untracked_stale_reports_as_of_stale,tests/contract/test_docs_evidence_gate.py::test_c25c_content_pointer_content_sequence,tests/contract/test_docs_evidence_gate.py::test_c25d_allow_special_flows_through_classification,tests/contract/test_docs_evidence_gate.py::test_c25d_fixed_violation_leaves_stale_entry_visible,tests/contract/test_docs_evidence_gate.py::test_c25d_identity_change_is_new_and_old_entry_stale,tests/contract/test_docs_evidence_gate.py::test_c25d_missing_and_malformed_baseline_input_errors,tests/contract/test_docs_evidence_gate.py::test_c25d_new_violation_reported_exit_one,tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_initial_freeze,tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_lifecycle_note_and_idempotence,tests/contract/test_docs_evidence_gate.py::test_c25d_validate_with_baseline_known_exit_zero,tests/contract/test_docs_evidence_gate.py::test_c25e_gate_then_commit_end_to_end,tests/contract/test_docs_evidence_gate.py::test_c25e_new_out_of_baseline_structure_violation_fails_gate,tests/contract/test_docs_evidence_gate.py::test_c25e_stale_and_malformed_annotation_fail_gate,tests/contract/test_docs_evidence_gate.py::test_c25f_docs_utils_accepts_update_baseline_action,tests/contract/test_docs_evidence_gate.py::test_c25f_docs_utils_help_advertises_baseline_and_note,tests/contract/test_docs_evidence_gate.py::test_c25f_flag_scope_baseline_and_note,tests/contract/test_docs_evidence_gate.py::test_c25g_rule_sentences_owned_by_expression_gates,tests/contract/test_docs_evidence_gate.py::test_c25g_validate_baseline_definition_points_owned_by_docs_utils_side,tests/contract/test_docs_evidence_gate.py::test_c25h_source_and_mirror_shapes_agree
red_run_evidence_path=.specify/specs/129-docs-evidence-gate/test-evidence/red-first-2026-12-16.txt

# -- Success Criteria evaluation (seeded unknown at T005; final closure in T034) --

SC-001_status=unknown
SC-001_value=not-measured-in-pkg1
SC-001_note=seed row from T005; final status recorded in T034

SC-002_status=unknown
SC-002_value=not-measured-in-pkg1
SC-002_note=seed row from T005; final status recorded in T034

SC-003_status=unknown
SC-003_value=not-measured-in-pkg1
SC-003_note=seed row from T005; final status recorded in T034

SC-004_status=unknown
SC-004_value=not-measured-in-pkg1
SC-004_note=seed row from T005; final status recorded in T034

SC-005_status=unknown
SC-005_value=not-measured-in-pkg1
SC-005_note=seed row from T005; final status recorded in T034

SC-006_status=unknown
SC-006_value=not-measured-in-pkg1
SC-006_note=seed row from T005; final status recorded in T034

SC-007_status=unknown
SC-007_value=not-measured-in-pkg1
SC-007_note=seed row from T005; final status recorded in T034

SC-008_status=unknown
SC-008_value=not-measured-in-pkg1
SC-008_note=seed row from T005; final status recorded in T034

SC-009_status=unknown
SC-009_value=not-measured-in-pkg1
SC-009_note=seed row from T005; final status recorded in T034

SC-010_status=unknown
SC-010_value=not-measured-in-pkg1
SC-010_note=seed row from T005; final status recorded in T034
