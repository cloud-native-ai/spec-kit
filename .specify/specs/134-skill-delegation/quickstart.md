# Quickstart — 134-skill-delegation 快速验证路径

**Spec**: `.specify/specs/134-skill-delegation/requirements.md`
**Plan**: `.specify/specs/134-skill-delegation/plan.md`
**Date**: 2026-12-21

## 读法约定

- **执行验证规则**（Post-Generation Quality Gate）：本文件每条可执行命令示例都标注验证路径。**S-1 基线**在 plan 阶段已实际执行并贴出真实读数；**S-2…S-11 计划场景**是 implement 阶段才存在的行为示例，逐例声明 **Premises**（该示例所依赖的旗标、ID 形态、计数、文件位置或工具行为假设）与 **Verification route (b)**（实现阶段由具名契约测试钉住示例的命令、前置条件与期望退出码/字段；本阶段不执行它们）。
- 所有命令假定从仓库根运行；检查器尚未实现（plan 阶段无实现改动），其示例仅在 implement 之后可按原样执行。
- 测试唯一入口：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <路径>`（缺省 xdist 形态，参数原样转交）。

## S-1 已执行基线（plan 阶段，2026-12-21）

**Premises**：worktree `134-skill-delegation` 位于 feature base `8dd79206e5d987b89496f2b2e22330daf2b7f5a6` 之上（plan 设计制品已落盘）；`requirements.md` 已 clarify（464 行 / 15 shared strings）；`shared/declarations/contract.yaml` 仍为 51 facts 基线；无实现改动。

**Verification route (a) 已执行**（完整输出与命令逐字见 `test-evidence/plan-gates.txt` 与 `test-evidence/research-measurements.txt`）：

| 命令 | 实测读数 |
|------|----------|
| `python3 .specify/scripts/python/validate-requirements.py .specify/specs/134-skill-delegation/requirements.md` | `status: ok`；7 项 check 全 pass；`scanned: 464 lines, 44 definition rows, 15 shared strings`；`0 error(s), 0 warning(s)`；exit 0 |
| `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/134-skill-delegation --stage plan --repo .` | `decision=pass`，0 errors；advisories=103 均为计划交付缺失路径 `missing-path`（expected）；`fr=34 sc=10 clauses=60 files=11`；exit 0 |
| `python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/134-skill-delegation` | `status: ok`；`scanned: 566 lines, 3 record(s)`；`0 error(s), 0 warning(s)`；exit 0 |
| `python3 scripts/python/clause_extract.py .specify/specs/134-skill-delegation/contracts/*.md` | 4 文件 `form=md-bold-closed`：12 + 12 + 21 + 15 = 60 clauses `C-01…C-60` 连续 |
| `python3 scripts/python/sync-mirrors.py --check` | rc 0：`templates` 23 / `skills/external` 540 / `skills/internal` 163 / `agents` 20 / `scripts` 144 / `shared` 148 files byte-identical；6 条 projection ok |
| `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:134-skill-delegation" --format json` | `flow_class=execution` / `flow_type=-` / `source=declaration` |
| `python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/134-skill-delegation --repo .` | `decision=overlap`、`checked_specs=115`、`current_paths=23`、`overlaps=180`（same-path 147 / nested-path 33）；全部裁定见 `feature-ref.md` §8；exit 1 |

## S-2 owner 文档与相邻边界存在性（planned）

**Status**: planned（implement 阶段后生效）
**Premises**：`shared/definitions/skill-delegation-definitions.md`（+镜像）落盘；owner 页含定义、责任主体、12 行边界表、两形态矩阵、输入/输出与递归节、后处理归属、接线面；既有 owner（`superagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md`、131 owner）相对 feature base 逐字节未改。
**Verification route (b)**：`tests/contract/test_skill_delegation_owner_contract.py::test_owner_doc_exists_sections_and_single_definition_point`、`::test_boundary_table_rows_and_owner_pointers`、`::test_existing_owner_docs_untouched_and_no_second_definition` 钉住 owner 文档章节、边界行与不可触碰面（C-01…C-06, C-11）。

## S-3 形态选择矩阵夹具（planned）

**Status**: planned
**Premises**：owner 文档声明形态闭集 `isolated-subagent` / `inline-session` 与封闭内联理由 `session-bound-context` / `no-isolated-carrier` / `interactive-continuity`；夹具行集（有界任务+合法承载→隔离；三理由各一行→内联并记录理由码；非法理由/无理由/省事更快简单成本→拒绝；`no-isolated-carrier` 无载体探针读数→拒绝）由测试内联声明并在 owner 页文本上断言。
**Verification route (b)**：`tests/contract/test_skill_delegation_owner_contract.py::test_form_selection_matrix_rows_pinned` 与 `::test_inline_reason_closed_set_and_illegal_rejection` 钉住（C-13…C-17, V-18）。

## S-4 输入/输出契约与失败传播夹具（planned）

**Status**: planned
**Premises**：owner 文档输入字段表逐字段指向既有信封 owner；回传必填项清单 7（隔离）/5（内联）；失败传播按 `fast-fail.md` 与 Termination 既有值集。
**Verification route (b)**：`tests/contract/test_skill_delegation_owner_contract.py::test_input_payload_fields_map_to_existing_envelopes`、`::test_return_required_fields_and_incomplete_refusal`、`::test_failure_propagation_and_inline_preservation` 钉住（C-18…C-24, V-19）。

## S-5 递归/循环/深度/预算/写域与反嵌套边界（planned）

**Status**: planned
**Premises**：owner 文档声明 depth 0 根 + 至多 2 条委派边、`delegation-cycle` / `delegation-depth-exceeded` 理由、槽位/预算不放大、写域规则、嵌套 SDD 正交；`subagent-definitions.md` § Dispatch-Time Governance Obligation 原三禁逐字保留且追加 allowance 句，`skills/internal/run-agent/SKILL.md` anti-nesting 块含同一句且原守卫字面量保留；`superagent-definitions.md` 未改；driver/loop roster 初值仅 `sdd-loop-driver`。
**Verification route (b)**：`tests/contract/test_skill_delegation_owner_contract.py::test_chain_rules_and_depth_cap`、`::test_anti_nesting_additive_boundary_and_sync`、`::test_nested_sdd_orthogonality_and_untouched_superagent` 钉住（C-25…C-31）。

## S-6 检查器 CLI 与退出码（planned）

**Status**: planned（`scripts/python/skill-delegation-check.py` 不在 plan 阶段存在——本示例按其已钉 CLI 契约书写，由 route (b) 钉住）
**Premises**：脚本已实现于 `scripts/python/skill-delegation-check.py`（+镜像），仅标准库、只读；动作面 `--action check`；选项 `--repo <root>`（缺省脚本树根）与 `--format text|json`；`framework-source` 树（本仓）与 `client-install` 树（含 `.specify/skills`）均可探测；合法声明输入 exit 0，违规夹具 exit 1，缺失/坏 fact 或不可读输入 exit 2；`--help`/`--version` 零副作用且未声明选项 exit 2；`test-evidence/` 证据落点属已有目录。
**Verification route (b)**：`tests/contract/test_skill_delegation_validator_contract.py::test_checker_help_version_and_unknown_option`、`::test_checker_repo_tree_pass_and_exit_zero`、`::test_checker_missing_and_malformed_fact_exit_two`、`::test_checker_zero_write_and_deterministic_output` 钉住。

```bash
# 合法输入 → exit 0, verdict=pass, findings=[]
python3 scripts/python/skill-delegation-check.py --action check --repo . --format json

# 缺失事实的临时树 → exit 2（stderr 含 owner-unavailable 降级标签，stdout 无 pass 信封）
python3 scripts/python/skill-delegation-check.py --action check --repo /tmp/skill-del-fixture --format json

# 旗标面（零副作用）
python3 scripts/python/skill-delegation-check.py --help
python3 scripts/python/skill-delegation-check.py --version
python3 scripts/python/skill-delegation-check.py --unknown-flag
```

## S-7 声明解析与七类 finding 夹具（planned）

**Status**: planned
**Premises**：声明文法（H2 `## Delegation Declaration`、`- \`<target>\` — <condition>`、U+2014 分隔、空/缺席=不委派）与目标归一化按 `skill-reference-definitions.md` 接受形式与 NP-2…NP-8；七类 finding 标签见 fact；夹具技能树在 `tmp_path` 中以 `shared/declarations/` 与 `skills/{external,internal}/` 构造。
**Verification route (b)**：`tests/contract/test_skill_delegation_validator_contract.py::test_declaration_grammar_valid_and_malformed_fixtures`、`::test_each_finding_label_has_a_red_fixture`（7 标签逐一命中）、`::test_self_and_static_cycle_findings`、`::test_duplicate_and_driver_target_findings` 钉住（C-32…C-34, C-43, V-02…V-08）。

## S-8 未声明审计的包含/排除边界（planned）

**Status**: planned
**Premises**：审计只扫 `SKILL.md` 正文；候选=单反引号 span 归一化为 `skill`（非自身、非 `run-skills`）；句级执行 cue 来自 fact；排除组来自 fact（pointer/handoff/inbound/negation/runner）。
**Verification route (b)**：`tests/contract/test_skill_delegation_validator_contract.py::test_undeclared_execution_reference_is_flagged`、`::test_audit_exclusions_a_to_g_never_flag`（阅读指针/软交接/自身/声明节/围栏代码/占位路径/runner 与命令面回退各一行）、`::test_references_files_are_out_of_audit_scope` 钉住（C-39…C-41, V-09…V-13）。

## S-9 回填后零误差与接入面（planned）

**Status**: planned
**Premises**：8 个既有技能完成 `## Delegation Declaration` 回填（11 条边，C-47 精确清单）；模板/脚手架指针登记且脚手架缺省无活动声明节；create-skills / improve-skills / run-skills / run-agent 接入面已落；镜像经 `sync-mirrors.py --write` 生成。
**Verification route (b)**：`tests/contract/test_skill_delegation_validator_contract.py::test_backfilled_tree_has_zero_findings`（真实仓库树 exit 0）、`tests/contract/test_skill_delegation_surfaces_contract.py::test_eight_skill_declaration_sections_exact`、`::test_template_and_scaffold_default_no_declaration`、`::test_authoring_and_runtime_integration_pointers`、`::test_mirrors_and_contract_registration` 钉住（C-44, C-46…C-48, C-57）。

## S-10 后处理归属与引擎回归（planned）

**Status**: planned
**Premises**：既有 `feedback-utils.py` / `run-determination.py` / `exec-quant.py` 未改；隔离临时 store + 同一 run id + 两个不同 `unit_id`（命令 + `skill:<name>`）；重复同键第二次返回 `duplicate: true` 且不写第二条；`--complexity simple` 返回 `{"skipped": "simple-unit"}`；`--feature` / `--feature-id` 随记录写入；`none`/`0` 不被用作 `not_evaluated` 替代；`stage-prompts.md` 的 `WRAPUP-DEFERRED: <原因>` 与 `stateful-skill-definitions.md` STATE-SYNC 行文本未改。
**Verification route (b)**：`tests/integration/test_skill_delegation_postprocessing.py::test_per_unit_records_share_run_id_and_distinct_unit_ids`、`::test_duplicate_and_simple_unit_semantics`、`::test_feature_flags_and_readonly_deferred_pointer`、`::test_state_sync_and_single_owner_pointers` 钉住（C-49…C-53）。

## S-11 变异演练与守卫/镜像核对（planned）

**Status**: planned
**Premises**：守卫经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <path>` 运行；变异在临时副本或工作树内施加并复原；既有失败名基线在 implement 阶段冻结（EP-005）。
**Verification route (b)**：`tests/contract/test_skill_delegation_validator_contract.py` 与 `tests/contract/test_skill_delegation_surfaces_contract.py` 覆盖回填与禁令守卫；实现阶段记录 `test-evidence/mutation-drills.txt`（①移除 forbidden-target 判决 → 守卫转红；②删 `sdd-loop-driver` 的 `run-agent` 声明条目 → 回填零误差守卫转红）与 `test-evidence/scope-closure.txt`（`comm -13` 空、EAS 归类违规 0、`sync-mirrors.py --check` 零新增漂移）。
