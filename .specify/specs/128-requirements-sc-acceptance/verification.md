# Verification Log — 128-requirements-sc-acceptance

baseline_commit=fe42d3166f78b200eacf8036fc195ba8566817b8
baseline_date=2026-12-16
baseline_branch=128-requirements-sc-acceptance
baseline_tree_clean=clean

## Red-run record — tests/contract/test_requirements_sections_contract.py, tests/contract/test_tech_agnostic_exception_contract.py, tests/contract/test_sc_acceptance_gate_contract.py, tests/contract/test_requirements_sc_scope_contract.py

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py
red_run_exit_code=1
red_run_failing_count=42
red_run_failing_names=tests/contract/test_requirements_sc_scope_contract.py::test_c403_consumer_pointers_resolve_to_existing_owner_files, tests/contract/test_requirements_sc_scope_contract.py::test_c403_single_definition_points_and_check_name_roster, tests/contract/test_requirements_sc_scope_contract.py::test_c405_pins_are_maintained_without_weakening, tests/contract/test_requirements_sections_contract.py::test_c101_each_section_carries_author_guidance_comment_with_its_status_and_form, tests/contract/test_requirements_sections_contract.py::test_c101_three_sections_prefill_no_real_content, tests/contract/test_requirements_sections_contract.py::test_c101_three_sections_sit_between_success_criteria_and_shared_strings_in_order, tests/contract/test_requirements_sections_contract.py::test_c102_existing_sections_and_order_preserved, tests/contract/test_requirements_sections_contract.py::test_c102_guidance_comments_carry_no_criteria_or_how_to_decide_text, tests/contract/test_requirements_sections_contract.py::test_c103_empty_assumptions_fixture_fails_naming_the_section, tests/contract/test_requirements_sections_contract.py::test_c103_missing_assumptions_fixture_fails_naming_the_section, tests/contract/test_requirements_sections_contract.py::test_c104_053_exemption_pins_name_the_new_label, tests/contract/test_requirements_sections_contract.py::test_c104_docstring_enumerates_exactly_the_pinned_labels, tests/contract/test_requirements_sections_contract.py::test_c104_expression_gates_req_clarity_row_names_seven_labels, tests/contract/test_requirements_sections_contract.py::test_c104_labels_tuple_has_seventh_label_appended, tests/contract/test_requirements_sections_contract.py::test_c104_requirements_checks_pin_matches_validator_labels, tests/contract/test_requirements_sections_contract.py::test_c105_c106_checklist_adds_open_questions_and_architecture_items, tests/contract/test_requirements_sections_contract.py::test_c105_c106_guidelines_carries_section_contract_owner_section, tests/contract/test_requirements_sections_contract.py::test_c107_command_docs_list_three_sections_with_status_and_owner_pointer, tests/contract/test_requirements_sections_contract.py::test_c107_create_requirements_skill_wires_three_sections_and_preserves_pinned_step, tests/contract/test_requirements_sections_contract.py::test_c109_declared_class_corpus_has_no_assumptions_required_findings, tests/contract/test_sc_acceptance_gate_contract.py::test_c301_prose_only_mention_is_not_a_link, tests/contract/test_sc_acceptance_gate_contract.py::test_c302_empty_evidence_cell_fails_naming_sc_002, tests/contract/test_sc_acceptance_gate_contract.py::test_c302_empty_scenario_cell_fails_naming_sc_002, tests/contract/test_sc_acceptance_gate_contract.py::test_c302_missing_sc_fails_naming_sc_002, tests/contract/test_sc_acceptance_gate_contract.py::test_c302_unknown_sc_reference_fails_naming_sc_999, tests/contract/test_sc_acceptance_gate_contract.py::test_c303_plan_h2_sequence_pin_re_pinned_to_twelve, tests/contract/test_sc_acceptance_gate_contract.py::test_c303_plan_template_section_columns_position_and_guidance, tests/contract/test_sc_acceptance_gate_contract.py::test_c304_expression_gates_plan_row_points_to_owner_and_roster_without_new_operator, tests/contract/test_sc_acceptance_gate_contract.py::test_c304_roster_declares_check_blocking_not_strict_exempt, tests/contract/test_sc_acceptance_gate_contract.py::test_c305_create_plan_step5_requires_coverage_and_gate_run_with_phase1_unchanged, tests/contract/test_sc_acceptance_gate_contract.py::test_c306_requirements_side_requires_sc_citation_and_ref_resolvable_covers_it, tests/contract/test_sc_acceptance_gate_contract.py::test_c307_execution_and_expression_plans_both_judged, tests/contract/test_sc_acceptance_gate_contract.py::test_c307_non_empty_invalid_scenario_locator_and_duplicate_rows_fail, tests/contract/test_sc_acceptance_gate_contract.py::test_c307_repeated_runs_are_deterministic, tests/contract/test_sc_acceptance_gate_contract.py::test_c308_existing_plan_fixtures_carry_valid_coverage, tests/contract/test_sc_acceptance_gate_contract.py::test_c308_inline_wired_fixture_carries_a_coverage_link, tests/contract/test_tech_agnostic_exception_contract.py::test_c201_owner_section_exists_as_single_definition_point_and_mirror_matches, tests/contract/test_tech_agnostic_exception_contract.py::test_c202_owner_section_states_class_scope_for_expression_and_execution, tests/contract/test_tech_agnostic_exception_contract.py::test_c203_owner_section_states_three_boundary_conditions, tests/contract/test_tech_agnostic_exception_contract.py::test_c204_class_switch_reads_declaration_only_via_lookup_engine, tests/contract/test_tech_agnostic_exception_contract.py::test_c205_consumer_pointers_resolve_to_the_owner_exception_section, tests/contract/test_tech_agnostic_exception_contract.py::test_c205_consumer_surfaces_remove_unconditional_contradictions_and_point_at_owner
red_run_evidence_path=.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt

