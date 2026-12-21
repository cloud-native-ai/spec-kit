# Quickstart run — 134-skill-delegation (T088)

- executed_at: 2026-12-21T10:27:42Z
- worktree: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation
- feature_base: `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`
- runner: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <path>` (unique entry)
- S-1 (plan baseline) was executed in the plan stage (`test-evidence/plan-gates.txt` / `research-measurements.txt`); this implement run executes the planned scenarios **S-2…S-11** below.
- **Teardown: none.** The only transient fixture (an empty temp dir for S-6 missing-fact probe) was removed in place (`rmdir`); no server, container, or background process was started.

## S-2 owner / boundary assertions

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
    tests/contract/test_skill_delegation_owner_contract.py::test_owner_doc_exists_sections_and_single_definition_point \
    tests/contract/test_skill_delegation_owner_contract.py::test_boundary_table_rows_and_owner_pointers \
    tests/contract/test_skill_delegation_owner_contract.py::test_existing_owner_docs_untouched_and_no_second_definition
============================== 3 passed in 6.27s ===============================
rc=0
```

## S-3 form selection matrix fixtures

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
    tests/contract/test_skill_delegation_owner_contract.py::test_form_selection_matrix_rows_pinned \
    tests/contract/test_skill_delegation_owner_contract.py::test_inline_reason_closed_set_and_illegal_rejection
============================== 2 passed in 6.28s ===============================
rc=0
```

## S-4 input/output contract and failure propagation fixtures

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
    tests/contract/test_skill_delegation_owner_contract.py::test_input_payload_fields_map_to_existing_envelopes \
    tests/contract/test_skill_delegation_owner_contract.py::test_return_required_fields_and_incomplete_refusal \
    tests/contract/test_skill_delegation_owner_contract.py::test_failure_propagation_and_inline_preservation
============================== 3 passed in 6.28s ===============================
rc=0
```

## S-5 recursion / nesting / anti-nesting fixtures

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
    tests/contract/test_skill_delegation_owner_contract.py::test_chain_rules_and_depth_cap \
    tests/contract/test_skill_delegation_owner_contract.py::test_anti_nesting_additive_boundary_and_sync \
    tests/contract/test_skill_delegation_owner_contract.py::test_nested_sdd_orthogonality_and_untouched_superagent
============================== 3 passed in 6.98s ===============================
rc=0
```

## S-6 checker CLI and exit codes

```text
$ python3 scripts/python/skill-delegation-check.py --action check --repo . --format json
{"schema_version": 1, "action": "check", "tree_mode": "framework-source", "verdict": "pass", "skills_checked": 61, "findings": [], "fact": "skill-delegation"}
rc=0   # legal input -> verdict=pass, findings=[]

$ D=$(mktemp -d /tmp/skill-del-fixture.XXXXXX); python3 scripts/python/skill-delegation-check.py --action check --repo "$D" --format json
stdout: (empty)
stderr: owner-unavailable: cannot determine tree mode: neither skill layer is present under /tmp/skill-del-fixture.XbGvdf
rc=2   # missing-fact temp tree -> exit 2, stderr carries owner-unavailable, stdout has no pass envelope
$ rmdir "$D"   # fixture removed

$ python3 scripts/python/skill-delegation-check.py --help
rc=0; first lines: usage: skill-delegation-check.py [-h] --action {check} [--repo REPO] |                                  [--format {text,json}] [--version]
$ python3 scripts/python/skill-delegation-check.py --version
skill-delegation-check.py 0.0.22   rc=0
$ python3 scripts/python/skill-delegation-check.py --unknown-flag
stderr: error: unrecognized option: --unknown-flag
rc=2
```

Guard tests for S-6:

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py::test_checker_help_version_and_unknown_option tests/contract/test_skill_delegation_validator_contract.py::test_checker_repo_tree_pass_and_exit_zero tests/contract/test_skill_delegation_validator_contract.py::test_checker_missing_and_malformed_fact_exit_two tests/contract/test_skill_delegation_validator_contract.py::test_checker_zero_write_and_deterministic_output
============================== 4 passed in 6.73s ===============================
rc=0
```

