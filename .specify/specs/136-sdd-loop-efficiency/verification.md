# Verification — 136-sdd-loop-efficiency

<!-- Populated during implement (spec-side drafting proxy implement-wp08, T042–T046).
     Contract note: tasks.md is NOT edited by this package (driver marks T042–T046 [x]
     after the independent verifier and closes T047); this file records the
     verification evidence and Completion Gate readings for that close-out. -->

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d
baseline_date=2026-12-23
baseline_branch=136-sdd-loop-efficiency
baseline_tree_clean=dirty
baseline_note=implement PKG-0 entry HEAD; git status --porcelain carried only untracked observer .specify/specs/136-sdd-loop-efficiency/journal.md (not part of any package; never staged)

# -- Red-run record (labeled blocks; five blocks, one per red-first test set) --

## Red-run record — tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py (direction 1, T007)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q
red_run_exit_code=1
red_run_failing_count=7
red_run_failing_names=tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_a_bans_fragmented_shell_reads_and_prefers_batch_tools, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_b_merges_same_batch_read_only_checks_into_one_call, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_c_reads_needed_ranges_not_whole_file_reposts, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_d_runs_one_gate_after_batched_writes, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd03_pointer_line_keeps_c11_self_containment_adjacency, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd03_source_pointer_names_summary_first_and_escalation_ladder_no_threshold, tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd04_adjacent_surfaces_point_at_the_owner
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-red-run.txt

## Red-run record — tests/contract/test_sdd_loop_driver_context_budget.py (direction 2, T013)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q
red_run_exit_code=1
red_run_failing_count=11
red_run_failing_names=tests/contract/test_sdd_loop_driver_context_budget.py::test_cb01_detailed_owner_and_skill_runtime_pointer, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb02_forbidden_whole_file_reads, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb03_summary_only_sources_and_threshold_pointer, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb04_projection_recovery, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb05_threshold_80_single_owner_literal, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb06_client_neutral_trigger_and_boundary_cadence, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb07_handoff_keys_and_machine_fence, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb08_check_spine_call_point_before_reentry_required, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb09_reentry_reuses_existing_channel_and_preserves_running_work, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb10_reentry_required_not_stalled_and_conflict_scope, tests/contract/test_sdd_loop_driver_context_budget.py::test_cb11_late_or_detached_watcher_rederivation
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-red-run.txt

## Red-run record — tests/unit/test_wp_gate.py + tests/contract/test_sdd_loop_driver_wp_gate.py + tests/contract/test_sdd_loop_driver_wp_coordination.py + tests/contract/test_concurrency_high_order.py (direction 3 WG-19, T020)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py -q
red_run_exit_code=1
red_run_failing_count=21
red_run_failing_names=tests/contract/test_concurrency_high_order.py::test_parallel_admission_contract_on_the_live_tree, tests/contract/test_concurrency_high_order.py::test_presenting_serial_as_concurrent_turns_the_judgement_red, tests/contract/test_concurrency_high_order.py::test_reverting_parallel_admission_turns_the_judgement_red, tests/contract/test_concurrency_high_order.py::test_truthful_execution_shape_c074_preserved, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_missing_fact_exits_two, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_rejects_shared_tree_without_reason, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_gate_wg19_reports_in_preflight, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_owner_projection_parallel_admission_and_truthful_shape, tests/contract/test_sdd_loop_driver_wp_coordination.py::test_direction3_owner_projection_section12_wg19_and_section15_merge_verifier, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_contract_title_clause_and_exit_taxonomy, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_invalid_reason_or_evidence_rejects[empty-evidence], tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_invalid_reason_or_evidence_rejects[out-of-set-code], tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_missing_fact_exits_two_on_candidate_pair, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_preflight_reports_serial_unjustified, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_reads_closed_set_without_a_second_code_literal, tests/contract/test_sdd_loop_driver_wp_gate.py::test_wg19_shared_tree_without_reason_rejects_with_serial_unjustified, tests/unit/test_wp_gate.py::test_wg19_empty_reason_evidence_rejects, tests/unit/test_wp_gate.py::test_wg19_missing_serial_reason_fact_exits_two, tests/unit/test_wp_gate.py::test_wg19_non_string_reason_code_rejects, tests/unit/test_wp_gate.py::test_wg19_out_of_set_reason_code_rejects, tests/unit/test_wp_gate.py::test_wg19_shared_tree_without_reason_rejects_serial_unjustified
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-red-run.txt