# -- Smoke test record (exactly one per feature) --

smoke_command=env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt

# -- Success Criteria evaluation (SC-001…SC-010) --

SC-001_status=pass
SC-001_value=Requirements 模板三节补齐与地位落地：templates/requirements-template.md（+ mirror）在 ## Success Criteria 后、## Shared Strings 前按序含 ## Assumptions ([[STR-001]]) / ## Open Questions ([[STR-002]]) / ## Architecture ([[STR-003]]) 及作者指引；validate-requirements.py 第七标签 assumptions-required 对缺/空节判红点名（exit 1）、valid/None/H3 判绿、legacy 豁免（6 fixtures）；受影响 pins 同趟重钉（PLAN_H2_SEQUENCE 12 / REQUIREMENTS_CHECKS 7 / 053 豁免）；4 契约模块 59 passed；镜像 cmp rc 0
SC-001_note=final path: template structure assertions + validator red/green fixture output + mirror cmp + affected guard suite (zero new failures)
SC-001_evidence=test-evidence/quickstart-run.md; test-evidence/us1-guard-run.txt; test-evidence/us5-repin-check.txt; test-evidence/mirror-refresh-verify.txt; test-evidence/affected-suite-run.txt; test-evidence/smoke-2026-12-16.txt

SC-002_status=pass
SC-002_value=technology-agnostic 类作用域例外按类生效：owner 节 ## Technology-Agnostic Exception (类作用域例外) 声明类作用域 + 三边界条件 + 声明行读取（flow-class-check.py --action lookup）；消费面（模板注释、create-requirements step 11、指南 checklist/Quick Rules/SC Guidelines、命令文档）无未限定矛盾绝对句并带可解析 owner 指针；execution 样例按清单 pass、expression 样例按清单 fail；类别查找只读声明行（execution→execution、expression→expression）
SC-002_note=final path: owner section assertions + consumer surface assertions + sample judgments + declaration-only class lookup
SC-002_evidence=test-evidence/us2-guard-run.txt; test-evidence/quickstart-run.md; test-evidence/smoke-2026-12-16.txt

