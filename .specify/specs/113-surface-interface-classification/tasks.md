# Tasks: Surface Interface Classification（表面接口分类）

**Requirement ID**: 113
**Requirement Key**: `113-surface-interface-classification`
**Related Feature**: 113 Surface Interface Classification（表面接口分类） — `.specify/features.md` 行 113；本阶段维持 `Planned`，不推进生命周期
**Input**: Design documents from `.specify/specs/113-surface-interface-classification/`
**Prerequisites**: plan.md（Technical Context / Project Structure / Mirror Obligations / EP-001…EP-011 / Inherited Blockers）、requirements.md（18 FR / 6 SC / A-01…A-08 / 3 clarification rulings / STR-001…STR-004）、research.md（M-001…M-038 / D-001…D-014）、data-model.md（E-1…E-11 / I-1…I-26 / 6 state domains）、contracts/ ×6（C-101…C-112 / C-201…C-210 / C-301…C-312 / C-401…C-410 / C-501…C-508 / C-601…C-610，共 62 条款）、quickstart.md（8 scenarios）、feature-ref.md

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" 为 NON-NEGOTIABLE：“Write or update tests BEFORE implementing new behavior (Red-Green-Refactor)”且要求 unit / regression / contract 三类测试；plan PA8 已判 ON。本特性交付可执行检查器、生成器改动与大型声明面，测试形态 = unit（检查器行为）+ contract（所有者页/标记/声明/文档投影/迁移等价）；文档与模板面由结构契约测试承接，不冒充运行时测试。）

**Tests**: 红先证据的唯一落点 `.specify/specs/113-surface-interface-classification/notes/red-first-evidence.md`（每支测试一条：命令、真实输出、退出码）。失败测试名集的捕获与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本文件只给路径与命令。测试执行唯一入口 `bash scripts/bash/run-tests.sh`；解释器解析见 § Environment Prerequisites。迁移/回归例外（沿用既有行为的守卫测试只能在其实现之后转绿）：T011、T015、T032 以显式 `[blockedBy:]` 排在其被测实现之后。

**Organization**: 按用户故事组织——US1（原则固化：唯一所有者页 + 宪法/指令指针 + 模板强制分类，P1）、US2（全量分类：每个命令与技能恰一个分类，检查器零缺口，P1）、US3（人读面无参可用：默认自然语言回应 + humanize 无参实例，P1）、US4（机读面契约化：程序化契约 + fail-closed 寻址，P2）、US5（分批改造与零回归：B1…B4 证据、机器契约差异为零、完成判据，P2）。

## Definition of Done (DoD)

- DoD-1: 全部任务行为 `[X]`；若出现 `[~]`，其理由逐条记录在 `.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md` 的 `deferred_tasks=`（`verification.md` 由 spec 侧派生，不在本阶段写）。
- DoD-2: 交付面齐备——所有者页 `shared/definitions/surface-interface-definitions.md`、检查器 `scripts/python/surface-interface-check.py`（`check` / `inventory` / `lookup`）、生成器分类 token、33 个命令模板的 `classification: external` 与 `## Default Response`、18 个 external 技能的 `## Default Response`、43 个 internal 技能的 `## Programmatic Contract`、humanize `session-summary` 分支、`/speckit.skills` run 意图守卫、31 份既有命令文档的面向行、治理指针（宪法/指令/框架地图/skills 指南/术语表）。
- DoD-3: 62 条契约条款逐条恰认领一次并在其绿点行转绿；八类 finding 各有可转红的逆向样本；标记迁移等价性在 61 个技能上实测 0 分歧。
- DoD-4: 分类覆盖率 100%：运行时枚举 94 个表面（33 命令 + 18 external 技能 + 43 internal 技能），`check` 零 findings，无未分类、冲突或悬空。
- DoD-5: 人读面验收——51 个 external 表面都声明三触发行为；humanize 无参产出五节摘要、空会话明说、无人值守不阻塞且零派发零写入；IP-05 五行路由与 IP-07 既有锚点同时成立。
- DoD-6: 零回归——机器契约差异仅含本特性声明的 additive 交付（33 个命令模板 frontmatter 各新增一个 `classification` 键）与两条已记录替代（§1.5 来源判据迁移；humanize 空参行为按 FR-010 替换），无其他 flag/退出码/schema 变化；镜像与每工具副本相对批前基线零新增漂移；目标回归集的失败名集与实现基线一致。
- DoD-7: SC-001…SC-006 在 `test-evidence/verification-input.md` 逐条记录状态、命令与证据指针；`final` 路径判据（SC-002、SC-003）记 `pass` 并带 smoke 记录（`smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=` 存在且非空）。

**DoD Status**: green — 49/49 rows `[X]`; SC-001…SC-006 recorded in `test-evidence/verification-input.md` (2026-11-28)

## Completion Gate

- GATE-1: 任务文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/113-surface-interface-classification/tasks.md` exit 0（0 error；WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`）。
- GATE-2: 跨产物一致 — check: `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/113-surface-interface-classification --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/pre-analyze-tasks.txt`）。
- GATE-3: FR / SC / 条款覆盖 — check: 本文件 § Requirement Coverage Map 覆盖 18 条 FR 与 6 条 SC；§ Clause Coverage & Green Partition 的 62 条逐条恰认领一次；`account-clause-coverage.py` 对 113 报 `status: ok` 且 FR 18/18。
- GATE-4: final 路径成功判据 + smoke 记录 — check: 派生的 `verification.md` 中 `**Path**` 为 `final` 的 SC-002 与 SC-003 全部 `pass`，且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates；本行只给检查，不复制阈值）。
- GATE-5: 镜像与副本收敛 — check: `python3 .specify/scripts/python/sync-mirrors.py --check` 的漂移成员集相对 `notes/pre-change-measurements.md` 记录的基线无新增成员；`python3 scripts/python/regen-command-copies.py --check` exit 0；`.specify/scripts/python/surface-interface-check.py` 与源副本均回答 `--help` / `--version`。
- GATE-6: 分类与声明面收口 — check: `python3 scripts/python/surface-interface-check.py --action check --format text --repo .` exit 0 且零 findings；声明守卫（`tests/contract/test_surface_interface_declarations.py`）与文档漂移守卫转绿。
- GATE-7: 门控中性 — check: `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 相对 `test-evidence/scan-confirmation-gates-baseline.txt`（30 blocking / 0 violations）零新增命中。
- GATE-8: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/113-surface-interface-classification/tasks.md` 返回 0。

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-11-28；affected: 全部引擎行与测试行。
- pytest（经唯一测试入口）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc **1**；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `4 tests collected in 0.12s` @ 2026-11-28；`/usr/local/bin/python3 -m pytest --version` → `pytest 8.4.2`；affected: 全部测试执行行（T014、T015、T022、T026、T033、T038、T046、T047、T048、T049）。实现阶段 MUST 按 runner 的解释器阶梯解析出带 pytest 的解释器（本 worktree 已实测 `SPECKIT_PYTHON=/usr/local/bin/python3`）；若仍不可得，测试行保持阻塞并如实上报，MUST NOT 声称绿。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-11-28；affected: 镜像 / 副本 / 证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有 CLI，无构建、无拉取、无网络、无守护进程 @ 2026-11-28；affected: none。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。本文件的 `[P]` 只出现在测试编写行与彼此独立的文件族行。
- **[Story]**: 用户故事标签（`[US1]`…`[US5]`），只出现在用户故事阶段的任务行；Setup / Foundational 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。62 条分区：surface-classification C-101…C-110 与 surface-interface-checker C-201…C-210 → T014；marker-migration C-501…C-508 → T015；human-facing-response C-301…C-312 → T033；machine-facing-contract C-401…C-407 → T038；surface-classification C-111/C-112、machine-facing C-408…C-410、rollout-zero-regression C-601…C-610 → T049。每条恰一行认领，认领行序与条款序号单调一致；测试编写行不携带 `[green:]`。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `test-evidence/verification-input.md` 的 `deferred_tasks=`）。

## Path Conventions