## S-7 declaration parsing and seven finding-label fixtures

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py::test_declaration_grammar_valid_and_malformed_fixtures tests/contract/test_skill_delegation_validator_contract.py::test_each_finding_label_has_a_red_fixture tests/contract/test_skill_delegation_validator_contract.py::test_self_and_static_cycle_findings tests/contract/test_skill_delegation_validator_contract.py::test_duplicate_and_driver_target_findings
============================== 4 passed in 6.34s ===============================
rc=0
```

## S-8 undeclared-audit inclusion/exclusion boundaries

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py::test_undeclared_execution_reference_is_flagged tests/contract/test_skill_delegation_validator_contract.py::test_audit_exclusions_a_to_g_never_flag tests/contract/test_skill_delegation_validator_contract.py::test_references_files_are_out_of_audit_scope
============================== 3 passed in 6.33s ===============================
rc=0
```

## S-9 backfilled tree zero findings and integration surfaces

```text
$ python3 scripts/python/skill-delegation-check.py --action check --repo . --format json
{"schema_version": 1, "action": "check", "tree_mode": "framework-source", "verdict": "pass", "skills_checked": 61, "findings": [], "fact": "skill-delegation"}
rc=0   # backfilled real repository tree -> verdict=pass, findings=[], skills_checked=61

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py::test_backfilled_tree_has_zero_findings tests/contract/test_skill_delegation_surfaces_contract.py::test_eight_skill_declaration_sections_exact tests/contract/test_skill_delegation_surfaces_contract.py::test_template_and_scaffold_default_no_declaration tests/contract/test_skill_delegation_surfaces_contract.py::test_authoring_and_runtime_integration_pointers tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration
============================== 5 passed in 6.45s ===============================
rc=0
```

## S-10 post-processing ownership and engine readings

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_skill_delegation_postprocessing.py
======================= 4 passed, 384 warnings in 7.30s ========================
rc=0
```

Reading: all 4 integration guard tests passed (per-unit records share run_id and distinct unit_ids; duplicate / simple-unit semantics; feature flags and read-only deferred pointer; STATE-SYNC and single-owner pointers). Detail: `test-evidence/us6-guards.txt`.

## S-11 mutation drills, mirror checks and baseline comparison

- Mutation drills (executed at T081): `test-evidence/mutation-drills.txt` — drill ① removed the `forbidden-delegation-target` judgment -> `test_each_finding_label_has_a_red_fixture` turned red (rc 1), file sha256 restored; drill ② deleted the `run-agent` declaration entry from `sdd-loop-driver/SKILL.md` -> `test_backfilled_tree_has_zero_findings` turned red (rc 1), file sha256 restored.

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (145 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (150 files, byte-identical)
rc=0   # no NEW drift; full output also in test-evidence/mirror-proof.txt

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_sdd_loop_driver_skill.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_project_setup_skill.py tests/contract/test_sdd_house_keeping_skill.py tests/contract/test_declaration_facts.py tests/contract/test_structure_review_declarations.py --names-out /tmp/q-s11-current.txt
rc=1   # only the two frozen-baseline failures in test_sdd_loop_driver_skill.py (see names below)
$ cat /tmp/q-s11-current.txt
tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads
tests/contract/test_sdd_loop_driver_skill.py::test_the_goal_team_section_uses_the_binding_model
$ LC_ALL=C comm -13 <(LC_ALL=C sort .specify/specs/134-skill-delegation/test-evidence/baseline-failed-implement.txt) <(LC_ALL=C sort /tmp/q-s11-current.txt)
(empty output; rc=0 = zero NEW failure names vs the implement-entry baseline)
```

## Result

All applicable planned scenarios S-2…S-11 executed with observed outputs; every guard group green; the only suite failures are the two baseline-known `test_sdd_loop_driver_skill.py` failures (`comm -13` empty); mirrors `--check` rc 0; mutation drills red-then-restored (T081 evidence). Teardown: none.