SC-003_status=pass
SC-003_value=SC→acceptance scenario 计划门落地：templates/plan-template.md 末位 H2 ## Success Criteria Acceptance Coverage（列 SC / Acceptance scenario / Verification path / evidence）；pre-analyze-check.py --stage plan 实现 sc-acceptance-coverage 并经 driver-gate-roster.yaml 声明（blocking、非 strict_exempt）与 G-plan-fact 行指针；9 例 fixture 矩阵：covered-source-a/b pass、no-sc pass、missing-sc 点名 SC-002、unknown-sc 点名该 fixture 的未定义 SC id、empty-scenario/empty-evidence 点名 SC-002、duplicate-invalid/prose-only 点名 SC-001；本 spec 终态树（review-repair-r1 改写未定义 SC id 的散文引用后）--stage requirements|plan|tasks 均 decision=pass errors=0
SC-003_note=final path: gate fixture matrix + plan template section assertions + roster/operator assertions + final-tree plan-stage invocation reading (requirements|plan|tasks)
SC-003_evidence=test-evidence/us3-guard-run.txt; test-evidence/quickstart-run.md; test-evidence/smoke-2026-12-16.txt; test-evidence/review-repair-r1.md; verification.md § Completion Gate readings — final-tree pre-analyze gate readings

SC-004_status=pass
SC-004_value=四条相邻点划界且 owner 段落相对 feature base 3152eaa21 零改动（create-plan § Phase 1、analyze-artifacts line 43 + references/validation-and-report.md、clarify-taxonomy line 95、manage-constitution § Step 4）；每条新规则定义点计数 = 1（三节契约 + 例外 → requirements-guidelines.md；覆盖语义 → acceptance-hardening.md；算子/调用点 → expression-gates.md；检查名 → driver-gate-roster.yaml）；消费面指针可解析
SC-004_note=supporting path: empty-diff readings + definition-point counts + pointer resolution
SC-004_evidence=test-evidence/us4-scope-readings.txt; test-evidence/us4-osot-check.txt

SC-005_status=pass
SC-005_value=镜像零新增漂移：sync-mirrors.py --check rc 0（six pairs byte-identical，复跑两次一致）；10 对触碰 source/mirror cmp rc 0；fresh specify init fixture 收到更新后的两份模板；4 个受钉测试同趟重钉且断言不削弱；review-repair-r1 后按 targeted-set-v1（stage_base=db1e4ecbd；changed_paths 31；selected 439 文件，sha256 c91d7879…）机械派生相关集复跑：204+2 failed / 8865+15 passed / 4 skipped，206 个失败名全部在冻结基线 285 名内（LC_ALL=C comm -13 空，零新增失败；review 的 6 个基线外新失败名全部清零）；T044 手挑 17 文件历史读数保留于 GATE-1 段
SC-005_note=supporting path: relative criterion readings — mirror check + cmp + fresh-init fixture + name-level comm -13 vs frozen baseline over the mechanically derived targeted-set-v1 selection
SC-005_evidence=test-evidence/mirror-parity-final.txt; test-evidence/mirror-refresh-verify.txt; test-evidence/distribution-check.txt; test-evidence/us5-repin-check.txt; test-evidence/affected-suite-run.txt; test-evidence/review-repair-selection.txt; test-evidence/review-repair-targeted.txt; test-evidence/review-repair-targeted.names.txt; test-evidence/review-repair-r1.md

SC-006_status=pass
SC-006_value=**Input** 逐字承载：用户授权原文 60 chars + backlog 390 211 chars + backlog 385 306 chars 与派发简报 §1 逐字符一致（assert all present True，rc 0）；implement 复验同读数
SC-006_note=supporting path: SC-006 evidence pointer = test-evidence/verbatim-check.txt (requirements stage) and test-evidence/verbatim-check-implement.txt (T002 re-check); **Input** region unchanged since requirements stage
SC-006_evidence=test-evidence/verbatim-check.txt; test-evidence/verbatim-check-implement.txt