- **框架源（编辑面）**: `shared/definitions/`、`skills/`、`scripts/python/`、`src/specify_cli/`、`templates/`、`docs/`、`tests/`。
- **生成面（MUST NOT 手改）**: `.specify/shared/**`、`.specify/scripts/**`、`.specify/skills/**`、`.specify/templates/**`（由 `sync-mirrors.py` 投影）；每工具命令副本 `.claude/commands/speckit.<stem>.md`、`.github/prompts/speckit.<stem>.prompt.md`、`.qoder/commands/speckit.<stem>.md`、`.opencode/command/speckit.<stem>.md`（由 `regen-command-copies.py` 生成）。
- **治理面（只经其自身流程落盘）**: `.specify/constitution.md`（T017，经 manage-constitution 流程）、`.specify/instructions.md` 与兼容符号链接（T018，经 manage-instructions 流程）、`.specify/glossary.md`（T021，经 glossary 协议）。
- **证据落点（本特性）**: `.specify/specs/113-surface-interface-classification/notes/` 下的 `pre-change-measurements.md`、`red-first-evidence.md`、`quickstart-run.md`；`test-evidence/` 下的 `rollout-B0.md`…`rollout-B4.md`、`rollout-B1-inventory.txt`、`rollout-B1-classification.txt`、`rollout-final.txt`、`machine-contract-diff.txt`、`regression.txt`、`verification-input.md`、`scan-confirmation-gates-baseline.txt`、`tasks-validator.txt`、`pre-analyze-tasks.txt`；覆盖基线 `coverage-baseline.txt`。
- **只读面（零修改）**: `.specify/specs/113-surface-interface-classification/{requirements.md,plan.md,data-model.md,contracts/,quickstart.md,research.md,feature-ref.md}`（plan-owned）；`.specify/specs/080-humanize-run-output/data-model.md`（dated design record，MUST NOT edit）；`.specify/.gitignore`；其他规格的 `.specify/specs/**` 与 `.specify/features/**`。
- **共享写入面（串行）**: `shared/definitions/surface-interface-definitions.md`、`scripts/python/surface-interface-check.py`、`tests/contract/test_surface_interface_declarations.py`、`tests/contract/test_surface_interface_contract.py`、`test-evidence/` 证据文件——同一文件永不由两行并行写。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T007, T017, T018, T020 | FR-007 | T027, T029, T030, T033 | FR-013 | T028, T033 |
| FR-002 | T005, T006, T007, T009, T010, T011, T019, T021, T024 | FR-008 | T008, T034, T035, T036, T037, T038 | FR-014 | T006, T019, T022 |
| FR-003 | T005, T008, T012, T023, T024, T025, T043 | FR-009 | T027, T029, T030, T033 | FR-015 | T020, T039, T040, T041, T042, T049 |
| FR-004 | T005, T008, T014, T025, T026 | FR-010 | T028, T031, T032, T033, T047 | FR-016 | T006, T017, T018, T049 |
| FR-005 | T027, T029, T030, T033 | FR-011 | T016, T023, T025, T045, T046 | FR-017 | T006, T024, T025 |
| FR-006 | T028, T033 | FR-012 | T002, T010, T011, T015, T043, T044, T045, T048, T049 | FR-018 | T005, T034, T035, T038 |

| SC | Rows |
|----|------|
| SC-001 | T023, T025, T026, T046 |
| SC-002 | T027, T029, T030, T033, T047 |
| SC-003 | T028, T031, T032, T033, T047 |
| SC-004 | T034, T035, T036, T037, T038, T047 |
| SC-005 | T002, T011, T015, T043, T044, T048 |
| SC-006 | T006, T017, T019, T022, T045, T046, T049 |

## Clause Coverage & Green Partition

62 条机器可判定条款逐条恰认领一次。测试编写行不携带 `[green:]`；认领落在各阶段末尾的验证行（运行测试并写证据），验证行以 “Run … against <path>” 形式把测试文件作为只读目标引用，因此无 `green-path-divergence`、无 `green-clause-collision`，每份契约内认领序号随行序单调。

| Contract | Clause | Pinning test | Green point |
|----------|--------|--------------|-------------|
| `contracts/surface-classification.contract.md` | C-101 | `test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once` | T014 |
| `contracts/surface-classification.contract.md` | C-102 | `test_surface_interface_contract.py::test_marker_carrier_split` | T014 |
| `contracts/surface-classification.contract.md` | C-103 | `test_surface_interface_check.py::test_missing_duplicate_invalid_named` | T014 |
| `contracts/surface-classification.contract.md` | C-104 | `test_surface_interface_check.py::test_command_entry_conflict` | T014 |
| `contracts/surface-classification.contract.md` | C-105 | `test_surface_interface_check.py::test_layer_conflict_no_silent_pick` | T014 |
| `contracts/surface-classification.contract.md` | C-106 | `test_surface_interface_check.py::test_mode_detection_and_truncation` | T014 |
| `contracts/surface-classification.contract.md` | C-107 | `test_surface_interface_contract.py::test_copy_projection_inherits` | T014 |
| `contracts/surface-classification.contract.md` | C-108 | `test_surface_interface_contract.py::test_no_second_data_file` | T014 |
| `contracts/surface-classification.contract.md` | C-109 | `test_surface_interface_check.py::test_dangling_marker` | T014 |
| `contracts/surface-classification.contract.md` | C-110 | `test_surface_interface_contract.py::test_declared_not_inferred` | T014 |
| `contracts/surface-classification.contract.md` | C-111 | `test_surface_interface_declarations.py::test_docs_projection_drift` | T049 |
| `contracts/surface-classification.contract.md` | C-112 | `test_surface_interface_contract.py::test_axes_and_network_boundaries`（完成时重跑审计） | T049 |
| `contracts/surface-interface-checker.contract.md` | C-201 | `test_surface_interface_check.py::test_cli_surface_and_guard` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-202 | `test_surface_interface_check.py::test_check_enumerates_source_tree` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-203 | `test_surface_interface_check.py::test_finding_kinds_closed` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-204 | `test_surface_interface_check.py::test_exit_codes_and_truncation` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-205 | `test_surface_interface_check.py::test_inventory_view_fields` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-206 | `test_surface_interface_check.py::test_lookup_returns_human_entry`（fixture 内 internal 技能带声明） | T014 |
| `contracts/surface-interface-checker.contract.md` | C-207 | `test_surface_interface_check.py::test_read_only_and_help` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-208 | `test_surface_interface_check.py::test_client_mode_agreement` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-209 | `test_surface_interface_check.py::test_text_json_parity` | T014 |
| `contracts/surface-interface-checker.contract.md` | C-210 | `test_surface_interface_contract.py::test_engine_literals_pinned` | T014 |
| `contracts/human-facing-response.contract.md` | C-301 | `test_surface_interface_declarations.py::test_all_external_surfaces_cover_triggers` | T033 |
| `contracts/human-facing-response.contract.md` | C-302 | `test_surface_interface_declarations.py::test_response_kind_closed` | T033 |
| `contracts/human-facing-response.contract.md` | C-303 | `test_humanize_session_summary.py::test_fact_anchors_traceable` | T033 |
| `contracts/human-facing-response.contract.md` | C-304 | `test_humanize_session_summary.py::test_empty_session_no_fabrication` | T033 |
| `contracts/human-facing-response.contract.md` | C-305 | `test_surface_interface_declarations.py::test_no_bare_usage_default` | T033 |
| `contracts/human-facing-response.contract.md` | C-306 | `test_surface_interface_declarations.py::test_default_value_without_flags` | T033 |
| `contracts/human-facing-response.contract.md` | C-307 | `test_surface_interface_declarations.py::test_default_response_block_present` | T033 |
| `contracts/human-facing-response.contract.md` | C-308 | `test_surface_interface_declarations.py::test_standard_pointer_and_override` | T033 |
| `contracts/human-facing-response.contract.md` | C-309 | `test_surface_interface_declarations.py::test_rules_explicit_and_reproducible` | T033 |
| `contracts/human-facing-response.contract.md` | C-310 | `test_humanize_session_summary.py::test_unattended_does_not_block` | T033 |
| `contracts/human-facing-response.contract.md` | C-311 | `test_humanize_session_summary.py::test_five_sections_from_session` | T033 |
| `contracts/human-facing-response.contract.md` | C-312 | `test_humanize_session_summary.py::test_zero_dispatch_zero_write`；`test_humanize_command_surface.py::test_ip05_routing_table_order`（五行）与 `::test_ip07_no_input_usage_and_hint`（保留） | T033 |
| `contracts/machine-facing-contract.contract.md` | C-401 | `test_surface_interface_declarations.py::test_internal_contract_blocks_present` | T038 |
| `contracts/machine-facing-contract.contract.md` | C-402 | `test_surface_interface_declarations.py::test_contract_fields_or_standard_pointer` | T038 |
| `contracts/machine-facing-contract.contract.md` | C-403 | `test_surface_interface_declarations.py::test_human_entry_resolves_or_none` | T038 |
| `contracts/machine-facing-contract.contract.md` | C-404 | `test_surface_interface_contract.py::test_internal_not_human_registered` | T038 |
| `contracts/machine-facing-contract.contract.md` | C-405 | `test_surface_interface_contract.py::test_fail_closed_no_half_actions`（fixture 驱动） | T038 |
| `contracts/machine-facing-contract.contract.md` | C-406 | `test_surface_interface_contract.py::test_fail_closed_no_half_actions`（同一 fixture 的零动作腿） | T038 |
| `contracts/machine-facing-contract.contract.md` | C-407 | `test_surface_interface_contract.py::test_skills_run_intent_guard` | T038 |
| `contracts/machine-facing-contract.contract.md` | C-408 | batch evidence：`test_migration_distribution.py` / `test_script_interface_contract.py` 语义不变 | T049 |
| `contracts/machine-facing-contract.contract.md` | C-409 | `test_surface_interface_declarations.py::test_internal_docs_presentation` | T049 |
| `contracts/machine-facing-contract.contract.md` | C-410 | `test_surface_interface_contract.py::test_axes_and_network_boundaries`（完成时重跑审计） | T049 |
| `contracts/marker-migration.contract.md` | C-501 | `test_surface_interface_contract.py::test_marker_single_meaning` | T015 |
| `contracts/marker-migration.contract.md` | C-502 | `test_script_interface_contract.py::test_1_5_path_only` | T015 |
| `contracts/marker-migration.contract.md` | C-503 | `test_script_interface_contract.py::test_emit_rule_without_marker_limb` | T015 |
| `contracts/marker-migration.contract.md` | C-504 | `test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once` | T015 |
| `contracts/marker-migration.contract.md` | C-505 | `test_marker_migration_equivalence.py::test_zero_divergence_on_current_tree` | T015 |
| `contracts/marker-migration.contract.md` | C-506 | batch evidence：`feature-ref.md` §6 与 `test-evidence/rollout-B0.md` 的替代记录 | T015 |
| `contracts/marker-migration.contract.md` | C-507 | `test_surface_interface_contract.py::test_no_second_attribute_or_file` | T015 |
| `contracts/marker-migration.contract.md` | C-508 | `test_surface_interface_check.py::test_client_missing_token_is_finding` | T015 |
| `contracts/rollout-zero-regression.contract.md` | C-601 | batch records `test-evidence/rollout-B0.md`…`rollout-B4.md` | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-602 | per-batch inventory captures | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-603 | change list + evidence block per batch | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-604 | `surface-interface-check.py --action check` zero findings + declaration guard green | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-605 | machine-contract diff artifact | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-606 | runner transcripts with test names in the batch evidence | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-607 | `sync-mirrors.py --check` and `regen-command-copies.py --check` before/after | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-608 | derived-count command lines in the evidence | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-609 | per-batch revert statement in each rollout record | T049 |
| `contracts/rollout-zero-regression.contract.md` | C-610 | constitution/instructions flow records; template and docs guards | T049 |

