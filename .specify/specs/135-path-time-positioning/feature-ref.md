# Feature Reference: 135-path-time-positioning（Path-Time Positioning / 文件路径的时空定位）

**Feature ID**: 135
**Feature Name**: Path-Time Positioning（文件路径的时空定位）
**Spec**: `.specify/specs/135-path-time-positioning/requirements.md`（23 FR / 10 SC / 6 shared strings / 17 Assumptions；Clarifications Session 2026-12-22 9 条）
**Bundle**: `.specify/specs/135-path-time-positioning/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（4 文件 62 条款 C-01…C-62）+ `quickstart.md` + `feature-ref.md`
**Date**: 2026-12-22

## 1. 绑定关系（clarify 2026-12-22 已裁定；本阶段沿用）

- 独立 Feature 135（`Path-Time Positioning（文件路径的时空定位）`），不改绑既有 Feature（Q-03 resolved；候选 120/132/083/038/096/099/058/124/105/123/129 均不拥有本范围）。plan 阶段两载体同趟 `Draft → Planned`（`.specify/features.md` 135 行与 `.specify/features/135-path-time-positioning.md`）；`/speckit.plan` MUST NOT 落 `Implemented`（归 `/speckit.implement`）。
- 语义关系：为既有相邻机制提供统一时空定位语义与只读校验工具；pinning/pin-audit、evidence、journal、seal、skill-reference、docs `Source:`、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer 语义与格式全部保持不变，仅对 16 个既有面增补最小指针句。

## 2. 共享交付根（declared delivery roots；overlap-check 输入集）

本特性在共享根（`shared/`、`scripts/`、`templates/`、`skills/`）上的交付文件（repo-relative；镜像/副本列于 § 3，不重复计入声明根）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `shared/definitions/path-time-positioning-definitions.md` | create | 概念唯一 owner 页（[[STR-001]]）：定义/组成、活冻结判据、规范形态与转义、锚点/内容标识、时间/对象/仓库语义、解析校验语义、13 行相邻边界表、14 行采用分类表、兼容/非目标、声明与引擎指针 |
| `shared/declarations/facts/path-time-positioning.yaml` | create | 唯一最小声明事实（[[STR-002]]，`kind: mapping`；actions / anchor_kinds / time_input_categories / result_categories / workspace_observations / canonical_form_tokens / exit_codes） |
| `shared/declarations/contract.yaml` | modify | 末尾 append-only 追加 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`（121→122 行） |
| `scripts/python/path-time-positioning.py` | create | 只读确定性引擎（[[STR-003]]）：`--action {parse,format,resolve,check}`，封闭 CLI/输出/错误模板/退出码 0/1/2；零写盘/零网络/不 fetch/不改 Git 状态 |
| `shared/definitions/framework-map.md` | modify | +3 标准三列客户端中性登记行（owner 文档 / 事实 / 引擎） |
| `shared/workflow/evidence-step.md` | modify | `## Notes for embedders` 末增补 1 条指针句（证据 dated 内容主张接线） |
| `shared/workflow/feature-integration.md` | modify | `## Feature Continuous Evolution` 末增补 1 条指针句（feature 注册 dated 内容主张接线） |
| `shared/workflow/acceptance-hardening.md` | modify | `## Review Composition` 末增补 1 条指针句（review/verification 记录时间上下文接线） |
| `templates/commands/implement.md` | modify | `## Skill Delegation` 内 Pinning bullet 之后增补 `- **Path-Time Positioning (consumer side)**:` 指针 bullet |
| `templates/commands/review.md` | modify | `## Delegation` 内四段五字段说明句之后、`### Segment 1` 之前增补 1 条指针句 |
| `templates/commands/seal.md` | modify | `## Delegation` 末增补 1 条指针句 |
| `skills/internal/review-feature-quality/SKILL.md` | modify | `## Boundaries` 末增补 1 条指针句 |
| `skills/internal/review-sdd-process/SKILL.md` | modify | `## Boundaries` 末增补 1 条指针句 |
| `skills/internal/code-review/SKILL.md` | modify | `## Strict Requirements` 末增补 1 条指针句 |
| `skills/internal/implement-feature/SKILL.md` | modify | `## Boundaries` 末增补 1 条指针句 |
| `skills/internal/seal-artifact/SKILL.md` | modify | `## Behavior Rules` 末增补 1 条指针句 |
| `skills/internal/collect-evidence/SKILL.md` | modify | `### 4. 边界申明` 末增补 1 条指针句 |
| `skills/internal/manage-features/SKILL.md` | modify | `## Boundaries` 末增补 1 条指针句 |
| `skills/internal/manage-history/SKILL.md` | modify | `## Boundaries` 末增补 1 条指针句 |
| `skills/internal/memory-record/SKILL.md` | modify | `## Path Conventions` 末增补 1 条指针句 |
| `skills/external/sdd-loop-driver/SKILL.md` | modify | `## Boundary` 末增补 1 条指针句（不改 `## Delegation Declaration` 与 H2 集合） |