SC-007_status=partial
SC-007_value=变更集（相对 feature base 3152eaa21，REVIEW_HEAD db1e4ecbd 量测）= 192 路径 = EAS 77 具名 + 证据落点类 82（75 pkg6 + 5 pkg7 evidence + 2 close-out evidence：test-evidence/closure-verdict.json、test-evidence/stage-evidence-index.md）+ 具名 out-of-union 33（7 later-stage workflow artifacts + 24 framework stage-accounting records + 2 observer instance registration）；violations 0；结构不变量成立；字面 change_set − (EAS 77 ∪ sink 82) = 33 路径
SC-007_note=supporting path honest reading: five elements present (referent, comparison unit, derivable allowed-delta, complement/invariants, zero undefined aggregates); authored/evidence face fully classified with violations 0; literal complement gap = 33 named out-of-union framework/workflow paths; full change-set list quoted in § Scope readings — SC-007 change-set list
SC-007_evidence=test-evidence/scope-closure.txt; test-evidence/us6-closed-set-claim.txt; verification.md § Scope readings — SC-007 change-set list
SC-007_blocked_at=2026-12-16 (non-environment scope boundary: literal allowed set = EAS 77 named ∪ evidence-sink path family does not explicitly include framework wrap-up accounting records, observer instance registration, or later-stage workflow artifacts)
SC-007_reduced_measurement=feature-authored and evidence face (EAS 77 named + evidence-sink 82 at REVIEW_HEAD db1e4ecbd) classified into EAS classes ∪ evidence-sink class; violations 0; existing specs, existing owner body beyond designated edits, legacy corpus and old plans untouched; structural invariants hold
SC-007_reduced_measurement_run=yes
SC-007_why_reduced_insufficient=reduced reading covers only this line's authoring and evidence changes; literal change-set still contains 33 named out-of-union paths (7 later-stage workflow artifacts, 24 framework stage-accounting records, 2 observer files written by existing wrap-up/observer machinery), so literal change_set ⊆ EAS ∪ evidence-sink does not hold for them and the reduced reading cannot substitute
SC-007_unblock=owner revises requirements/plan/contract allowed-set definition to explicitly include or exclude framework stage-accounting / observer-instance / later-stage workflow artifacts (123 T027 / 124 SC-008 / 125 SC-009 precedent) or a user ruling waives them; then recompute under the literal reading

SC-008_status=pass
SC-008_value=零新机制：结构化检索 0 新源文件（scripts/skills/shared/templates/docs/src）、0 新声明/分类数据文件、0 新门禁脚本、0 新 /speckit.* 命令模板，plan 阶段算子仍为 {G-plan-fact, G-plan-structure} 且 **面数 = 6** 不变；scan-confirmation-gates 30 blocking gates / 0 violations（基线 30/0，delta 0）；写作合规：双语 0 新 mechanical findings、可理解性/Grounded Naming pass、Closed-Set 五要件在、未定义聚合词 0、占位符 0、active 澄清标记 0
SC-008_note=supporting path: structured search + scanner vs baseline + writing compliance audit
SC-008_evidence=test-evidence/zero-new-mechanism.txt; test-evidence/us6-writing-compliance.txt

SC-009_status=pass
SC-009_value=每条新规则定义点计数 = 1（三节契约 + 例外 → requirements-guidelines.md；覆盖语义 → acceptance-hardening.md；算子/调用点 → expression-gates.md；检查名 → driver-gate-roster.yaml）；模板只承载骨架 + 指针；技能/命令/清单/文档引用 owner 路径不复制规则正文；既有 owner 正文零改写（除指定新增节、指针加法与 FR-009/C-205 指定消费面行改写）
SC-009_note=supporting path: definition-point searches + pointer resolution + existing owner body diff
SC-009_evidence=test-evidence/us4-osot-check.txt; test-evidence/us6-writing-compliance.txt

SC-010_status=pass
SC-010_value=声明类语料 49/49 assumptions-required pass（48 既有 + 本特性，fail 0）；未声明 legacy 样本无 finding；既有 spec 目录与旧 plan 零改写（git diff --name-only 3152eaa21..HEAD -- .specify/specs 除 128 外 = 0）；path-marker/closure verdict/Runtime Stack 既有行为不变；受影响套件零新增失败
SC-010_note=supporting path: corpus re-run output + legacy sample + non-retroactive diff + affected suite baseline diff
SC-010_evidence=test-evidence/us5-corpus-safety.txt; test-evidence/us3-non-retroactive.txt; test-evidence/us6-plan-boundary.txt; test-evidence/affected-suite-run.txt

# -- Joint acceptance (in-scope runtime-stack rows) --

RS-002_joint_acceptance=pass
RS-003_joint_acceptance=pass
RS-004_joint_acceptance=pass

## Scope readings — SC-007 change-set list (REVIEW_HEAD db1e4ecbd)