## Measured Premises (re-measured at generation time 2026-11-28, HEAD ff5b2cc2c)

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC / STR） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' .specify/specs/113-surface-interface-classification/requirements.md`；同法 `SC-`；`grep -cE '^\| \`STR-[0-9]+\`' …/requirements.md` | **18 / 6 / 4** |
| 契约条款数（逐文件） | `grep -hcE '^- \*\*C-[0-9]+' .specify/specs/113-surface-interface-classification/contracts/*.md` | human-facing-response **12** / machine-facing-contract **10** / marker-migration **8** / rollout-zero-regression **10** / surface-classification **12** / surface-interface-checker **10**；合计 **62**。**陷阱形**：`grep -c 'C-'` 会把正文引用一并算入（逐文件实测 24 / 20 / 16 / 20 / 26 / 20，合计 126）；计量单位是行首 `- **C-NNN**` 条款定义行 |
| 命令 / 技能表面数 | `ls templates/commands/*.md \| wc -l`；`find skills -name SKILL.md \| wc -l`；`ls skills/external/*/SKILL.md \| wc -l`；`ls skills/internal/*/SKILL.md \| wc -l` | **33** 命令 / **61** 技能 = **18** external + **43** internal；表面合计 **94** |
| 既有 `classification` 标记 | `grep -h '^classification:' skills/*/*/SKILL.md \| sort \| uniq -c`；`grep -l '^classification:' templates/commands/*.md \| wc -l` | **18 external + 43 internal**（技能侧恰一键、无缺失、无其他值）；命令模板 **0** 个标记 |
| 命令文档面 | `ls docs/reference/commands/*.md \| wc -l`；模板缺文档集合实测 | **31** 个文档；缺 `measure`、`status` 两份（预存在缺口，plan PA9 已披露，不由本特性修复） |
| §1.5 旧/新来源判据等价性 | `python3` 只读脚本：对 `skills/*/*/SKILL.md` 逐文件比较 old =（path_ext ∧ marker external）与 new =（path_ext） | `skills=61 divergences=0` · `old_third_party=18 new_third_party=18` @ 2026-11-28 |
| 冻结命令 / 技能集合 | `grep -n 'assert len(COMMAND_BASELINE)\|assert len(SKILL_BASELINE)' tests/contract/test_migration_distribution.py` | 第 159–160 行 `== 33` / `== 61`；本特性不新增命令或技能 |
| 流类别账本 | `python3 scripts/python/flow-class-check.py --action check --repo . --format text` | `94 unit(s) scanned, 0 finding(s)`；`ledger_rows=94 matched=94 inventory_units=94 gaps=0 parse_errors=0 floor=39`，rc 0 |
| 镜像 / 副本基线 | `python3 .specify/scripts/python/sync-mirrors.py --check`；`python3 scripts/python/regen-command-copies.py --check` | 镜像 rc **0**（`ok shared/ == .specify/shared/ (133 files, byte-identical)`）；副本 rc **0**（`OK: all per-tool command copies match the source templates.`） |
| 测试入口与解释器 | `bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q`；`SPECKIT_PYTHON=/usr/local/bin/python3 bash …`；`/usr/local/bin/python3 -m pytest --version` | 缺省阶梯 `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc **1**；pinned 解释器收集 `4 tests collected in 0.12s`；`pytest 8.4.2` → 见 § Environment Prerequisites |
| 宪法计数钉 | `grep -c '^- \*\*' .specify/constitution.md`（含治理行，非原则数）；`tests/contract/test_constitution_double_landing.py` 的 `TEMPLATE_COUNT/LIVE_COUNT/COMMAND_COUNT` 与 `tests/contract/test_fast_fail_discipline.py` 的 watchlist 条目数、原则枚举行字面量 | live 原则 **23**（I…XXIII）/ template **22** / MUST-include **15** / watchlist **10**；原则枚举行 **23 / 22**（同文件 `test_x15` 断言 watchlist 恰 10 项）。**陷阱形**：原则数按 `^### [IVXLC0-9]+\. ` 标题行计（正文 `^- **` 是 36 行的混合清单，不是原则数） |
| 门控扫描基线 | `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` | `blocking confirmation gates: 30`（destructive 22 / governance_kept 7 / reversible 1）；`violations ...: 0`，rc 0 |
| §1.5 标记肢的两个定义点 | `grep -n 'EXCEPTION_LIMBS\|_skill_declares_external' scripts/python/script_interface_cli.py scripts/python/script-interface-check.py` | 共享常量 `script_interface_cli.py:139` 定义四肢；`script-interface-check.py:97` 导入之并在 `:2446` **再次定义**同值四肢；`_skill_declares_external()` 在 `:2494`、复算在 `:2528`。plan 的 Source Code 清单只点名了 checker——**实测前提修正**：迁移必须同时改两个文件的两处常量 |
| humanize 路由与选项 | `grep -n 'Mode Routing' -A 20 skills/external/humanize-conclusion/references/run-mode.md`；`grep -n 'len(rows) == 4\|IP-05\|IP-07' tests/contract/test_humanize_command_surface.py` | 路由表 **4** 行（表 owner 被文件自述为 `data-model.md` § E2，C-311 将把域与顺序改归本文件）；选项集 **6** 个；`test_ip05_routing_table_order` 钉 `len(rows) == 4`；IP-07 钉 `用法行 / 支持的内容源 / 迁移提示整句 / --file / --inline` |
| 旧语义的外部指针 | `grep -n '技能分类标注' .specify/glossary.md`；`sed -n 1,20p .specify/anchoring/command-logic-as-classified-skills/anchor.md` | 词条第 146 行把「含义真源」指向 `.specify/anchoring/command-logic-as-classified-skills/anchor.md`（旧读法：标注 = 与 spec-kit 的依赖关系）；该锚点 frontmatter `binding.owner: human`。FR-002 单义化后此活指针必须改指新所有者页（T021），锚点本体按 dated record 由 `/speckit.anchor` 流程独有修订，本特性不手改 |
| 待建交付面缺席 | `ls shared/definitions/surface-interface-definitions.md scripts/python/surface-interface-check.py tests/unit/test_surface_interface_check.py tests/contract/test_surface_interface_contract.py tests/contract/test_surface_interface_declarations.py tests/contract/test_humanize_session_summary.py tests/contract/test_marker_migration_equivalence.py` | 全部 `No such file or directory`（本特性首建） |
| 既有标记断言面 | `grep -rn 'classification' tests/contract/test_humanize_command_surface.py docs/reference/commands/humanize.md \| head` | 4 个既有测试断言 frontmatter 标记存在（`test_humanize_command_surface.py:166` 等，research M-014）；`docs/reference/commands/humanize.md:105` 以散文复述 `classification external`——本特性改为面向投影行并保持断言面绿 |

