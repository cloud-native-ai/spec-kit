# Red-First Evidence — 136-sdd-loop-efficiency (T043)

- **Date**: 2026-12-23 (UTC 2026-12-22)
- **Line / Run / Attempt**: `136-sdd-loop-efficiency` / `r20261222T154500Z-136a` / `implement-wp08`
- **Rule**: captured red runs from the implementation packages before their owner/test-production edits; each block uses the Verification Vocabulary grammar (`## Red-run record — <label>` plus the five keys, each exactly once). Raw captures live under `test-evidence/us{1..5}-red-run.txt`.
- **Note on `red_run_failing_names`**: node ids are written as `<test-file>::<test-name>` (sorted, de-duplicated, comma-separated). For direction 2 the raw capture records the module path in its `Command:` line and the 11 test function names as bullets; each node id's function suffix appears verbatim in `us2-red-run.txt`.

## Red-run record — tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py (direction 1, T007)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q
red_run_exit_code=1
red_run_failing_count=7
red_run_failing_names=tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_a_bans_fragmented_shell_reads_and_prefers_batch_tools, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_b_merges_same_batch_read_only_checks_into_one_call, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_c_reads_needed_ranges_not_whole_file_reposts, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_d_runs_one_gate_after_batched_writes, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd03_pointer_line_keeps_c11_self_containment_adjacency, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd03_source_pointer_names_summary_first_and_escalation_ladder_no_threshold, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd04_adjacent_surfaces_point_at_the_owner
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-red-run.txt

- Raw capture reading: `7 failed, 3 passed in 0.10s`; failures are the missing PD-02(a)–(d) discipline lines, the missing token-efficiency pointer (PD-03), and the missing adjacent-surface pointer (PD-04).

## Red-run record — tests/contract/test_sdd_loop_driver_context_budget.py (direction 2, T013)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q
red_run_exit_code=1
red_run_failing_count=11
red_run_failing_names=tests/contract/test_sdd_loop_driver_context_budget.py::test_cb01_detailed_owner_and_skill_runtime_pointer, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb02_forbidden_whole_file_reads, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb03_summary_only_sources_and_threshold_pointer, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb04_projection_recovery, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb05_threshold_80_single_owner_literal, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb06_client_neutral_trigger_and_boundary_cadence, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb07_handoff_keys_and_machine_fence, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb08_check_spine_call_point_before_reentry_required, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb09_reentry_reuses_existing_channel_and_preserves_running_work, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb10_reentry_required_not_stalled_and_conflict_scope, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb11_late_or_detached_watcher_rederivation
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-red-run.txt

- Raw capture reading: `11 failed, 15 passed`; failures are the pre-edit CB-01…CB-11 clause assertions; the 15 passed are the real `loop-state.py` fixture tests (complete handoff `check-spine` rc 0 pass; missing/non-spine keys rc 1; snapshot/recover zero-write).

## Red-run record — tests/unit/test_wp_gate.py + tests/contract/test_sdd_loop_driver_wp_gate.py + tests/contract/test_sdd_loop_driver_wp_coordination.py + tests/contract/test_concurrency_high_order.py (direction 3 WG-19, T020)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py -q
red_run_exit_code=1
red_run_failing_count=21
red_run_failing_names=tests/contract/test_concurrency_high_order.py::test_parallel_admission_contract_on_the_live_tree, tests/contract/test_concurrency_high_order.py::test_presenting_serial_as_concurrent_turns_the_judgement_red, tests/contract/test_concurrency_high_order.py::test_reverting_parallel_admission_turns_the_judgement_red, tests/contract/test_concurrency_high_order.py::test_truthful_execution_shape_c074_preserved, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_missing_fact_exits_two, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_rejects_shared_tree_without_reason, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_reports_in_preflight, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_owner_projection_parallel_admission_and_truthful_shape, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_owner_projection_section12_wg19_and_section15_merge_verifier, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_contract_title_clause_and_exit_taxonomy, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_invalid_reason_or_evidence_rejects[empty-evidence], tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_invalid_reason_or_evidence_rejects[out-of-set-code], tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_missing_fact_exits_two_on_candidate_pair, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_preflight_reports_serial_unjustified, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_reads_closed_set_without_a_second_code_literal, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_shared_tree_without_reason_rejects_with_serial_unjustified, tests/unit/test_wp_gate.py::test_wg19_empty_reason_evidence_rejects, tests/unit/test_wp_gate.py::test_wg19_missing_serial_reason_fact_exits_two, tests/unit/test_wp_gate.py::test_wg19_non_string_reason_code_rejects, tests/unit/test_wp_gate.py::test_wg19_out_of_set_reason_code_rejects, tests/unit/test_wp_gate.py::test_wg19_shared_tree_without_reason_rejects_serial_unjustified
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-red-run.txt

- Raw capture reading: `21 failed, 225 passed, 8 warnings in 1.01s`; all failures are the named WG-19 / direction-3 admission guards (WG-19 not yet implemented; F-22 worktree fixture already passed).

## Red-run record — tests/contract/test_sdd_loop_driver_package_merge.py (direction 3 US4, T027)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_package_merge.py -q
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/contract/test_sdd_loop_driver_package_merge.py::test_pa10_owner_section13_and_section15_carry_merge_and_verifier_rules
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-red-run.txt

- Raw capture reading: `1 failed, 28 passed in 0.09s`; the failing test is the §13/§15 owner-rule guard (merge tokens absent before the owner edit); the 28 passed are the test-only merge-model and verdict fixtures.

## Red-run record — tests/contract/test_sdd_loop_driver_test_invocation_convention.py (direction 4, T031)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q
red_run_exit_code=1
red_run_failing_count=19
red_run_failing_names=tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_01_owner_carries_no_drift_issues, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_01_owner_section_2_9_exists_and_is_named, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_carries_all_operative_tokens, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_forbids_new_parameters_full_suite_under_targeted_name_and_downgrade, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_keeps_full_slots_default_parallel_without_worker_flag, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_maps_general_targeted_small_set_to_workers_4, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_maps_single_node_or_file_to_serial, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_03_owner_2_9_states_runner_parameter_reality, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_coordinator_workflow_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_create_tasks_guidance_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_executor_workflow_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_implement_feature_test_runs_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[agents/sdd-implement-coordinator.agent.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[agents/sdd-implement-executor.agent.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[skills/internal/create-tasks/SKILL.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[skills/internal/implement-feature/SKILL.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_owner_missing_section_turns_guard_red, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_owner_missing_workers_token_turns_guard_red, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_10_owner_2_9_and_caller_projections_are_client_neutral
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-red-run.txt

- Raw capture reading: `19 failed, 5 passed in 0.16s`; failures are the missing §2.9 owner subsection, missing 5-caller tokens/pointers, and §2.9-dependent mutation-sensitivity tests; the 5 passed are the pre-existing projected stage-prompts/bare-interpreter guards.