Change set = `git diff --name-only 3152eaa21..REVIEW_HEAD` at the REVIEW_HEAD tree (`db1e4ecbd`)
= **192 paths**. Measurement point: REVIEW_HEAD `db1e4ecbd`; the earlier T043 close-out tree
(`935b9d983`) measured 190 paths (coverage audit baseline in `test-evidence/scope-closure.txt`,
T036/T037 185 paths + 5 pkg7 evidence-sink files), and the close-out commit `db1e4ecbd` adds 2
close-out evidence-sink files (`test-evidence/closure-verdict.json`,
`test-evidence/stage-evidence-index.md`):

```text
Expected Artifact Set named members:              77
Evidence-sink class:                              82  (75 T036 + 5 pkg7 + 2 close-out)
Named out-of-union classes:                       33
  later-stage workflow artifacts:                  7
  framework stage-accounting (declared roots):    24
  framework stage-accounting (observer):           2
violations (unclassified / unauthorized):          0
literal change_set − (EAS 77 ∪ evidence-sink 82): 33  (the named out-of-union paths)
```

SC-006 evidence pointer: `test-evidence/verbatim-check.txt`（requirements 阶段逐字符比对）与
`test-evidence/verbatim-check-implement.txt`（T002 implement 复验）; `**Input**` 区域逐字保留。

### EAS named members (77)

```text
.specify/features.md
.specify/features/128-requirements-sc-acceptance.md
.specify/scripts/python/validate-requirements.py
.specify/shared/declarations/facts/driver-gate-roster.yaml
.specify/shared/guidelines/requirements-guidelines.md
.specify/shared/workflow/acceptance-hardening.md
.specify/shared/workflow/expression-gates.md
.specify/skills/internal/create-plan/SKILL.md
.specify/skills/internal/create-requirements/SKILL.md
.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py
.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md
.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md
.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md
.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md
.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md
.specify/specs/128-requirements-sc-acceptance/data-model.md
.specify/specs/128-requirements-sc-acceptance/feature-ref.md
.specify/specs/128-requirements-sc-acceptance/plan.md
.specify/specs/128-requirements-sc-acceptance/quickstart.md
.specify/specs/128-requirements-sc-acceptance/requirements.md
.specify/specs/128-requirements-sc-acceptance/research.md
.specify/specs/128-requirements-sc-acceptance/tasks.md
.specify/specs/128-requirements-sc-acceptance/verification.md
.specify/templates/plan-template.md
.specify/templates/requirements-template.md
docs/reference/commands/requirements.md
scripts/python/validate-requirements.py
shared/declarations/facts/driver-gate-roster.yaml
shared/guidelines/requirements-guidelines.md
shared/workflow/acceptance-hardening.md
shared/workflow/expression-gates.md
skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
skills/internal/create-plan/SKILL.md
skills/internal/create-requirements/SKILL.md
templates/plan-template.md
templates/requirements-template.md
tests/contract/test_checker_form.py
tests/contract/test_expected_artifact_set_contract.py
tests/contract/test_expression_gate_wiring.py
tests/contract/test_requirements_checker.py
tests/contract/test_requirements_sc_scope_contract.py
tests/contract/test_requirements_sections_contract.py
tests/contract/test_sc_acceptance_gate_contract.py
tests/contract/test_tech_agnostic_exception_contract.py
tests/fixtures/acceptance-hardening/inherited-clean/plan.md
tests/fixtures/acceptance-hardening/inherited-mutation/plan.md
tests/fixtures/acceptance-hardening/positive/plan.md
tests/fixtures/acceptance-hardening/premise-mutation/plan.md
tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md
tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md
tests/fixtures/expression_line/requirements.md
tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md
tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/plan.md
tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/plan.md
tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/plan.md
tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/plan.md
tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/plan.md
tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/missing-sc/plan.md
tests/fixtures/requirements-sc-acceptance/gate/missing-sc/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/no-sc/plan.md
tests/fixtures/requirements-sc-acceptance/gate/no-sc/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/prose-only/plan.md
tests/fixtures/requirements-sc-acceptance/gate/prose-only/requirements.md
tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/plan.md
tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/requirements.md
tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md
tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md
tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md
tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md
tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md
tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md
```

### Evidence-sink class (82)