非共享根（不参与 overlap 比较）：各 `.specify/` 镜像（§ 3）、`.specify/specs/135-path-time-positioning/` 规格子树（含 `test-evidence/`）、`.specify/features/135-path-time-positioning.md`、`.specify/features.md`、`tests/` 下 6 个新守卫模块与 4 个重钉既有测试文件（§ 6）。

## 3. 镜像映射（two hats）

**Baseline（编辑前，2026-12-22 实测，research M-02/M-03）**：`python3 scripts/python/sync-mirrors.py --check` rc 0；templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 files byte-identical，6 条 projection ok；`python3 scripts/python/regen-command-copies.py --check` rc 0。判据为**本 spec 触及的镜像 / 副本对无 NEW drift**；不写预写的绝对通过断言。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `shared/definitions/path-time-positioning-definitions.md` | `.specify/shared/definitions/path-time-positioning-definitions.md`（pair `shared → .specify/shared`） | `sync-mirrors.py --write` | 与编辑前基线比较无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/path-time-positioning.yaml` | `.specify/shared/declarations/facts/path-time-positioning.yaml`（同上） | 同上 | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml`（同上） | 同上 | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（同上） | 同上 | 同上 |
| `shared/workflow/evidence-step.md`、`shared/workflow/feature-integration.md`、`shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/{evidence-step,feature-integration,acceptance-hardening}.md`（同上） | 同上 | 同上 |
| `scripts/python/path-time-positioning.py` | `.specify/scripts/python/path-time-positioning.py`（pair `scripts → .specify/scripts`，strict） | 同上 | 同上 |
| `templates/commands/{implement,review,seal}.md` | `.claude/commands/speckit.{implement,review,seal}.md`；`.github/prompts/speckit.{implement,review,seal}.prompt.md`；`.qoder/commands/speckit.{implement,review,seal}.md`；`.opencode/command/speckit.{implement,review,seal}.md`（12 文件；per-tool copies via `regen-command-copies.py`；NO `.specify/templates/commands/` mirror — retired） | `regen-command-copies.py` | `--check` 零漂移；副本含新增指针行 |
| `skills/internal/{review-feature-quality,review-sdd-process,code-review,implement-feature,seal-artifact,collect-evidence,manage-features,manage-history,memory-record}/SKILL.md` | `.specify/skills/internal/<name>/SKILL.md`（pair `skills/internal → .specify/skills/internal`） | `sync-mirrors.py --write` | `--check` 无新增漂移；逐字节一致 |
| `skills/external/sdd-loop-driver/SKILL.md` | `.specify/skills/sdd-loop-driver/SKILL.md`（pair `skills/external → .specify/skills` 扁平） | 同上 | 同上 |
| `tests/`、规格子树、`.specify/features/135-path-time-positioning.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## 4. FR → 条款映射（23 行；从条款尾标机器抽取）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-01 | `contracts/positioning-semantics.contract.md` |
| FR-002 | C-02, C-04, C-10, C-13 | `contracts/positioning-semantics.contract.md` |
| FR-003 | C-03, C-10, C-15 | `contracts/positioning-semantics.contract.md`、`contracts/grammar-and-anchors.contract.md` |
| FR-004 | C-06, C-10 | `contracts/positioning-semantics.contract.md` |
| FR-005 | C-22, C-23, C-24, C-25, C-45 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-006 | C-15, C-16, C-17, C-19, C-23, C-24, C-27 | `contracts/grammar-and-anchors.contract.md` |
| FR-007 | C-26, C-27, C-28, C-29, C-33, C-34, C-35, C-36, C-41, C-42, C-43, C-44, C-45, C-48 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-008 | C-26, C-27, C-28, C-30, C-36, C-37, C-38, C-45, C-47 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-009 | C-29, C-31, C-37, C-39, C-40, C-43, C-47 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-010 | C-19, C-20, C-21, C-33 | `contracts/grammar-and-anchors.contract.md` |
| FR-011 | C-21, C-28, C-32, C-33, C-46 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-012 | C-18, C-33, C-46 | `contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md` |
| FR-013 | C-05, C-55 | `contracts/positioning-semantics.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-014 | C-07, C-13 | `contracts/positioning-semantics.contract.md` |
| FR-015 | C-08, C-57 | `contracts/positioning-semantics.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-016 | C-51, C-52, C-53, C-54, C-55 | `contracts/declaration-and-wiring.contract.md` |
| FR-017 | C-08, C-57 | `contracts/positioning-semantics.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-018 | C-09, C-34, C-48, C-56, C-60 | `contracts/positioning-semantics.contract.md`、`contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-019 | C-41, C-49 | `contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-020 | C-11, C-13, C-57 | `contracts/positioning-semantics.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-021 | C-58, C-59 | `contracts/declaration-and-wiring.contract.md` |
| FR-022 | C-04, C-12, C-14, C-50, C-56, C-61 | `contracts/positioning-semantics.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-023 | C-62 | `contracts/declaration-and-wiring.contract.md` |