## Red-run record — tests/contract/test_sdd_loop_driver_package_merge.py (direction 3 US4, T027)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_package_merge.py -q
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/contract/test_sdd_loop_driver_package_merge.py::test_pa10_owner_section13_and_section15_carry_merge_and_verifier_rules
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-red-run.txt

## Red-run record — tests/contract/test_sdd_loop_driver_test_invocation_convention.py (direction 4, T031)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q
red_run_exit_code=1
red_run_failing_count=19
red_run_failing_names=tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_01_owner_carries_no_drift_issues, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_01_owner_section_2_9_exists_and_is_named, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_carries_all_operative_tokens, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_forbids_new_parameters_full_suite_under_targeted_name_and_downgrade, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_keeps_full_slots_default_parallel_without_worker_flag, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_maps_general_targeted_small_set_to_workers_4, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_02_owner_2_9_maps_single_node_or_file_to_serial, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_03_owner_2_9_states_runner_parameter_reality, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_coordinator_workflow_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_create_tasks_guidance_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_executor_workflow_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_04_implement_feature_test_runs_carries_convention, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[agents/sdd-implement-coordinator.agent.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[agents/sdd-implement-executor.agent.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[skills/internal/create-tasks/SKILL.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red[skills/internal/implement-feature/SKILL.md], tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_owner_missing_section_turns_guard_red, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_05_mutated_owner_missing_workers_token_turns_guard_red, tests/contract/test_sdd_loop_driver_test_invocation_convention.py::test_ti_10_owner_2_9_and_caller_projections_are_client_neutral
red_run_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-red-run.txt

# -- Evidence records (bind every pass claim to archived evidence) --

sample_id=SC-001
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt
evidence_sha256=2bcc896133bc259d3145549f82c0b21ea7b49c76b7d5f650b1f377c7d57ca9c6
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-guard.txt
evidence_sha256=fe566b0b932a7bd01cb41e1e7a180b61b32b8ac76514f9b6e9e83a28121d2140
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-guard.txt
evidence_sha256=a2173866c30adb28401b706d84b22997fb279bc0e1ed2ef401e2dcb2394e3d15
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-guard.txt
evidence_sha256=6a196eb6bf40358e928d17b75abe4a71e5f5e8c225abb85d946f5520d3f5b949
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-guard.txt
evidence_sha256=a6add85ca1a69b22522acdf3b7207f5f5dcea994cc6c7ca55e7acdb67be4cf8d
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/us6-neutrality-scope.txt
evidence_sha256=feddae422fc3512942fda82ead8cf6b3d0dcfbb2e622ab77cff08c2c45969206
verdict=pass

sample_id=SC-007
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/guard-suite-current.txt
evidence_sha256=71c399b5040fc41ef82c8ff9678a44bca0b5fef71efc94860a6194dd4e6decd6
verdict=pass

sample_id=SC-008
evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/scope-closure.txt
evidence_sha256=bdf655fab69376730a09f73164a1a3e98aed5901cd2719d3cea03d736903e827
verdict=pass

# -- Smoke test record (exactly one per feature) --

smoke_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=Direction 1 decidable: skills/external/sdd-loop-driver/references/stage-prompts.md § 第②段 carries all five FR-002 discipline clauses + .specify/shared/guidelines/token-efficiency.md source pointer; adjacent surfaces pointer-only (no second definition point); new guard tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py 10 passed rc 0 (quickstart S-1, smoke-evidence.txt); mutation removing 批处理纪律 (c) turned test_pd02_c_reads_needed_ranges_not_whole_file_reposts red (rc=1, 1 failed/9 passed) and restore returned byte-identical sha256 7ddbef3d…c656 (us1-mutation.txt)
SC-001_note=final path (requirements **Path**: final): smoke-evidence.txt; us1-guard.txt; us1-red-run.txt; us1-mutation.txt; notes/red-first-evidence.md; notes/quickstart-run.md S-1; A4 baseline disclosure (2026-12-23, review-repair-r1): test_c11_self_containment_no_runtime_framework_reads is a pre-existing failure in the frozen baseline (baseline-failed.txt:173, name-level retained, not introduced by this feature); the substantive constraint is guarded by the new test_pd03_pointer_line_keeps_c11_self_containment_adjacency (第②段新增指针邻接不引入新的 c11 失败), and test_c7 / test_c10_* / test_c18 stay green

SC-002_status=pass
SC-002_value=Direction 2 decidable: state-awareness.md lifecycle owner + SKILL.md HR17 carry CB-01…CB-11 clauses (raw/log whole-file reads banned, tool-output summary bound by token-efficiency pointer, 80% single-owner literal + compression trigger, snapshot/summary recovery, client-neutral checkpoints, machine-fence reentry-required handoff with required spine_* keys, reentry channel, watch-target --once rederivation); guard tests/contract/test_sdd_loop_driver_context_budget.py 26 passed rc 0 (quickstart S-2, us2-guard.txt); real loop-state.py --action check-spine returns rc 0 result=pass reason=valid violations=[] for full keys and rc 1 violation codes for missing/non-spine keys; snapshot/recover dry-run zero-write; mutation removing the 80% line red rc=1 (test_cb05_threshold_80_single_owner_literal) restored byte-identically b79a9b01…27ce (us2-mutation.txt)
SC-002_note=final path: us2-guard.txt; us2-red-run.txt; us2-mutation.txt; notes/quickstart-run.md S-2; test-evidence/mutation-drills.md

SC-003_status=pass
SC-003_value=Direction 3 parallel admission decidable: wp-gate.py implements WG-19 (serial-unjustified, blocking reject exit 1) reading the closed 6-code set from shared/declarations/facts/serial-reason.yaml; shared-tree pair without reason rejected, write_isolation=worktree or closed-set reason + non-empty evidence admitted, missing fact exit 2; contract title WG-01…WG-19; quickstart S-3 selection 246 passed rc 0 (us3-guard wider selection 313 passed); red run rc=1 21 failed/225 passed; mutation disabling WG-19 red rc=1 5 failed/88 passed restored byte-identically 192bb6b8…6a66 (us3-mutation.txt)
SC-003_note=final path: us3-guard.txt; us3-red-run.txt; us3-mutation.txt; notes/quickstart-run.md S-3; test-evidence/mutation-drills.md

SC-004_status=pass
SC-004_value=Direction 3 verification-cost convergence decidable: decomposition-model.md §13/§15 merge rules; test-only merge_packages() model merges 3 pure evidence/doc packages into 1 bounded package (required_outputs/outputs enumerate all originals, owned_paths union, verifier dispatch count 3→1 with exactly one fresh-context E6 verifier/verdict per merged package), rejects forbidden roots/traversal/symlink/overflow/cycle/dangling, fail-closed on missing/malformed/ambiguous verdict; package_merge guard 29 passed rc 0 (quickstart S-4), us4-guard 147 passed with coordination; red run rc=1 1 failed/28 passed (test_pa10_owner_section13_and_section15_carry_merge_and_verifier_rules)
SC-004_note=final path: us4-guard.txt; us4-red-run.txt; notes/quickstart-run.md S-4; notes/red-first-evidence.md

SC-005_status=pass
SC-005_value=Direction 4 invocation convention decidable: efficiency-model.md §2.9 single owner + 5 caller surfaces (skills/internal/implement-feature/SKILL.md, skills/internal/create-tasks/SKILL.md, agents/sdd-implement-coordinator.agent.md, agents/sdd-implement-executor.agent.md, stage-prompts projection) carry --serial / --workers 4 / full-slot default parallel / unique-entry tokens; drift guard tests/contract/test_sdd_loop_driver_test_invocation_convention.py 24 passed rc 0 (us5-guard.txt, quickstart S-5); 086/098 contracts and scripts/bash/run-tests.sh zero diff (sha256 1df2fbc4…0ce unchanged); representative subset: 2-file set 8 passed rc 0 both default (workers=auto, 6.29s) and --workers 4 (0.52s), single node 1 passed rc 0 --serial 0.05s (default 6.25s in us5-invocation-readings.txt); wall clock readings only, no absolute threshold; mutation removing --workers 4 red rc=1 4 failed/20 passed restored byte-identically 333b64f3…3188 (us5-mutation.txt)
SC-005_note=final path: us5-guard.txt; us5-red-run.txt; us5-mutation.txt; us5-invocation-readings.txt; notes/quickstart-run.md S-5; test-evidence/mutation-drills.md

SC-006_status=pass
SC-006_value=Single owner and reuse-first: each direction's rule body defined once at its declared owner (stage-prompts.md; state-awareness.md + SKILL.md HR17; decomposition-model.md + wp-gate.py; efficiency-model.md §2.9), other surfaces pointers or guarded projections; structured scan: 0 new skill files (7 modified only), 0 new commands (templates/commands/ diff 0; per-tool copies diff 0 via regen-command-copies --check rc 0), 0 new dependency (pyproject diff 0), shared/ diff 0, .specify/glossary.md diff 0, no second store/registry/scheduler/queue/daemon; sync-mirrors --check rc 0 (templates 23 / skills external 540 / internal 163 / agents 20 / scripts 145 / shared 150 byte-identical) and 11 touched pairs cmp identical; client neutrality: 174 added lines scanned, 0 BANNED_PATTERNS hits, 0 line-ID/absolute-path hits, no new KNOWN_DEBT; scope closure 211 paths classified, VIOLATION 0 (2 driver-observer mechanism paths attributed and disclosed)
SC-006_note=supporting path (requirements **Path**: supporting): us6-neutrality-scope.txt; us6-mirrors.txt; scope-closure.txt; final-surface-check.txt; notes/quickstart-run.md S-6

SC-007_status=pass
SC-007_value=Boundaries and non-regression: U4/analyze/review quality gates, completion sentinels, watcher verdict/exit codes, stage chain, fast lane, two-slot budget, plan small repairs, task/subagent budget semantics unchanged; touched pinned tests updated same trip with assertion strength unchanged (tests diff: 3 deleted lines = two old stage-prompts SHA-256 pins replaced by new-content hashes + one make_plan fixture extension write_isolation; 0 added skip/xfail, no --no-verify); direction 1/2/4 and WG-19 mutation drills each turned a named guard red then restored byte-identically (mutation-drills.md); full suite only in the two reserved slots: implement-start baseline E2 11752 passed/289 failed (baseline-failed.txt 289 names) and closure slot reserved to driver/integrator, no second full run inside implement; GATE-1 24-module guard suite 569 passed/13 failed, all 13 names in baseline, LC_ALL=C comm -13 = 0 new failures; no push (no upstream, 0 remote refs); 135-line paths 0; main-repo dirty .specify/trigger/index.json untouched; review-repair-r1 re-measurement (2026-12-23): after rewording the CB-10 line in skills/external/sdd-loop-driver/references/state-awareness.md:212 (阈值 → 上下文预算/交接; mirror re-synced and sync-mirrors.py --check rc 0), the review's 95-module targeted selection (test-evidence/review-selected-paths.txt, explicitly including tests/contract/test_declaration_facts.py and tests/contract/test_sdd_loop_driver_wp_model.py) was re-run with SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 --names-out .specify/specs/136-sdd-loop-efficiency/test-evidence/review-repair-r1-targeted-failed.txt <95 modules> → rc 1; parallel pass 61 failed, 1761 passed, 12 warnings in 160.51s + declared-serial pass 1 passed, 1823 deselected, 3 warnings in 19.68s; aggregate passed=1762 failed=61; failed-name list review-repair-r1-targeted-failed.txt 61 entries, every one present in baseline-failed.txt (289 names); LC_ALL=C sort -u both then LC_ALL=C comm -13 baseline targeted → 0 lines (review-repair-new-failures-r1.txt, 0 bytes); tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file green; raw output test-evidence/review-repair-r1-targeted.txt. Honest disclosure: the implement-phase 24-module GATE-1 selection omitted tests/contract/test_declaration_facts.py, so its new CB-10 label number 10 co-occurring with 阈值 was caught only by review round 1; review-repair-r1 removed that new failure and re-measured with the selection that includes the module, confirming comm -13 is empty
SC-007_note=supporting path: guard-suite-current.txt; guard-suite-current-new.txt; baseline-failed.txt; baseline-slot.txt; mutation-drills.md; scope-closure.txt; final-surface-check.txt; review-repair-r1-targeted.txt; review-repair-r1-targeted-failed.txt; review-repair-new-failures-r1.txt; review-repair-r1-guards.txt; review-selected-paths.txt

SC-008_status=pass
SC-008_value=Commission fidelity and scope closure: **Input** 283 chars / UTF-8 453 bytes / SHA-256 f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade verbatim (verbatim-check.txt); three Feature binding carriers consistent (requirements.md Related Feature, .specify/features.md 136 row, .specify/features/136-sdd-loop-efficiency.md; 128 data rows = Total Features 128); all four directions have red-first evidence and named guards (notes/red-first-evidence.md 5 blocks: 7/11/21/1/19 failing); scope closure 211 paths with VIOLATION 0 and verbatim recompute PASS; no 135 artifacts, no push, journal.md not staged; gitignore-gate check-ignore/classify readings recorded (GATE-6, final-surface-check.txt)
SC-008_note=supporting path: scope-closure.txt; verbatim-check.txt; notes/red-first-evidence.md; final-surface-check.txt; verification.md § Completion Gate readings

# -- Deferred tasks --

deferred_tasks=

# -- Joint acceptance (RS-001…RS-007; RS-001…RS-004 in-scope, RS-005…RS-007 signed-contract) --

RS-001_joint_acceptance=pass — direction 1 owner and adjacent pointers delivered; five discipline clauses + pointer pinned by 10/10 guard and mutation-red proof; SC-001/SC-006 evidence: smoke-evidence.txt, us1-guard.txt, us1-mutation.txt, mutation-drills.md
RS-002_joint_acceptance=pass — direction 2 lifecycle owner + runtime pointer delivered; CB clauses and real loop-state.py check-spine/snapshot/recover fixtures 26/26 green; SC-002/SC-007 evidence: us2-guard.txt, us2-mutation.txt, mutation-drills.md
RS-003_joint_acceptance=pass — direction 3 WG-19 gate + pure evidence/doc package merge + truthful shape delivered and guarded; SC-003/SC-004 evidence: us3-guard.txt, us4-guard.txt, us3-red-run.txt, us4-red-run.txt, mutation-drills.md
RS-004_joint_acceptance=pass — direction 4 §2.9 owner, 5 caller projections and drift guard 24/24 green; representative invocation readings identical result sets/exit codes; SC-005/SC-006 evidence: us5-guard.txt, us5-invocation-readings.txt, final-surface-check.txt
RS-005_joint_acceptance=pass — signed-contract scripts/bash/run-tests.sh and 086/098 pins untouched (zero diff, sha256 1df2fbc4…0ce unchanged, pinned tests green); SC-005/SC-007 evidence: us5-guard.txt, guard-suite-current.txt, final-surface-check.txt
RS-006_joint_acceptance=pass — signed-contract loop-state.py / wp-gate.py / concurrency facts reused incrementally with no second mechanism/store; SC-002/SC-003/SC-006 evidence: us2-guard.txt, us3-guard.txt, us6-neutrality-scope.txt
RS-007_joint_acceptance=pass — signed-contract sync-mirrors.py --check rc 0 and 11 touched source↔mirror pairs byte-identical; SC-006 evidence: us6-mirrors.txt, final-surface-check.txt

# -- Mutation drill records (summary; full records in test-evidence/mutation-drills.md) --

mutation_drills_summary=4 drills (direction 1 stage-prompts.md, direction 2 state-awareness.md, direction 3 WG-19 wp-gate.py, direction 4 efficiency-model.md): red rc=1 with failing counts 1/1/5/4, restore byte-identical, green re-run rc=0 with 10/26/93/24 passed, restored sha256 equal to current formal file sha256

## Completion Gate readings

- **GATE-1 (implement-period 24-module reading, dated record — later found by review round 1 to omit tests/contract/test_declaration_facts.py)** — related guard suite zero NEW failures vs recorded baseline: command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 --names-out .specify/specs/136-sdd-loop-efficiency/test-evidence/guard-suite-current-failed.txt <24 guard/contract modules, same path set as test-evidence/guard-suite.txt>` → rc 1 (existing frozen-baseline failures only); parallel pass `13 failed, 568 passed, 8 warnings in 49.72s`, serial-exception pass `1 passed, 581 deselected, 2 warnings in 17.00s`; aggregate passed=569 failed=13; failed-name list `guard-suite-current-failed.txt` 13 entries, every one present in `baseline-failed.txt` (289 names); `LC_ALL=C sort -u` both then `LC_ALL=C comm -13 baseline current` → 0 lines (`guard-suite-current-new.txt`, 0 bytes); full raw output `test-evidence/guard-suite-current.txt`. Verdict: **PASS** (0 new failures).
- **GATE-1 (post-review-repair-r1 re-measurement)** — related guard suite zero NEW failures vs recorded baseline with the selection that includes `tests/contract/test_declaration_facts.py`: command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 --names-out .specify/specs/136-sdd-loop-efficiency/test-evidence/review-repair-r1-targeted-failed.txt <95 modules from test-evidence/review-selected-paths.txt, incl. tests/contract/test_declaration_facts.py and tests/contract/test_sdd_loop_driver_wp_model.py>` → rc 1; parallel pass `61 failed, 1761 passed, 12 warnings in 160.51s`, declared-serial pass `1 passed, 1823 deselected, 3 warnings in 19.68s`; aggregate passed=1762 failed=61; failed-name list `review-repair-r1-targeted-failed.txt` 61 entries, every one present in `baseline-failed.txt` (289 names); `LC_ALL=C sort -u` both then `LC_ALL=C comm -13 baseline targeted` → 0 lines (`review-repair-new-failures-r1.txt`, 0 bytes); `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file` green; full raw output `test-evidence/review-repair-r1-targeted.txt`. Verdict: **PASS** (0 new failures).
- **GATE-2** — mirror obligations byte-identical: `python3 scripts/python/sync-mirrors.py --check` → rc 0 (`templates/` 23, `skills/external/` 540, `skills/internal/` 163, `agents/` 20, `scripts/` 145, `shared/` 150 files byte-identical; 6 projections ok); `cmp` (Python `filecmp.cmp(shallow=False)`) 11/11 touched source↔mirror pairs identical (7 sdd-loop-driver + 1 implement-feature + 1 create-tasks + 2 agent templates; list in `test-evidence/final-surface-check.txt`). Verdict: **PASS**.
- **GATE-3 (draft-boundary reading, dated record taken before T047)** — task-row state reading: `grep -c '^- \[x\] T' tasks.md` = **41**; remaining open rows = **6** (`T042`–`T047`, `grep -n '^- \[ \] T'`), by contract this wp08 draft proxy MUST NOT edit `tasks.md`: the driver/spec side marks T042–T046 `[x]` after the independent verifier and T047 closes the stage. Writebacks present for T042–T046 (`writeback/T042.yaml`…`T046.yaml`, outcome=done, run_id=r20261222T154500Z-136a). Verdict: **recorded** (41/47 closed; 6 spec-side closure rows expected at this draft boundary).
- **GATE-3 (close-out state)** — task-row state reading on the close-out tree: `grep -c '^- \[x\] T' .specify/specs/136-sdd-loop-efficiency/tasks.md` = **47** (47/47 `[x]`); remaining open rows `grep -cE '^- \[[ >]\]' .specify/specs/136-sdd-loop-efficiency/tasks.md` = **0**; deferred rows `grep -cE '^- \[~\]' .specify/specs/136-sdd-loop-efficiency/tasks.md` = **0**. Verdict: **PASS** (47/47 closed).
- **GATE-4** — final-path SC all pass and smoke record valid: SC-001…SC-005 (requirements **Path**: final) all `status=pass`; smoke record three keys appear exactly once each, `smoke_exit_code=0`, evidence path `.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt` exists non-empty (294 bytes, sha256 `2bcc8961…a9c6`; 10 passed rc 0); closure-acceptance-check precheck `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --repo . --feature-detail .specify/features/136-sdd-loop-efficiency.md --json-out /tmp/wp08-precheck.json` → rc 0, `verdict=accept`, `reasons=[]`, `claimed_status=Planned`, `final_path: pass=5 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=5`, smoke present/evidence_exists true, `completion_conditions.every_final_path_pass=true`, `smoke_record_pass=true`, `status_row_per_criterion=true` (no_open_rows=false: T042–T047 driver closure pending). Verdict: **PASS** (precheck accept).
- **GATE-5** — red-run record validation: 5 labeled blocks (`## Red-run record — `); each five keys appears exactly once; exit codes all non-zero integers (1/1/1/1/1); failing counts 7/11/21/1/19 match the sorted de-duplicated name counts; evidence paths `test-evidence/us{1..5}-red-run.txt` all exist non-empty (3242/3027/4888/1931/6192 bytes) and contain the failing test function names; validated by Python block-scan script (`test-evidence/final-surface-check.txt` §5). Verdict: **PASS**.
- **GATE-6** — Gitignore Discipline readings: pre-write reading at T001 in `notes/pre-change-measurements.md` §1 (`notes/…/pre-change-measurements.md` → `not-ignored`, intended deliverable; rc 1 expected for not-ignored); candidate set (14 paths: notes/quickstart-run.md, notes/red-first-evidence.md, test-evidence/mutation-drills.md, verification.md, test-evidence/final-surface-check.txt, test-evidence/smoke-evidence.txt, test-evidence/guard-suite-current.txt, test-evidence/guard-suite-current-failed.txt, test-evidence/guard-suite-current-new.txt, writeback/T042.yaml…T046.yaml): `gitignore-gate.py check-ignore` → rc 1 expected, 14/14 `not-ignored` (intended deliverables); `gitignore-gate.py classify --intended <paths> -- <paths>` → rc 0, all 14 `intended`, findings only pre-existing tracked-ignored entries plus journal.md `untracked-unignored-outside-candidates` (intentionally not staged), denied candidates staged 0 (full output in `test-evidence/final-surface-check.txt` §6). Verdict: **PASS**.

Completion Gate verdict: GATE-1 PASS (post-review-repair-r1 re-measurement: 95-module selection including tests/contract/test_declaration_facts.py, rc 1, aggregate 1762 passed / 61 failed all in baseline, LC_ALL=C comm -13 = 0 new failures; implement-period 24-module reading retained as dated record); GATE-2 PASS; GATE-3 PASS (close-out state: 47/47 rows `[x]`, 0 open rows; draft-boundary 41/47 reading retained as dated record); GATE-4 PASS (precheck accept); GATE-5 PASS; GATE-6 PASS.

## Mutation drills

- Direction 1 `stage-prompts.md`: removed 批处理纪律 (c) line → rc 1, `test_pd02_c_reads_needed_ranges_not_whole_file_reposts` failed (1 failed/9 passed); restored sha256 `7ddbef3d…c656` equals current file; green rc 0 (10 passed).
- Direction 2 `state-awareness.md`: removed 80% CB-05 line → rc 1, `test_cb05_threshold_80_single_owner_literal` failed (1 failed/25 passed); restored sha256 `b79a9b01…27ce` equals current file; green rc 0 (26 passed).
- Direction 3 WG-19 `wp-gate.py`: early return in `_parallel_admission_findings` → rc 1, 5 WG-19 unit tests failed (5 failed/88 passed); restored sha256 `192bb6b8…6a66` equals current file; green rc 0 (93 passed).
- Direction 4 `efficiency-model.md` §2.9: removed `--workers 4` token → rc 1, 4 drift-guard tests failed (4 failed/20 passed); restored sha256 `333b64f3…3188` equals current file; green rc 0 (24 passed).
- Full records: `test-evidence/mutation-drills.md`; raw captures `test-evidence/us{1,2,3,5}-mutation.txt`.

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b
HARD_GATE_END_SHA=216987e95b044164a96f2046f41b4060578d09dc

## Notes

- Quickstart rehearsal: `notes/quickstart-run.md` (S-1…S-10; S-10 full-suite slots reserved: baseline E2 recorded, closure slot owned by driver/integrator).
- Red-first consolidated record: `notes/red-first-evidence.md`.
- Completion Gate readings above were refreshed on this package's tree (T045); closure slot and T047 hard-gate close-out remain with the driver/spec-side driver as declared in T046–T047.
- Evidence-binding hashes were computed over the archived evidence files at T044; `evidence_sha256` values are sha256 over the exact bytes of each `evidence_path` file.