```text
.specify/specs/128-requirements-sc-acceptance/baseline-failed.txt
.specify/specs/128-requirements-sc-acceptance/coverage-baseline.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-failed.names.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-run.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/a1-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/a2-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/a3-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/merged-report.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r2-a1-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r2-a2-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r2-a3-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r3-a1-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r3-a2-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r3-a3-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r4-a1-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r4-a2-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r4-a3-findings.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/repair-r1.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/repair-r2.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/repair-r3.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/verifier-dispatch.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/checklist-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/checklist-selfcheck.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/checklist-spec-readings.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/checklist-stage-2026-12-16.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/checklist.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/clarify-facts.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/clarify-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/clarify.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/closure-verdict.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/coverage-accounting.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/distribution-check.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/e2-baseline-run.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/flow-class-lookup.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/implement.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/measurements-2026-12-16.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-parity-final.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-refresh-verify.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/plan-audit.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/plan-baseline.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/plan-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/plan-sweep-readings.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/plan.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/pre-analyze.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/pre-change-measurements.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/quickstart-run.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-evidence.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r1-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r1.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r2-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r2.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r3-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/repair-r3.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/requirements-validator.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/requirements.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/scope-closure.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/stage-evidence-index.md
.specify/specs/128-requirements-sc-acceptance/test-evidence/tasks-gates.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/tasks.jsonl
.specify/specs/128-requirements-sc-acceptance/test-evidence/us1-guard-run.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us2-guard-run.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-guard-run.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-non-retroactive.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-osot-check.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-scope-readings.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-corpus-safety.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-repin-check.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-closed-set-claim.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-plan-boundary.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-writing-compliance.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check-implement.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check.txt
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-analyze.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-checklist.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-clarify.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-plan.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-requirements.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-tasks.json
.specify/specs/128-requirements-sc-acceptance/test-evidence/zero-new-mechanism.txt
```

### Named out-of-union classes (33)

later-stage workflow artifacts (7):

```text
.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/01-requirements.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/02-clarify.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/03-plan.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/04-tasks.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/05-checklist.md
.specify/specs/128-requirements-sc-acceptance/checkpoints/06-analyze.md
```

framework stage-accounting — declared accounting roots (24):

```text
.specify/exec-quant/records/20261216T080831295410Z-e07dba02.json
.specify/exec-quant/records/20261216T081434638152Z-e62364f1.json
.specify/exec-quant/records/20261216T083406714080Z-288a5eaa.json
.specify/exec-quant/records/20261216T084454447985Z-6ab6c76a.json
.specify/exec-quant/records/20261216T085757557157Z-1b2a7f23.json
.specify/exec-quant/records/20261216T094210348029Z-f357fce6.json
.specify/feedback/20261216T080831Z-speckit-requirements.md
.specify/feedback/20261216T081440Z-speckit-clarify.md
.specify/feedback/20261216T083449Z-speckit-plan.md
.specify/feedback/20261216T084459Z-speckit-tasks.md
.specify/feedback/20261216T085804Z-skill-create-checklist.md
.specify/feedback/20261216T094210Z-speckit-analyze.md
.specify/retention/closeout/20261216T080835Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-requirements.md
.specify/retention/closeout/20261216T081444Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-clarify.md
.specify/retention/closeout/20261216T083453Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-plan.md
.specify/retention/closeout/20261216T084520Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-tasks.md
.specify/retention/closeout/20261216T085815Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-checklist.md
.specify/retention/closeout/20261216T094215Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-analyze.md
.specify/session/20261216T080826Z-run-determination-speckit-requirements-r20261216t075252z-128.md
.specify/session/20261216T081431Z-run-determination-speckit-clarify-r20261216t075252z-128a.md
.specify/session/20261216T083409Z-run-determination-speckit-plan-r20261216t075252z-128a.md
.specify/session/20261216T084450Z-run-determination-speckit-tasks-r20261216t075252z-128a.md
.specify/session/20261216T085755Z-run-determination-skill-create-checklist-r20261216t075252z-1.md
.specify/session/20261216T094210Z-run-determination-speckit-analyze-r20261216t075252z-128a.md
```

framework stage-accounting — driver observer instance registration (2):

```text
.qoder/agents/sdd-observer-128-requirements-sc-acceptance.agent.md
.specify/agents/instances/sdd-observer-128-requirements-sc-acceptance.agent.md
```

Violations (0): none. Every change-set path is in one of the named categories above; no
unclassified/unauthorized path exists. The 33 out-of-union paths are not reclassified into the
allowed classes; they are recorded as the honest literal containment gap (SC-007 `partial`;
owner revision or user waiver would lift it — see `SC-007_unblock`).