## 5. SC → 证据映射（10 行；条款从条款尾标机器抽取）

| SC | 条款 | 证据形式（implement 后落 `test-evidence/` 与守卫输出） |
|----|------|--------------------------------------------------------|
| SC-001 | C-02, C-03, C-06, C-10, C-13 | `tests/contract/test_path_time_positioning_owner.py`（章节/定义/13 行边界表/单一定义点/变异演练）；既有 owner 未改 diff 与第二定义点检索 |
| SC-002 | C-15, C-16, C-17, C-18, C-19, C-22, C-23, C-24, C-25, C-26, C-27 | `tests/contract/test_path_time_positioning_grammar.py`（文法/转义/锚点/往返/format 拒绝/内容标识夹具矩阵 + pin-audit 夹具） |
| SC-003 | C-26, C-27, C-28, C-29, C-30, C-31, C-33, C-34, C-35, C-36, C-37, C-38, C-39, C-40, C-41, C-42, C-43, C-44, C-45, C-46, C-47, C-48 | `tests/contract/test_path_time_positioning_engine.py`（四动作 CLI/输出/11 类别/退出码/批量/只读/确定性/事实/`-h`/`--version`/未声明选项） |
| SC-004 | C-03, C-18, C-19, C-20, C-21, C-25, C-28, C-32, C-33, C-46 | `tests/contract/test_path_time_positioning_engine.py`（临时 git 仓：时间/对象类型/脏工作区四值/浅克隆缺对象/重命名/大小写 Unicode/越界路径/嵌套 worktree/bare） |
| SC-005 | C-05, C-07, C-08, C-13, C-55 | `test_path_time_positioning_owner.py` + `test_path_time_positioning_wiring.py`（采用表 14 行、活/冻结夹具、既有载体兼容断言） |
| SC-006 | C-08, C-11, C-50, C-51, C-52, C-53, C-54, C-55, C-57 | `test_path_time_positioning_wiring.py` + `tests/integration/test_path_time_positioning_init.py` + Fact Impact Sweep 接线 diff |
| SC-007 | C-09, C-11, C-41, C-48, C-49, C-56, C-57, C-60 | `test_path_time_positioning_declarations.py` + 变更集归类与结构化搜索 + `sync-mirrors.py --check` + framework-map 指针检索 |
| SC-008 | C-58, C-59 | 经唯一测试入口 `bash scripts/bash/run-tests.sh` 的新增与既有相关测试输出、两项变异演练记录、基线失败名 `comm -13` 为空、`script-interface-check.py` 输出 |
| SC-009 | C-02, C-04, C-12, C-14, C-50, C-56, C-61 | 源↔镜像 `cmp` 与 `--check`、framework-map 指针解析、docs-sync 评估记录、glossary 提案记录、文档一致性检查 |
| SC-010 | C-01, C-62 | `test-evidence/verbatim-check.txt`（`**Input**` 114 chars / 306 bytes / SHA-256）、`test-evidence/eas-snapshot-<sha>.txt`、`dirty-file-baseline.txt`、相对 feature base 的变更集归类读数 |