## Feature Integration Review

- **Review performed at generation (2026-11-28)**: `.specify/features.md` 行 113 已为 `Planned`，其详情文件承载 plan 阶段 Latest Review；tasks 阶段不推进生命周期、不新增 Feature、不使任何既有 Feature 失效。`Total Features` 不变。
- **Glossary**: 「技能分类标注」词条已存在于 `.specify/glossary.md`（auto / confirmed），其「含义真源」指向旧的 framework-dependency 锚点；FR-002 单义化为「面向」后该活指针必须改指新所有者页（T021）。这是本次生成发现的**计划外前提**：requirements 与 plan 只点名了 `script-interface-check.py` 这一机器消费者，未点名术语表这一文档活指针；按 One Source Of Truth（每事实恰一所有者）与 FR-002 的单阅读修正，T021 就地改正并在此披露。旧锚点 `anchor.md` 的 Objective 是 dated record，其修订归 `/speckit.anchor` 流程，本特性不改写。
- **New terms**（Surface / Classification / Surface Inventory / Human-Facing Response Contract / Programmatic Contract / human_entry）由新所有者页的词汇章节拥有（T007），不另立第二份分类数据文件；不写入 `.specify/glossary.md` 之外的派生表。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立夹具树与证据落点，并冻结实现前的可执行读数。

- [X] T001 Create the per-feature fixture tree `tests/fixtures/surface-classification/` with the case directories `missing`, `duplicate`, `invalid`, `layer-conflict`, `command-entry`, `dangling`, `truncated`, `client-disagreement`, `control`, `humanize-populated`, `humanize-empty`, `internal-addressing` (each carrying a `.gitkeep`) and the runtime-evidence directory `.specify/specs/113-surface-interface-classification/notes/` (FR-004, FR-010).
- [X] T002 [P] [blockedBy: T001] Capture the pre-change side of every diff premise in `.specify/specs/113-surface-interface-classification/notes/pre-change-measurements.md`, with command, reading and ISO date per row: 33/18/43 surfaces, 18+43 markers + 0 command markers, 31 docs with `measure`/`status` missing, §1.5 equivalence (old 18 = new 18, 0 divergences), flow-class 94/0, mirror rc 0 (133 files) + copies rc 0, pins 33/61, constitution counts (23/22/15/10, gates 23/22), humanize 4-row routing + 6 options, the two `EXCEPTION_LIMBS` definitions (`script_interface_cli.py:139`, `script-interface-check.py:2446`), the glossary/anchor legacy meaning pointer, and the fresh runner/`SPECKIT_PYTHON` reading (environment verdicts stay in § Environment Prerequisites by pointer) (FR-012).
- [X] T003 [P] [blockedBy: T001] Create the red-first evidence skeleton `.specify/specs/113-surface-interface-classification/notes/red-first-evidence.md` with one slot per planned red-first test (checker unit legs, owner/pointer guards, declaration guards, humanize session legs, migration equivalence); each slot records command, real output and exit status; the failing-test baseline name list is captured by `/speckit.implement`'s `**Test runs**` owner and is referenced, never restated (FR-004, FR-010, FR-012).
- [X] T004 [P] [blockedBy: T001] Freeze the clause/FR coverage baseline with `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/113-surface-interface-classification --freeze > .specify/specs/113-surface-interface-classification/coverage-baseline.txt`; record the command and capture date in the file header; at implement pre-flight re-capture and classify any difference against this frozen reading, never fabricate an empty baseline (FR-012).

**Checkpoint**: fixture tree and evidence skeleton exist; every pre-change value is frozen before any edit.

---

## Phase 2: Foundational (Blocking Prerequisites — batch B0)

**Purpose**: 所有者页、标记迁移、检查器与生成器投影是全部用户故事的共同前置（C-601：B1…B4 不得在 B0 之前被判定）。

**CRITICAL**: 本阶段完成前，任何用户故事不得开始。