## Completion Gate readings (T044, 2026-12-16)

All five gate check commands from `tasks.md` § Completion Gate were re-run on the close-out tree
(tasks 45/45 closed, both carriers `Implemented`, SC rows + smoke record + evidence final).

### GATE-1 — targeted + related guard suite: zero NEW failures vs recorded baseline

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <GATE-1 17 files> -q --names-out .specify/.tmp/pkg7/gate1-names.txt
10 failed, 340 passed, 384 warnings in 7.74s   exit_code=1 (pytest; 10 failed)
# failed-name list written: .specify/.tmp/pkg7/gate1-names.txt (10 entries) passes=1
$ comm -13 <(sort -u baseline-failed.txt) <(sort -u gate1-names.txt)
(no output; 0 new names)
```

10 failed / 340 passed; all 10 failed names are members of the implement-entry frozen baseline
(`<spec-dir>/baseline-failed.txt`, 285 entries, sha256 `d7399d05…0cfbfc`); `comm -13` name-level
diff is empty → **PASS** (zero NEW failures). Full reading: `test-evidence/affected-suite-run.txt`
(T042), `test-evidence/affected-suite-failed.names.txt`.

### GATE-1 re-reading — review-repair round 1 (2026-12-16)

Selection: `targeted-set-v1` (algorithm owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3;
selection record `test-evidence/review-repair-selection.txt`), `stage_base=db1e4ecbd`,
`changed_paths` = `git diff --name-only --diff-filter=ACMR db1e4ecbd..HEAD` (31) ∪ `git status --porcelain` (0) = 31 paths;
feature short name `requirements-sc-acceptance`, delivery surfaces `skills/external/sdd-loop-driver` and
`docs/reference/skills/sdd-loop-driver.md`; candidates 657; selected **439** files (`LC_ALL=C sort -u`,
sha256 `c91d787979fafbcc3f7a1e9785fa5124a2da26caba44e6b8bdf49a1f50a5c7e7`).

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh $(cat <439 selected paths>) -q --names-out .specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-targeted.names.txt
204 failed, 8865 passed, 4 skipped, 1154 warnings in 93.88s (0:01:33)   # parallel pass
2 failed, 15 passed, 9080 deselected, 6 warnings in 24.81s             # serial pass
# failed-name list written: ... (206 entries) passes=2   exit_code=1 (pytest; 206 failed)
$ LC_ALL=C comm -13 <(LC_ALL=C sort -u baseline-failed.txt) <(LC_ALL=C sort -u review-repair-targeted.names.txt)
(no output; 0 new names)
```

206 failed / 8880 passed / 4 skipped; all 206 failed names are members of the implement-entry frozen baseline
(`<spec-dir>/baseline-failed.txt`, 285 entries, sha256 `d7399d05…0cfbfc`); `comm -13` name-level diff is empty
→ **PASS** (zero NEW failures). The review's 6 baseline-outside names (4 `test_pre_analyze_clause_form.py`,
2 `test_isomorphism_map.py`) are no longer present. Full reading: `test-evidence/review-repair-targeted.txt`,
`test-evidence/review-repair-targeted.names.txt`; repair record `test-evidence/review-repair-r1.md`.

### GATE-2 — every mirror obligation byte-identical

```text
$ python3 scripts/python/sync-mirrors.py --check
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
ok    shared/ == .specify/shared/ (140 files, byte-identical)
(6 projections ok)   exit_code=0
$ cmp <source> <mirror>   # rows 1–10: all exit 0
```

No NEW drift against the T001 pre-edit baseline; `cmp` exits 0 for each of the 10 touched
source/mirror pairs → **PASS**. Readings: `test-evidence/mirror-refresh-verify.txt` (T041),
`test-evidence/mirror-parity-final.txt`.

### GATE-3 — no open task rows

```text
$ grep -cE '^- \[[ >]\]' .specify/specs/128-requirements-sc-acceptance/tasks.md
0   exit_code=0
```

45/45 task rows closed (`[X]`, zero `[ ]`, zero `[>]`) → **PASS**.

### GATE-4 — final-path pass + smoke record present