## 6. 同趟守卫与 pinned-test 披露（EAS 成员）

- 新增 6 个守卫模块：`tests/contract/test_path_time_positioning_owner.py`、`test_path_time_positioning_grammar.py`、`test_path_time_positioning_engine.py`、`test_path_time_positioning_declarations.py`、`test_path_time_positioning_wiring.py`、`tests/integration/test_path_time_positioning_init.py`。
- 同趟重钉 4 个既有测试（不削弱，见 C-59）：`tests/contract/test_declaration_facts.py`、`tests/contract/test_structure_review_declarations.py`、`tests/contract/test_skill_delegation_surfaces_contract.py`、`tests/contract/test_stage_class_wiring.py`。
- 既有基线红项（`test_pinning_distribution.py::test_container_audit_empty_delta`、`test_stateful_skill_surfaces.py::test_container_audit_zero_new_members`、`test_expression_compatibility.py` 7 用例、`test_driver_gate_batch_containment.py` 2 用例、`test_checkpoint_recurrence.py::test_skill_md_and_the_existing_protocol_guard_are_byte_identical` 等）不修复、不新增失败测试名；`comm -13` 相对 implement 起点冻结基线为空。

## 7. overlap 归属裁决（§7.4；2026-12-22 实测）

`overlap-check.py --spec-dir .specify/specs/135-path-time-positioning --repo . --json-out .specify/specs/135-path-time-positioning/test-evidence/overlap-plan.json` 对 § 2 的 21 个共享交付根与既有 spec 实际交付面比较：`checked=116`、`current_paths=21`、`overlaps=203`（`same-path=152`、`nested-path=51`）、`decision=overlap`；完整 JSON（含 `overlaps[]`、`current_paths[]`、`checked_specs[]`）见 `test-evidence/overlap-plan.json`，裁决摘要：

- **新路径无 same-path 冲突**：owner 文档、事实、引擎（3 个新文件）没有与任何既有 spec 的 `same-path` 重叠；仅存在 `nested-path`（既有 spec 以目录级声明 `shared/definitions`、`shared/declarations`、`shared/declarations/facts`、`scripts/python` 覆盖该路径），裁决：新文件归本特性 135 独占创建，旧 spec 的目录级声明是历史声明宽度而非文件交付冲突，不构成并行写同一路径。
- **既有面 additive 重叠**：其余 18 个共享交付根（`shared/declarations/contract.yaml`、`shared/definitions/framework-map.md`、3 个 shared workflow、3 个命令模板、10 个 skill `SKILL.md`）与曾交付/修改这些路径的既有 spec 形成 `same-path` / `nested-path` 重叠（数量以 `test-evidence/overlap-plan.json` 的 `overlaps` 计数为准）。
- **归属裁决**：每个既有面重叠路径的唯一 owner 为**既有声明/交付该路径的特性**（或其既有 owner）；本特性 135 不主张这些路径的语义所有权，只做最小 additive 修改：`shared/declarations/contract.yaml` 按 C-49 追加 1 行登记、`shared/definitions/framework-map.md` 按 C-50 增 3 行登记、其余 16 个文件按 C-51…C-53 增补指针句（均不改变既有闭集/文法/步骤/字段）并同趟同步既有守卫重钉（C-59）；本线在独立 worktree 串行执行，两条线不得并行写同一路径；合并由驱动 U6 按集成协议处理。
- **状态脊注记**：按驱动纪律状态脊由驱动写入；本 spec 侧裁决记录于本 § 7 与 `test-evidence/overlap-plan.json`（plan 阶段产物落盘后由驱动 U4 复核并写入 `overlap_adjudication`）。

## 8. 注册与生命周期

- Feature 135 注册行（`.specify/features.md` line 144）与详情（`.specify/features/135-path-time-positioning.md`）在 plan 阶段同趟 `Draft → Planned`；`**Total Features**: 128` 不变，其他 Feature 行不动。
- 状态机 owner：`.specify/shared/workflow/feature-integration.md` § Status State Machine；`/speckit.plan` 不得落 `Implemented`。
- 无新 `/speckit.*` 命令、无新技能、无守护进程、无第二注册表/存储/运行时/依赖；不 push。