- [X] T005 [P] Author the red-first checker unit tests in `tests/unit/test_surface_interface_check.py` — `test_cli_surface_and_guard`, `test_check_enumerates_source_tree`, `test_missing_duplicate_invalid_named`, `test_command_entry_conflict`, `test_layer_conflict_no_silent_pick`, `test_mode_detection_and_truncation`, `test_dangling_marker`, `test_exit_codes_and_truncation`, `test_inventory_view_fields`, `test_lookup_returns_human_entry`, `test_read_only_and_help`, `test_client_mode_agreement`, `test_text_json_parity`, `test_client_missing_token_is_finding`, `test_finding_kinds_closed` — each failing on its own missing behaviour through subprocess invocation of the not-yet-existing engine (never an import/collection error); fixtures from T001 under `tests/fixtures/surface-classification/` (FR-003, FR-004, FR-018).
- [X] T006 [P] Author the red-first contract tests in `tests/contract/test_surface_interface_contract.py` — `test_vocabulary_closed_and_equivalence_once`, `test_marker_carrier_split`, `test_no_second_data_file`, `test_declared_not_inferred`, `test_axes_and_network_boundaries`, `test_marker_single_meaning`, `test_no_second_attribute_or_file`, `test_engine_literals_pinned`, `test_copy_projection_inherits`（以临时模板驱动 `generate_commands`：带 `classification` 的模板 → 副本 marker 行携带 token；无该键 → 无 token）, `test_skills_template_requires_classification`, `test_create_skills_skeleton_requires_classification` (FR-001, FR-002, FR-003, FR-014, FR-016, FR-017).
- [X] T007 [P] Author the single owner page `shared/definitions/surface-interface-definitions.md`: the principle statement; § Closed Vocabulary with the `external` = human-facing / `internal` = machine-facing equivalence declared exactly once; the classification criterion (declared, never inferred) and layer conventions; surface scope and the one-authoritative-tree/two-modes rule; the human response contract (three triggers, three response kinds, observable-fact grounding, empty honesty, anti-pattern ban, standard declaration + explicit overrides); the programmatic contract (invocation/inputs/outputs/failure, explicit `human_entry`, fail-closed addressing); rename/merge/dangling rules; boundaries against `flow_class`, probe `kind` and tool records (FR-001, FR-002, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-013, FR-016, FR-017, FR-018).
- [X] T008 [blockedBy: T005] Implement the read-only checker `scripts/python/surface-interface-check.py`: argparse surface `--action {check,inventory,lookup}` / `--repo` / `--format {text,json}` / `lookup --unit-id`, `-h`/`--help`/`--version` via the shared `script_interface_cli.guard_argv` before any action, undeclared options rejected non-zero; framework-source and client-install mode detection with `owner-unavailable` exit 2; enumeration of the authoritative tree; the closed finding set (`missing-classification`, `duplicate-classification`, `invalid-classification`, `layer-conflict`, `command-entry-conflict`, `dangling-classification`, `inventory-truncated`, `copy-disagreement`) with dangling scope excluding `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and ignored paths; exits 0/1/2; client-mode stem dedupe + agreement; text/JSON field parity; zero writes (FR-003, FR-004, FR-008, FR-011, FR-018).
- [X] T009 Edit `shared/definitions/script-interface-definitions.md`: §1.5's third-party test becomes the distribution-layer path alone (marker limb removed), the `## Declared Exceptions` recompute list drops the `classification: external` bullet leaving the three remaining conditions, and the owner charter gains the marker key/grammar item that now carries only facing while pointing at the new owner page for the values' meaning (FR-002).
- [X] T010 [blockedBy: T009] Migrate the old provenance consumer in two files: `scripts/python/script_interface_cli.py` `EXCEPTION_LIMBS` (line 139) drops `skill-declares-external`; `scripts/python/script-interface-check.py` removes `_skill_declares_external()` and its marker constants, drops the limb from its local `EXCEPTION_LIMBS` (line 2446) and from the `--emit-rule` body, keeps `path-exists` / `under-external-skill` / `four-columns-present`, and leaves every flag, exit code and payload key otherwise unchanged (FR-002, FR-012).
- [X] T011 [blockedBy: T009,T010] Update the pinned consumers and author the equivalence guard: `tests/contract/test_script_interface_contract.py` (the `skill-declares-external` failed-limb pin, the four-limb tuple pin and the §1.5 prose pins become three-limb / path-only) and new `tests/contract/test_marker_migration_equivalence.py::test_zero_divergence_on_current_tree` comparing old (path ∧ marker `external`) with new (path) over all 61 skills; placed after T009/T010 because it guards the migrated consumer (migration/regression exception) (FR-002, FR-012).
- [X] T012 [blockedBy: T007] Extend `generate_commands()` in `src/specify_cli/__init__.py` to read the template frontmatter `classification:` value and append a `classification=<value>` token to the AUTO-GENERATED marker line for every copy format (the token is omitted when the key is absent, so B0 stays copy-clean; `.qoder` keeps its two-key frontmatter and the other three formats stay frontmatter-less), and extend `tests/contract/test_qoder_command_frontmatter.py` with the token assertion derived from each template (vacuous until B1 adds the markers) (FR-003).
- [X] T013 [blockedBy: T007,T008,T009,T010,T012] Regenerate and verify the foundational mirror pairs: `python3 .specify/scripts/python/sync-mirrors.py --write` then `--check` with no NEW drift against `notes/pre-change-measurements.md`; `cmp` the owner page (`shared/definitions/surface-interface-definitions.md`), the edited definitions page (`shared/definitions/script-interface-definitions.md`) and the checker against their `.specify/` mirrors; both engine copies answer `--help` / `--version`. Covers Mirror Obligations rows: `shared/definitions/` → `.specify/shared/definitions/`; `scripts/python/` → `.specify/scripts/python/` (FR-003, FR-012).
- [X] T014 Run the foundational verification through the single entry (see § Environment Prerequisites) against `tests/unit/test_surface_interface_check.py` and against `tests/contract/test_surface_interface_contract.py`; record the red-first slots turning green and the fixture outputs in `notes/red-first-evidence.md` and `test-evidence/foundational-green.txt`; re-run `--action check` on the source tree and record the expected `missing-classification` set (the 33 command templates, pre-B1) as the B0 state. [green: contracts/surface-classification.contract.md#C-101] [green: contracts/surface-classification.contract.md#C-102] [green: contracts/surface-classification.contract.md#C-103] [green: contracts/surface-classification.contract.md#C-104] [green: contracts/surface-classification.contract.md#C-105] [green: contracts/surface-classification.contract.md#C-106] [green: contracts/surface-classification.contract.md#C-107] [green: contracts/surface-classification.contract.md#C-108] [green: contracts/surface-classification.contract.md#C-109] [green: contracts/surface-classification.contract.md#C-110] [green: contracts/surface-interface-checker.contract.md#C-201] [green: contracts/surface-interface-checker.contract.md#C-202] [green: contracts/surface-interface-checker.contract.md#C-203] [green: contracts/surface-interface-checker.contract.md#C-204] [green: contracts/surface-interface-checker.contract.md#C-205] [green: contracts/surface-interface-checker.contract.md#C-206] [green: contracts/surface-interface-checker.contract.md#C-207] [green: contracts/surface-interface-checker.contract.md#C-208] [green: contracts/surface-interface-checker.contract.md#C-209] [green: contracts/surface-interface-checker.contract.md#C-210] [blockedBy: T005,T006,T007,T008,T009,T010,T011,T012,T013]
- [X] T015 Run the marker-migration verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_script_interface_contract.py` and against `tests/contract/test_marker_migration_equivalence.py`; record the old-vs-new equivalence output (`skills=61 divergences=0`, old 18 = new 18), the three-limb `--emit-rule` payload and the substitution record pointer in `notes/red-first-evidence.md` and `test-evidence/rollout-B0.md`. [green: contracts/marker-migration.contract.md#C-501] [green: contracts/marker-migration.contract.md#C-502] [green: contracts/marker-migration.contract.md#C-503] [green: contracts/marker-migration.contract.md#C-504] [green: contracts/marker-migration.contract.md#C-505] [green: contracts/marker-migration.contract.md#C-506] [green: contracts/marker-migration.contract.md#C-507] [green: contracts/marker-migration.contract.md#C-508] [blockedBy: T009,T010,T011]
- [X] T016 [blockedBy: T014,T015] Write the B0 batch record `test-evidence/rollout-B0.md`: opening runtime inventory (94 surfaces; 61 classified + 33 expected missing), change list (owner page, both definition/checker edits, generator, equivalence guard), the marker-migration substitution record (old behaviour, new behaviour, tests updated, zero-regression measurement, and the downstream re-initialization path: client trees receive the new semantics only by re-initializing via `specify init`, and a tree without the token is a `missing-classification` finding until then — C-508), the machine-contract diff (only `exception_limbs` 4→3), tests run with names, mirror status, rollback statement (each B0 edit is a git revert) and the pointer to `notes/pre-change-measurements.md` (FR-011, FR-012).

**Checkpoint**: owner page + checker + migration + generator exist; B0 evidence written; mirrors clean; the source tree shows exactly the expected 33 command `missing-classification` findings.

---

## Phase 3: User Story 1 — 原则固化：唯一所有者 + 治理指针 + 模板强制 (Priority: P1) 🎯 MVP

**Goal**: 维护者读到一个所有者页承载完整原则，宪法与指令只放指针；新增命令或技能时模板要求作者声明分类，缺声明被检查器拦下。

**Independent Test**: 只读治理文档与模板即可验证——原则只有一个所有者、宪法/指令无复述；`templates/skills-template.md` 与 `create-skills` 骨架含必填 `classification`；对一份加进临时树的缺分类表面，检查器以具名 `missing-classification` 转红。

### Implementation for User Story 1

- [X] T017 [US1] Land the pointer principle through the constitution flow: add the pointer-shaped principle to `templates/constitution-template.md` (`### <numeral>. Surface Interface Classification`) and to `.specify/constitution.md` via the manage-constitution procedure, register the mandate entry in the `- **MUST include**` list of `skills/internal/manage-constitution/SKILL.md`, append the title to `DOUBLE_LANDING_WATCHLIST`, and re-measure + update the pinned counts in `tests/contract/test_constitution_double_landing.py` (`TEMPLATE_COUNT` 22, `LIVE_COUNT` 23, `COMMAND_COUNT` 15) and `tests/contract/test_fast_fail_discipline.py` (watchlist entry count 10, principle-enumeration literals 23/22) — set every literal to the value measured at edit time, never to `+1` by assumption; the Sync Impact Report and version bump follow the constitution's own governance (FR-001, FR-016).
- [X] T018 [US1] [blockedBy: T017] Land the ambient section through the instructions flow: add the summary-plus-pointer section `## Surface Interface Classification (表面接口分类)` to `templates/instructions-template.md` immediately after `## Script Interface Contract`, sync its mirror, and land `.specify/instructions.md` plus the compatibility symlinks through the manage-instructions flow (never by hand); verify the section appears exactly once, is pointer-shaped (owner page path only), and every pre-existing custom section is preserved (FR-001, FR-016).
- [X] T019 [P] [US1] Author the authoring schema: `templates/skills-template.md` gains the required frontmatter field `classification:` with the closed values and a one-line meaning pointer, and `skills/external/create-skills/SKILL.md` gains the same field in its skeleton plus a validation check that fails skill creation on a missing or invalid value (FR-014).
- [X] T020 [P] [US1] Add the governance pointer rows: one row in `shared/definitions/framework-map.md` for the owner page + checker, and a one-line classification pointer in `templates/skills.md` (mirrored to `.specify/skills.md` by the sync engine) (FR-001, FR-015).
- [X] T021 [US1] Update the legacy meaning pointer in `.specify/glossary.md`: run `python3 .specify/scripts/python/glossary-utils.py --action detect-conflict --canonical "技能分类标注 (Skill Classification)" --variants "internal 技能, external 技能, 内部技能, 外部技能"` first, then rewrite the entry's meaning source to `shared/definitions/surface-interface-definitions.md` (facing), record that the framework-dependency reading is retired per FR-002 and that the legacy anchor `anchor.md` is a dated record whose revision belongs to `/speckit.anchor` — the anchor file itself is not edited (FR-002).
- [X] T022 [US1] Run the US1 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_surface_interface_contract.py` (template guards), `tests/contract/test_constitution_double_landing.py` and `tests/contract/test_fast_fail_discipline.py`; run the checker against a temporary tree carrying one intentionally unclassified surface and record its named `missing-classification` red; record all outputs in `notes/red-first-evidence.md` and `test-evidence/us1-green.txt`, and regenerate/verify the US1 mirror pairs (`templates/` → `.specify/templates/`, `shared/` → `.specify/shared/`, `skills/external/create-skills` → `.specify/skills/create-skills`) with `sync-mirrors.py --write` then `--check` and `cmp`. Covers Mirror Obligations rows: templates trio + `skills.md`; `shared/definitions/framework-map.md`; `create-skills` (FR-001, FR-014, FR-015, FR-016) [blockedBy: T017,T018,T019,T020,T021].

**Checkpoint**: 原则在唯一所有者页；宪法/指令只有指针；模板与 create-skills 强制分类；缺分类表面被检查器点名。

---

## Phase 4: User Story 2 — 全量分类：每个命令与技能有且仅有一个分类 (Priority: P1)

**Goal**: 维护者运行一次检查即得到全部命令与技能的运行时清单及分类；未分类、重复或冲突的表面被逐条点名，缺口为零。

**Independent Test**: 在 B1 后运行 `surface-interface-check.py --action check`，清单覆盖 94 个表面（33 命令 + 18 external + 43 internal）且零 findings；对故意未分类的夹具表面，检查器以具名 `missing-classification` 失败。

### Implementation for User Story 2

- [X] T023 [US2] Capture the B1 opening inventory: `python3 scripts/python/surface-interface-check.py --action inventory --format json --repo . > .specify/specs/113-surface-interface-classification/test-evidence/rollout-B1-inventory.txt`; record the pre-change command-family state (33 commands, 0 classified) and the full 94-surface coverage block (FR-003, FR-011) [blockedBy: T016].
- [X] T024 [US2] Add `classification: external` to the frontmatter of all 33 `templates/commands/*.md`; one occurrence per file, no other frontmatter key or value changed; verify with `grep -c '^classification: external$' templates/commands/*.md` = 33 and a no-other-key diff (FR-002, FR-003, FR-017) [blockedBy: T023].
- [X] T025 [US2] Run `python3 scripts/python/surface-interface-check.py --action check --format text --repo .` and `--action inventory --format json --repo .`; expect exit 0, zero findings and coverage 94 = 33 commands + 18 external + 43 internal; record both outputs in `test-evidence/rollout-B1-classification.txt` (FR-003, FR-004, FR-011) [blockedBy: T024].
- [X] T026 [US2] Run the US2 verification through the single entry (see § Environment Prerequisites) against `tests/unit/test_surface_interface_check.py` and against `tests/contract/test_surface_interface_contract.py`; record the coverage reading and the fixture red samples in `notes/red-first-evidence.md` (FR-003, FR-004, FR-011) [blockedBy: T025].

**Checkpoint**: 33 个命令获得分类；94 个表面零缺口；冲突与重复在夹具上被逐条点名。

---

## Phase 5: User Story 3 — 人读面无参可用：默认给出人类有意义的回应 (Priority: P1)

**Goal**: 人类无参或给出无法理解的自然语言时，external 表面回以摘要、现状或一个具体澄清问题，而不是 usage/flag 矩阵；humanize 无参即汇总当前会话并以五节报告呈现。

**Independent Test**: humanize 无参在夹具会话上产出五节与事实锚点；空会话明说无可汇总内容；无人值守不阻塞；51 个 external 表面都声明三触发行为且无裸 usage 默认。

### Tests for User Story 3 (MANDATORY)

- [X] T027 [P] [US3] Author the red-first declaration tests in `tests/contract/test_surface_interface_declarations.py` — `test_all_external_surfaces_cover_triggers`, `test_response_kind_closed`, `test_no_bare_usage_default`, `test_default_value_without_flags`, `test_default_response_block_present`, `test_standard_pointer_and_override`, `test_rules_explicit_and_reproducible` (FR-005, FR-007, FR-009) [blockedBy: T016].
- [X] T028 [P] [US3] Author the red-first humanize tests in `tests/contract/test_humanize_session_summary.py` — `test_five_sections_from_session`, `test_fact_anchors_traceable`, `test_empty_session_no_fabrication`, `test_unattended_does_not_block`, `test_zero_dispatch_zero_write` — over the fixtures `tests/fixtures/surface-classification/humanize-populated/` and `humanize-empty/` (FR-006, FR-010, FR-013) [blockedBy: T016].

### Implementation for User Story 3

- [X] T029 [P] [US3] Append a `## Default Response` block to all 33 `templates/commands/*.md` with the three non-empty field lines `no_args`, `unclear_input`, `unattended` (each an explicit rule for that surface; a standard pointer from the owner page plus that surface's specifics), and no bare usage/flag matrix as the default (FR-005, FR-007, FR-009) [blockedBy: T024].
- [X] T030 [P] [US3] Append a `## Default Response` block to all 18 `skills/external/*/SKILL.md` except `humanize-conclusion` (its block lands with T031), with the same three field lines written per surface (FR-005, FR-007, FR-009) [blockedBy: T016].
- [X] T031 [US3] Implement the humanize `session-summary` branch: in `skills/external/humanize-conclusion/references/run-mode.md` add the `options_present` parse input, the fifth top-down Mode Routing row (no content + no instruction + no options → `session-summary`), admit `session-summary` into the `mode` domain and declare the field domain + ordered table owned by this file (the dated `data-model.md` of 080 stays unedited); add the `## Default Response` block with the session-summary default to `skills/external/humanize-conclusion/SKILL.md`; update the owner-pointer sentence in `references/report-shape.md` to the new owner page; the branch dispatches no executor, acquires no slot and writes nothing (FR-005, FR-010) [blockedBy: T016].
- [X] T032 [US3] Update `tests/contract/test_humanize_command_surface.py`: IP-05 becomes the five-row closed table (keyed on `options_present`, order fixed) and IP-07's no-input anchors stay byte-identical; the options-only `no-input` refusal remains; placed after T031 because it guards the routing change (migration/regression exception) (FR-010, FR-012) [blockedBy: T031].
- [X] T033 [US3] Run the US3 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_surface_interface_declarations.py`, against `tests/contract/test_humanize_session_summary.py` and against `tests/contract/test_humanize_command_surface.py`; record the declaration-guard output over 51 external surfaces, the populated/empty/unattended fixture outputs, the zero-dispatch/zero-write snapshot and the preserved IP-07 anchors in `notes/red-first-evidence.md` and `test-evidence/us3-green.txt`; regenerate/verify the US3 mirror pairs (`skills/external/*` → `.specify/skills/*`, humanize references included) with `sync-mirrors.py --write` then `--check` and `cmp`. [green: contracts/human-facing-response.contract.md#C-301] [green: contracts/human-facing-response.contract.md#C-302] [green: contracts/human-facing-response.contract.md#C-303] [green: contracts/human-facing-response.contract.md#C-304] [green: contracts/human-facing-response.contract.md#C-305] [green: contracts/human-facing-response.contract.md#C-306] [green: contracts/human-facing-response.contract.md#C-307] [green: contracts/human-facing-response.contract.md#C-308] [green: contracts/human-facing-response.contract.md#C-309] [green: contracts/human-facing-response.contract.md#C-310] [green: contracts/human-facing-response.contract.md#C-311] [green: contracts/human-facing-response.contract.md#C-312] [blockedBy: T027,T028,T029,T030,T031,T032,T025].

**Checkpoint**: 51 个 external 表面声明三触发；humanize 无参五节、空会话诚实、无人值守不阻塞；IP-05 五行与 IP-07 同时成立。

---

## Phase 6: User Story 4 — 机读面契约化：程序入口明确、不冒充人读面 (Priority: P2)

**Goal**: 每个 internal 表面声明程序化契约（调用形式、输入、输出、失败语义）与显式 `human_entry`；人类从聊天入口误触时 fail-closed 指路，不执行半程动作。

**Independent Test**: 读取 internal 表面对照契约文档字段；对 `internal-addressing` 夹具以 `human-chat` 通道寻址，断言点名人读入口、零派发、零写入、零占位；以 `programmatic` 通道调用 `run-skills` 仍返回既有结果。

### Tests for User Story 4 (MANDATORY)

- [X] T034 [P] [US4] Author the red-first internal-contract and fail-closed tests: append `test_internal_contract_blocks_present`, `test_contract_fields_or_standard_pointer`, `test_human_entry_resolves_or_none` to `tests/contract/test_surface_interface_declarations.py`, and `test_internal_not_human_registered`, `test_fail_closed_no_half_actions`, `test_skills_run_intent_guard` to `tests/contract/test_surface_interface_contract.py`; the fixture `tests/fixtures/surface-classification/internal-addressing/` declares the `human-chat` vs `programmatic` channels (FR-008) [blockedBy: T016].

### Implementation for User Story 4

- [X] T035 [US4] Append a `## Programmatic Contract` block to all 43 `skills/internal/*/SKILL.md` with `invocation`, `inputs` (pointer to the skill's `## Input Contract` allowed), `outputs`, `failure` and an explicit `human_entry`; derive each named value by grepping the delegating `templates/commands/*.md` for the skill's path, and use the literal `none` with honest wording when no command delegates it (FR-008, FR-018) [blockedBy: T016].
- [X] T036 [US4] Add the machine-only carrier declaration to `skills/internal/run-skills/SKILL.md` (additive wording; its resolution order, trust boundary and programmatic contract unchanged) (FR-008) [blockedBy: T016].
- [X] T037 [US4] Implement the fail-closed run-intent guard in `templates/commands/skills.md`: declare the run-intent channel `human-chat` explicitly, consult `surface-interface-check.py --action lookup` before routing, make the decision total over the lookup domain (found-external routes; found-internal fails closed naming its `human_entry` or stating `none`; not-found / unclassified / error stops with a named reason), and perform no dispatch, no write and no slot acquisition on the fail-closed path (FR-008) [blockedBy: T035].
- [X] T038 [US4] Run the US4 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_surface_interface_declarations.py` and against `tests/contract/test_surface_interface_contract.py`; record the 43-block presence check, the resolvable-`human_entry` report, the fail-closed fixture transcript (named entry, zero actions) and the programmatic-channel result in `notes/red-first-evidence.md` and `test-evidence/us4-green.txt`; regenerate/verify the US4 mirror pairs (`skills/internal/*` → `.specify/skills/internal/*`) with `sync-mirrors.py --write` then `--check` and `cmp`. [green: contracts/machine-facing-contract.contract.md#C-401] [green: contracts/machine-facing-contract.contract.md#C-402] [green: contracts/machine-facing-contract.contract.md#C-403] [green: contracts/machine-facing-contract.contract.md#C-404] [green: contracts/machine-facing-contract.contract.md#C-405] [green: contracts/machine-facing-contract.contract.md#C-406] [green: contracts/machine-facing-contract.contract.md#C-407] [blockedBy: T034,T035,T036,T037].

**Checkpoint**: 43 个 internal 表面声明契约与 `human_entry`；误触 fail-closed 指路且零半程动作；programmatic 调用语义不变。

---

## Phase 7: User Story 5 — 分批改造与零回归 (Priority: P2)

**Goal**: 每个表面族批次都有运行时盘点、改动清单与零回归证据；全部完成后无未分类表面、人读面无 usage 默认、文档呈现一致、替代全部登记。

**Independent Test**: 逐批运行契约测试与分类检查；对照改前基线，退出码、flag 集合与 schema 的差异为零（除两条已记录替代）；完成后检查器零 findings 且文档漂移守卫绿。

### Implementation for User Story 5

- [X] T039 [US5] Author the docs guards `test_docs_projection_drift` and `test_internal_docs_presentation` in `tests/contract/test_surface_interface_declarations.py` (red first): `test_docs_projection_drift` enumerates the command stems from `templates/commands/*.md`, subtracts the disclosed missing docs (`measure`, `status`, PA9), and asserts each present `docs/reference/commands/<stem>.md` carries the owner page's one-line presentation whose value equals the source template's marker (no hard-coded doc count); `test_internal_docs_presentation` asserts documentation presenting an internal surface (`docs/reference/skills/specification.md`, updated by T042) states the machine-facing nature and the human-entry rule and does not teach a usage block as the human entry experience (C-409) (FR-015) [blockedBy: T016].
- [X] T040 [US5] Add the facing presentation line to the 30 command reference docs under `docs/reference/commands/` (all existing docs except `humanize.md`, owned by T041), using the owner page's declared line form and projecting the source marker (FR-015) [blockedBy: T039].
- [X] T041 [US5] Add the facing presentation line and the session-summary default wording to `docs/reference/commands/humanize.md`, replacing the prose `classification external` restatement with the projection line (FR-015) [blockedBy: T039].
- [X] T042 [US5] Author `docs/concepts/surface-interface.md` as a pointer page (owner page path, the two faces in one paragraph, no second definition) and update the classification mention in `docs/reference/skills/specification.md` to point at the owner page and state the machine-facing nature + human entry rule for internal skills (FR-015) [blockedBy: T039].
- [X] T043 [US5] Regenerate the four per-tool copy trees with `python3 scripts/python/regen-command-copies.py`, verify `--check` exits 0 and every copy's AUTO-GENERATED marker line carries the `classification=external` token while each tool's frontmatter format is unchanged (`.qoder` two-key, the other three none); record the copy diff (marker line + appended blocks only) (FR-003, FR-012) [blockedBy: T024,T029].
- [X] T044 [US5] Capture the machine-contract diff into `test-evidence/machine-contract-diff.txt`: compare each template's `argument-hint`/frontmatter key set, the `script-interface-check.py --emit-rule` payload, the humanize option set and the preserved IP-07/IP-08/IP-09 anchors against `notes/pre-change-measurements.md`; the expected delta is exactly the feature's declared additive delivery (all 33 command templates' frontmatter key sets gain exactly one `classification` key) plus the two recorded substitutions (`exception_limbs` 4→3; humanize empty-call behaviour per FR-010) — any other difference stops the feature (FR-012) [blockedBy: T040,T041,T042,T043].
- [X] T045 [US5] Write the per-batch evidence records `test-evidence/rollout-B1.md`…`test-evidence/rollout-B4.md`: each opens with the family-restricted runtime inventory (B4 records the template/docs file list because it carries no surfaces), lists every changed file, names the tests run and their results, states mirror/copy no-NEW-drift against the batch-start baseline, records substitutions, and carries its own revert statement; reference `test-evidence/rollout-B0.md` for the foundation row (FR-011, FR-012) [blockedBy: T033,T038,T043,T044].
- [X] T046 [US5] Run the completion criterion and record `test-evidence/rollout-final.txt`: `surface-interface-check.py --action check` exits 0 with zero findings and coverage 94; the declaration guard is green (51 external response blocks, 43 internal contract blocks with resolvable `human_entry`); the docs drift guard is green; the substitution record is complete (FR-011) [blockedBy: T045].
- [X] T047 [US5] Execute every scenario in `.specify/specs/113-surface-interface-classification/quickstart.md` exactly as written (S-1…S-8; the four executed inspections re-run, the four disclaimed scenarios now run against the landed artifacts) and record command, output, exit status and teardown per scenario in `notes/quickstart-run.md` (FR-004, FR-010, FR-012) [blockedBy: T046].
- [X] T048 [US5] Run the targeted regression set through the single entry (see § Environment Prerequisites): `tests/unit/test_surface_interface_check.py`, `tests/contract/test_surface_interface_contract.py`, `tests/contract/test_surface_interface_declarations.py`, `tests/contract/test_humanize_session_summary.py`, `tests/contract/test_marker_migration_equivalence.py`, `tests/contract/test_humanize_command_surface.py`, `tests/contract/test_script_interface_contract.py`, `tests/contract/test_qoder_command_frontmatter.py`, `tests/contract/test_migration_distribution.py`, `tests/contract/test_constitution_double_landing.py`, `tests/contract/test_fast_fail_discipline.py`, `tests/contract/test_flow_class_ledger.py`; record the failing-name set and its name-level comparison against the implement baseline (owner: `/speckit.implement` `**Test runs**`) in `test-evidence/regression.txt` (FR-012) [blockedBy: T046].
- [X] T049 [US5] Claim the completion clauses and assemble `test-evidence/verification-input.md`: re-run the boundary audit (`test_axes_and_network_boundaries`, no new command/skill — 33/61 unchanged, flow-class 94/0, zero network/new store), record SC-001…SC-006 status/command/evidence pointers (SC-002 and SC-003 on the `final` path carry `pass` plus `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`), and state `deferred_tasks=` (empty or per-row reasons); `verification.md` is derived spec-side and MUST NOT be written here. [green: contracts/surface-classification.contract.md#C-111] [green: contracts/surface-classification.contract.md#C-112] [green: contracts/machine-facing-contract.contract.md#C-408] [green: contracts/machine-facing-contract.contract.md#C-409] [green: contracts/machine-facing-contract.contract.md#C-410] [green: contracts/rollout-zero-regression.contract.md#C-601] [green: contracts/rollout-zero-regression.contract.md#C-602] [green: contracts/rollout-zero-regression.contract.md#C-603] [green: contracts/rollout-zero-regression.contract.md#C-604] [green: contracts/rollout-zero-regression.contract.md#C-605] [green: contracts/rollout-zero-regression.contract.md#C-606] [green: contracts/rollout-zero-regression.contract.md#C-607] [green: contracts/rollout-zero-regression.contract.md#C-608] [green: contracts/rollout-zero-regression.contract.md#C-609] [green: contracts/rollout-zero-regression.contract.md#C-610] [blockedBy: T046,T047,T048].

**Checkpoint**: 四个批次各有盘点/改动清单/零回归证据；完成判据绿；quickstart 有实录；回归失败名集与基线一致；验收输入可直接派生 `verification.md`。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始。
- **Foundational (Phase 2, B0)**: 依赖 Setup — 阻塞全部用户故事（C-601）。
- **User Stories (Phase 3–7)**: 依赖 Foundational；五个故事共享同一所有者页、检查器与声明面，故按顺序推进（US1 → US2 → US3 → US4 → US5），各故事检查点独立可测。
- **Polish 无独立阶段**: 完成判据、quickstart 与验收输入在 US5 内收口（本文件不设空 Polish 阶段）。

### User Story Dependencies

- **US1（P1）**: B0 之后即可开始；产出治理指针、模板强制与术语表修正。
- **US2（P1）**: 依赖 B0 的检查器与所有者页；产出 33 个命令标记与 94 表面覆盖读数。
- **US3（P1）**: 依赖 US2 的命令标记（声明守卫按检查器清单枚举外部表面）与 B0 的所有者页；产出 51 个默认回应声明与 humanize 实例。
- **US4（P2）**: 依赖 B0 的 `lookup`；产出 43 个 internal 契约块、`run-skills` 声明与 `/speckit.skills` 守卫。
- **US5（P2）**: 依赖 US2/US3/US4 的批次改动与 B0 的证据基线；产出文档投影、副本再生成、机器契约差异、批次证据与完成判据。

### Within Each User Story

- 测试先写并转红；实现随后使其转绿；验证行记录红先证据与绿点。
- 同一所有者页、检查器与共享测试文件按行序追加，不并行写同一文件。
- 每个故事末尾的验证行是 `[green:]` 认领点；测试编写行不认领。
- 迁移/回归例外：T011、T015、T032 显式排在实现之后。

### Parallel Opportunities

- Setup 的 T002/T003/T004 写目标不同，可并行（共享 T001）。
- Foundational 的 T005/T006/T007 写目标不同，可并行。
- US1 的 T019 与 T020 写目标不同，可并行。
- US3 的 T027/T028 可并行（声明测试 vs humanize 测试）；T029/T030 可并行（命令族 vs external 技能族）。
- US4 的 T034/T035 可并行（测试文件 vs 技能族）。
- 其余行共享所有者页、检查器、声明测试文件或证据 sink，按行序串行。

---

## Parallel Example: User Story 3

```bash
# Launch the two US3 test-authoring rows together (distinct write targets):
Task: "Author declaration tests in tests/contract/test_surface_interface_declarations.py"
Task: "Author humanize session-summary tests in tests/contract/test_humanize_session_summary.py"

# Launch the two US3 declaration-block families together:
Task: "Append ## Default Response to the 33 command templates"
Task: "Append ## Default Response to the 17 external skills (excluding humanize-conclusion)"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: 三个 P1 故事（US1 + US2 + US3）。原则只有固化后改造才有口径（US1），分类清单不完备后续批次不可信（US2），而用户直接可感的缺陷是 humanize 无参给 usage（US3）；只做 US1+US2 时特性不可被日常使用感知，只做 US3 则没有分类与守卫支撑——三者共同构成一次可用增量。US4/US5 是机读契约与分批零回归收口。

1. 完成 Phase 1 + Phase 2（B0 地基）。
2. 完成 US1 + US2 + US3 并各自通过检查点。
3. **STOP and VALIDATE**: 用三个故事的独立测试标准分别验证。
4. 依次交付 US4 → US5。

### Incremental Delivery

1. Setup + Foundational → 所有者页、检查器、迁移与生成器就绪；B0 证据落盘。
2. US1 → 治理指针、模板强制、术语表修正。
3. US2 → 全量分类与 94 表面覆盖。
4. US3 → 人读默认回应与 humanize 实例。
5. US4 → internal 契约与 fail-closed。
6. US5 → 文档、副本、批次证据与完成判据。

### Parallel Team Strategy

单执行体（本线 `single-unit`）。若后续拆并行：试写行可按上表 `[P]` 分组；所有者页、检查器、声明测试文件与证据 sink 永不由两个执行体同时写。

---

## Notes

- **`[green:]` 分区**：62 条全部由四个验证行认领（T014 20 条、T015 8 条、T033 12 条、T038 7 条、T049 15 条），测试编写行不带 `[green:]`；`validate-tasks.py` 的四项 green 检查应零 ERROR，出现的 WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`。
- **测量陷阱**：条款计数单位是行首 `- **C-NNN**` 定义行（`grep -c 'C-'` 会误计正文引用，实测 126）；宪法原则数按 `^### [IVXLC0-9]+\. ` 标题行计（`grep -c '^- \*\*'` 得 36 是混合清单）。
- **计划外前提（已披露）**：`.specify/glossary.md` 的「技能分类标注」词条把含义真源指向旧锚点；FR-002 单义化后由 T021 修正该活指针，锚点本体作为 dated record 不动（修订归 `/speckit.anchor`）。plan 的 Source Code 清单只点名 `script-interface-check.py`，而 `EXCEPTION_LIMBS` 另有共享定义点 `scripts/python/script_interface_cli.py:139`——T010 必须同时改两处，T011 的钉同步更新。
- **门控中性**：新所有者页、命令模板与技能正文都在 `scan-confirmation-gates.py` 的扫描面；措辞 MUST 避开 `BLOCKING_PATTERNS` 的既有字面量；判定是「相对基线零新增命中」，不是绝对计数。
- **零改写读数**：`feature-ref.md` 已记录两条替代（marker 迁移、humanize 空参）；本特性只在 T015/T016 引用并补测，不改其内容；080 的 `data-model.md` 保持 dated record 不动。
- **`[P]` 与写目标**：`[P]` 只用于写目标逐行不同的测试编写行与文件族行；所有者页、检查器、声明测试文件、镜像 fan-out 与共享证据 sink 一律按行序串行。
- **修复轮回写（analyze 2026-11-28）**：详见文末 § 修复记录 (Repair Record)；报告 `test-evidence/analyze-report-20261128.md`，逐条处置 `test-evidence/repair-1-20261128.md`。
- **PLAN-EDIT**: 无。本文件未改动任何 plan-owned 路径。

### 修复记录 (Repair Record) — analyze repair-1, 2026-11-28

- 报告：`test-evidence/analyze-report-20261128.md`；逐条处置与验证输出见 `test-evidence/repair-1-20261128.md` 及同前缀证据文件。
- C-01 → T005 增 `test_finding_kinds_closed`（C-203 的唯一编写归属；T014 只读运行无法创建测试）。
- C-02 → T039 增 `test_internal_docs_presentation`（C-409；与 C-111 同文件、同绿点 T049；落在 T038 之后、文档改动 T040–T042 之前，避免 T033/T038 验证券出现尚不该转绿的测试）。
- C-03 → 按 requirements A-09 将 SC-002 改为纯机器可判（声明守卫 + humanize 夹具断言）；feature-ref §5 同步。
- C-04 → T016 增下游再初始化路径（`specify init`）记录义务，补 C-508 的文档半条。
- U-01 → FR-008 增补 `none` 分支；U-02 → FR-012 定义批准载体并回写 feature-ref §6；I-01 → data-model E-5 删去副本半句；I-02 → requirements Key Entities 回写（来源由 layer/path 承载）。
- LOW（I-03…I-08、A-01、F-01）按 analyze 建议留待 implement 阶段处置，本轮不扩面。