```text
final-path criteria (**Path**: final): SC-001, SC-002, SC-003
SC-001 → pass ; SC-002 → pass ; SC-003 → pass
SC-NNN_status rows: 10 (SC-001…SC-010; the 10 SC definitions each carry exactly one status row)
smoke record: smoke_command count=1 ; smoke_exit_code count=1 value=0 ;
              smoke_evidence_path count=1 → .specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt
evidence exists: true ; non-empty: true (smoke exit 0, 59 passed)
```

Every `final`-path criterion carries `pass` and the feature's smoke record is present exactly once
with exit 0 and an existing non-empty evidence file → **PASS**.

### GATE-5 — red-run record complete and valid

```text
(A) awk block scan over verification.md → exit 0 (one labeled block; each of the five keys once; no key outside a block)
(B) red_run_exit_code total=1 nonzero=1
(C) red_run_failing_count total=1 positive=1
(D) red_run_evidence_path → .specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt ; test -s rc=0
(E) red_run_command total=1 nonempty=1
RUN→READ: names count=42 == failing_count=42 ; entries de-duplicated and sorted (separator ", ") ;
          label = tests/contract/test_requirements_sections_contract.py, tests/contract/test_tech_agnostic_exception_contract.py,
                  tests/contract/test_sc_acceptance_gate_contract.py, tests/contract/test_requirements_sc_scope_contract.py
          (the same test set as the T007 red-first claim and the smoke selection)
```

All five legs hold; the red-run record is valid and matches the T007 red-first evidence → **PASS**.

### Final-tree pre-analyze gate readings (review-repair round 1, 2026-12-16)

The T040 checklist note originally quoted an undefined SC id literal; `dangling-id` scans
formal spec markdown for `SC-NNN` references, so all three stages read `decision=fail` on the
REVIEW_HEAD tree (F3/F7). The note now names the fixture's undefined SC id without a literal,
and the final tree re-run reads:

```text
$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage requirements --repo .
pre-analyze-check: stage=requirements decision=pass errors=0 advisories=0 waived=0
$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage plan --repo .
pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage tasks --repo .
pre-analyze-check: stage=tasks decision=pass errors=0 advisories=0 waived=0
```

All three stages read `decision=pass`, `errors=0`, `advisories=0`, `waived=0`
(`fr=22`, `sc=10`, `tasks=45`, `clauses=34`, `files=13`). Evidence: `test-evidence/review-repair-gates.txt`, `test-evidence/review-repair-r1.md`.

### Closure verdict (status-landing judgement)

```text
closure_verdict=accept
closure_exit_code=0
closure_claimed_status=Implemented
closure_final_path=pass 3 / total 3 (blocked 0 / deferred 0 / fail 0 / partial 0 / unknown 0)
closure_completion_conditions=every_final_path_pass=true no_open_rows=true smoke_record_pass=true status_row_per_criterion=true
closure_tasks=closed 45 / deferred 0 / in_progress 0 / open 0
closure_reasons=[]
closure_waived=[]
```

Reading: `closure-acceptance-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --repo .`
was run before the carrier flip (claimed status `Planned`: verdict `accept`, final_path 3/3 pass,
reasons empty) and again on the close-out tree after the flip (claimed status `Implemented`:
verdict `accept`, final_path 3/3 pass, four completion conditions all true, tasks 45/45 closed,
smoke record pass, reasons empty). The status-landing procedure of
`.specify/skills/internal/implement-feature/SKILL.md` § Step 9 was followed: accept first, then the
two carriers `Planned → Implemented`, then re-validation on the tree being closed.

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c
HARD_GATE_END_SHA=db1e4ecbdea4caa8091ae28126308365f3f0605f
`base` 取本线 feature base `3152eaa21`（`requirements.md` 首次落盘提交 `1ea8eff48` 的祖父：`1ea8eff48` 的第一父提交为 observer 实例提交 `801a4837b`，其第一父即 `3152eaa21`）。`end` 行由实现阶段在收尾提交中写入**收尾前的候选树**（即 `CLOSURE_READING_COMMIT`），由驱动 U4 在收尾提交落账后重写为该收尾提交本身并在 `base..end` 上复跑 `tests/contract/test_closure_hard_gate.py`（owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）。被测树的读数身份见 `test-evidence/stage-evidence-index.md`。
