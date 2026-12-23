# Feature Reference: 137-file-spacetime-coordinate（File Space-Time Coordinate / 文件时空坐标）

**Feature ID**: 137
**Feature Name**: File Space-Time Coordinate（文件时空坐标）
**Spec**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`（22 FR / 10 SC / 8 Shared Strings / 18 Assumptions；Clarifications Session 2026-12-23 10 条）
**Bundle**: `.specify/specs/137-file-spacetime-coordinate/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（3 文件 52 条款 C-01…C-52）+ `quickstart.md` + `feature-ref.md`
**Date**: 2026-12-23

## 1. 绑定关系（requirements 阶段已裁定；本阶段沿用）

- 独立 Feature 137（`File Space-Time Coordinate（文件时空坐标）`），不改绑既有 Feature；135 是同一能力的上一版（`Ready for Review`），137 原地演进其坐标协议定义并声明取代，**不改 135 规格树、135/136 两载体状态与历史档案**。plan 阶段两载体同趟 `Draft → Planned`（`.specify/features.md` 137 行与 `.specify/features/137-file-spacetime-coordinate.md`，Total Features 保持 130）；`/speckit.plan` MUST NOT 落 `Implemented`（归 `/speckit.implement`）。
- 语义关系：文件时空坐标只定位提交树中的文件条目；pinning/path#Heading、pin-audit、evidence/`evidenceRefs`、journal 指针文法、seal `pinned_commit`、skill-reference、docs `Source:` pointer、`path:line`、状态脊、feedback/wrap-up、SDD 阶段链全部保持不变；16 个既有接线源实测纯指针、零改动（见 `plan.md` § Fact Impact Sweep F-4/F-5）。

## 2. 共享交付根（declared delivery roots；overlap-check 输入集）

本特性在共享根（`shared/`、`scripts/`）上实际交付/修改的文件（repo-relative；镜像列于 § 3，不重复计入声明根）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `shared/definitions/path-time-positioning-definitions.md` | modify | 概念唯一 owner（[[STR-001]]）原地演进：11 章、双语术语 [[STR-007]]、`file://<filepath>@<hash>` 文法与零转义、文件级范围与已移除维度、14 行边界表、14 面采用表、历史只读与 137 取代声明、声明/引擎指针 |
| `shared/declarations/facts/path-time-positioning.yaml` | modify | 唯一声明事实（[[STR-002]]）原地演进：键保持 `path-time-positioning`、`statement` 6 键、`canonical_form_tokens` 2 键、结果类别 9 值、移除 `anchor_kinds` |
| `shared/definitions/framework-map.md` | modify | owner/fact/engine 三行描述更新为 [[STR-007]] 与 `file://<filepath>@<hash>`（三列形态与路径保留） |
| `scripts/python/path-time-positioning.py` | modify | 只读确定性引擎（[[STR-003]]）原地演进：四动作、CLI/结构化/输出/错误/退出码新契约、无 anchor/content_identity、声明事实三层启动校验（层 A1 CLI 用法/选项矩阵 `--action {parse,format,resolve,check}` 合法选项域在 fact 加载前校验、允许硬编码协议固定选项域；层 A2 顶层/statement 键集、类型/结构与协议标量常量校验；层 B 四成员词表作为运行时发射/分类词汇来自读取结果并作为唯一发射词汇；无硬编码第二份运行时成员表或集合/键集合相等断言，「无第二份硬编码值域副本」专指层 B；失配/损坏 exit 2） |

非共享根 / 无共享根登记：`.specify/shared/` 与 `.specify/scripts/python/` 镜像（由生成器投影，§ 3）；`.specify/glossary.md`（项目词汇表单文件，不在共享根比较域；既有 proposed 词条原地更新）；`.specify/specs/137-file-spacetime-coordinate/` 规格子树（含 `test-evidence/`）；`.specify/features/137-file-spacetime-coordinate.md` 与 `.specify/features.md`；`tests/` 下 6 个重编守卫模块（§ 6）。shared/declarations/contract.yaml 保持 122 行不变（非 modify）；16 个既有接线源（3 shared workflow + 3 command templates + 10 skills）纯指针零改动（非 modify）；templates/commands 目录与 12 份 per-tool 副本零改动。

## 3. 镜像映射（two hats）

**Baseline（编辑前，2026-12-23 实测）**：`python3 scripts/python/sync-mirrors.py --check` → rc 0；templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 146 / shared 152 files byte-identical，6 条 projection ok；`python3 scripts/python/regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像对无 NEW drift**（不写预写的绝对通过断言）。

| 源（编辑点） | 镜像（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------|--------|------|
| `shared/definitions/path-time-positioning-definitions.md` | `.specify/shared/definitions/path-time-positioning-definitions.md`（pair `shared → .specify/shared`） | `sync-mirrors.py --write` | 与编辑前基线（rc 0）比较无 NEW drift；`cmp` 逐字节一致 |
| `shared/declarations/facts/path-time-positioning.yaml` | `.specify/shared/declarations/facts/path-time-positioning.yaml`（同上） | 同上 | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（同上） | 同上 | 同上 |
| `scripts/python/path-time-positioning.py` | `.specify/scripts/python/path-time-positioning.py`（pair `scripts → .specify/scripts`，strict） | 同上 | 同上；无 `__pycache__` |
| `.specify/glossary.md`、`tests/`、规格子树、`.specify/features/137-file-spacetime-coordinate.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## 4. FR → 条款映射（22 行；从条款尾标机器抽取）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-52 | `contracts/declaration-and-wiring.contract.md` |
| FR-002 | C-41, C-43 | `contracts/declaration-and-wiring.contract.md` |
| FR-003 | C-42, C-45 | `contracts/declaration-and-wiring.contract.md` |
| FR-004 | C-01, C-05 | `contracts/coordinate-grammar.contract.md` |
| FR-005 | C-05, C-06, C-13, C-20, C-37, C-41, C-44 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-006 | C-02, C-03, C-04, C-05 | `contracts/coordinate-grammar.contract.md` |
| FR-007 | C-03, C-04, C-08, C-09, C-10, C-11, C-18, C-20, C-22 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md` |
| FR-008 | C-01, C-05, C-06, C-08, C-25, C-48 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-009 | C-07, C-10, C-11, C-12, C-17, C-18, C-19, C-20, C-21, C-22, C-23, C-24, C-25, C-27, C-36 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md` |
| FR-010 | C-11, C-19, C-24, C-25, C-26, C-27, C-28, C-29, C-34, C-37 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md` |
| FR-011 | C-07, C-12, C-13, C-14, C-15, C-23, C-28, C-31, C-35 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md` |
| FR-012 | C-12, C-14, C-16, C-23, C-31, C-32, C-33, C-34, C-35 | `contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md` |
| FR-013 | C-19, C-30, C-37, C-38, C-39, C-50 | `contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-014 | C-17, C-36, C-43, C-52 | `contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md` |
| FR-015 | C-45, C-46, C-47 | `contracts/declaration-and-wiring.contract.md` |
| FR-016 | C-41, C-44 | `contracts/declaration-and-wiring.contract.md` |
| FR-017 | C-48, C-49, C-50 | `contracts/declaration-and-wiring.contract.md` |
| FR-018 | C-43, C-52 | `contracts/declaration-and-wiring.contract.md` |
| FR-019 | C-40, C-51 | `contracts/declaration-and-wiring.contract.md` |
| FR-020 | C-52 | `contracts/declaration-and-wiring.contract.md` |
| FR-021 | C-52 | `contracts/declaration-and-wiring.contract.md` |
| FR-022 | C-52 | `contracts/declaration-and-wiring.contract.md` |

## 5. SC → 证据映射（10 行；条款从条款尾标机器抽取）

| SC | 条款 | 证据/守卫路径 |
|----|------|---------------|
| SC-001 | C-41, C-42, C-45 | `tests/contract/test_path_time_positioning_owner.py`（术语/定义章/11 章/变异演练）+ `test_path_time_positioning_wiring.py`（glossary/framework-map）+ owner/glossary/framework-map 检索输出 |
| SC-002 | C-05, C-06, C-13, C-26, C-37, C-38, C-41, C-44, C-48 | `test_path_time_positioning_grammar.py`（selector/旧格式拒绝）+ `test_path_time_positioning_engine.py`（9 类别/无 anchor 引擎面）+ `test_path_time_positioning_declarations.py`（无 anchor_kinds）+ 变异演练记录 |
| SC-003 | C-01, C-02, C-03, C-04, C-05, C-07, C-08, C-09, C-10, C-12, C-13, C-15, C-20, C-23 | `test_path_time_positioning_grammar.py`（文法/last-`@`/零转义往返/format 拒绝/时间分类）+ `test_path_time_positioning_engine.py`（归一化/提交树 blob/JSON 输出 schema/临时 git 仓夹具） |
| SC-004 | C-07, C-08, C-10, C-11, C-12, C-14, C-15, C-16, C-17, C-18, C-19, C-20, C-21, C-22, C-23, C-24, C-25, C-26, C-27, C-28, C-29, C-30, C-31, C-32, C-33, C-34, C-35, C-38, C-39, C-50 | `test_path_time_positioning_engine.py`（9 类结果/退出码/批量/只读探针/双跑/仓库上下文/工作区观察/事实启动）+ `test_path_time_positioning_declarations.py`（fact 6 键/contract 122 行/篡改 exit 2）+ `test_declaration_facts.py`/`test_structure_review_declarations.py`/`test_skill_delegation_surfaces_contract.py`（登记不变） |
| SC-005 | C-01, C-06, C-17, C-30, C-36, C-38, C-39, C-43, C-47, C-48, C-52 | `test_path_time_positioning_grammar.py` + `test_path_time_positioning_wiring.py` + `test_path_time_positioning_declarations.py` + 变更集/结构检索 + 旧格式/selector 变异记录 |
| SC-006 | C-48, C-49, C-50 | 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（`--serial` / `--workers 4`）6 守卫输出 + 变异记录 + `test-evidence/plan.jsonl`（plan 阶段 E3 `not-run-docs-only`） |
| SC-007 | C-41, C-43, C-44, C-52 | 对照 feature base 的 `git diff`/哈希 + `features.md` 135/136 行读取 + 既有载体/pin-audit 夹具输出 |
| SC-008 | C-40, C-41, C-42, C-45, C-46, C-47, C-51 | `sync-mirrors.py --check` / `cmp` + framework-map/glossary 检索 + `doc-consistency-check.py --faces reader` + docs-sync 评估记录 + `test_path_time_positioning_wiring.py` / `test_path_time_positioning_init.py` |
| SC-009 | C-52 | `test-evidence/verbatim-check.txt`（195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`）+ `test-evidence/eas-snapshot-<sha>.txt` + `test-evidence/dirty-file-baseline.txt` + 变更集归类读数 |
| SC-010 | C-52 | `test-evidence/plan-gates.txt` + 两载体字段读取 + `test_registry_completeness.py::test_c3_features_header_count_matches_rows` 输出 |

## 6. 同趟守卫与 pinned-test 披露（EAS 成员）

- **6 个既有守卫模块原地重编（`pinned-test` / modify）**：`tests/contract/test_path_time_positioning_owner.py`、`test_path_time_positioning_grammar.py`、`test_path_time_positioning_engine.py`、`test_path_time_positioning_declarations.py`、`test_path_time_positioning_wiring.py`、`tests/integration/test_path_time_positioning_init.py`。Fact Impact Sweep 的 `affected` 节点全部落在这些模块内（详见 `plan.md` § Fact Impact Sweep 与 `test-evidence/fact-impact-sweep.txt`）：旧闭集常量（`RESULT_CATEGORIES` 11 值、`STATEMENT_KEYS` 7 键、`CANONICAL_FORM_TOKENS` 6 键、`CANONICAL_TERM`、`CHAPTERS[4]`、`len(result_categories)==11`）、旧 locator/锚点/转义夹具、旧错误模板与旧术语断言均按新协议重钉，不删除/跳过/放宽；每类配正反 fixture 与至少一次具名变异演练。
- **3 个既有声明消费者守卫不改（coincidental，非 EAS 成员）**：`tests/contract/test_declaration_facts.py`（`POST_135_FACT_KEYS = {"path-time-positioning"}` 登记键不变）；`tests/contract/test_structure_review_declarations.py`（`contract.yaml` 末行/键集不变）；`tests/contract/test_skill_delegation_surfaces_contract.py`（`contract.yaml` 122 行/末行不变）——因 fact 键与 `contract.yaml` 行数不变，其断言实测保持通过，无需修改（与 brief 预判不同，实测披露）。
- **其他 coincidental 命中**：`tests/contract/test_harness_triple_structure.py:236`（无关 fixture id 子串）；`tests/contract/test_stage_class_wiring.py:191`（未改 `implement.md` 的基线哈希/注释）；`tests/unit/test_document_utils_office_docx.py`（LibreOffice `file://` URI 夹具）。

## 7. overlap 归属裁决（2026-12-23 实测）

`overlap-check.py --spec-dir .specify/specs/137-file-spacetime-coordinate --repo . --json-out .specify/specs/137-file-spacetime-coordinate/test-evidence/overlap-plan.json` 以 § 2 的 4 个共享交付根与既有 spec 的实际交付面比较；完整 JSON 见 `test-evidence/overlap-plan.json`，裁决摘要见下（读数以该 JSON 为准）：

- **与 Feature 135 的原地演进重叠（预期）**：owner、fact、engine 三路径由 135 创建、由 137 原地演进；`framework-map.md` 由 135 新增三行、由 137 更新描述。裁决：137 按 requirements FR-002/FR-014 声明取代 135 的坐标协议定义；135 规格树与两载体只读不改（FR-018）；同一时刻仅本 worktree 串行修改这些路径，无并行写冲突；`framework-map.md` 属共享注册面，既有其他特性也曾追加/修改其行，137 只更新自身三行、不动其他行。
- **与 135 之外的既有 spec 的 `framework-map.md` 重叠**：为共享注册表的既有历史声明重叠；裁决同 `feature-ref` 惯例——既有行所有权归各自特性，137 只改 owner/fact/engine 三行描述，不主张新所有权、不改其他行。
- **与 135 之外的既有 spec 的 owner/fact/engine 路径重叠**：不应出现（三路径为 135 新建）；如 `overlap-plan.json` 出现任何此类条目，按实际 JSON 逐条列出并在实现前重测（本阶段实测见下）。
- **状态脊注记**：本条裁决记录于本 § 7 与 `test-evidence/overlap-plan.json`；不静默。

### 7.1 实测读数与逐条处置

- `decision=overlap`；`checked=118`；`current_paths=4`（§ 2 的 4 个共享交付根）；`overlaps=35`（`same-path=23`、`nested-path=12`；26 个既有 spec）；完整逐条记录见 `test-evidence/overlap-plan.json`，读数同时落入 `test-evidence/plan-gates.txt`。逐路径裁决如下（覆盖全部 35 条，无静默）：

| 当前路径 | 重叠读数 | 逐条裁决 |
|----------|----------|----------|
| `shared/definitions/path-time-positioning-definitions.md` | same-path 1（135）；nested-path 1（089 的 `shared/definitions` 目录级声明） | 135 为上一版交付，137 原地演进并声明取代其坐标协议定义（FR-002/FR-014），135 档案只读（FR-018）；089 为目录级历史声明宽度，非文件冲突；本 worktree 串行独占修改 |
| `shared/declarations/facts/path-time-positioning.yaml` | same-path 1（135）；nested-path 3（084/088/093 的 `shared/declarations` 或 `shared/declarations/facts` 目录级声明） | 同上：135 原地演进；目录级声明为历史宽度，不构成并行写同一文件 |
| `scripts/python/path-time-positioning.py` | same-path 1（135）；nested-path 7（027/033/056/067/088/089/093 的 `scripts/python` 目录级声明） | 同上：135 原地演进；其余 7 条为目录级历史声明，不是文件交付冲突 |
| `shared/definitions/framework-map.md` | same-path 20（048/073/078/084/089/095/097/100/105/107/109/110/111/112/113/120/121/132/134/135）；nested-path 1（089 的 `shared/definitions` 目录级声明） | 共享地图注册面的既有行所有权归各自特性；137 只更新 owner/fact/engine 三行描述（C-46），不改其他行、不主张新所有权；其中 135 same-path 同时是 137 的取代对象；无并行写冲突（本 worktree 串行） |

- 归属结论：4 个共享交付根均由本特性（作为 135 的原地演进）修改；除 135 外无任何既有 spec 对这些文件主张 same-path 交付——全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）与 12 条 nested-path 目录级声明（含 089 对 framework-map 的 1 条、其余 11 条落在 owner/fact/engine 的目录级声明）均已逐条裁决；135/136 两载体与规格树只读不动。
- 状态脊注记：本条裁决记录于本 § 7 与 `test-evidence/overlap-plan.json`；不静默。

## 8. 注册与生命周期

- `.specify/features.md` 137 行：`Status: Planned`（与 `.specify/features/137-file-spacetime-coordinate.md` 同趟 `Draft → Planned`）；`Total Features` 保持 130；Last Updated 记录 plan 落账；`Spec Path` 指向本规格 `requirements.md`，`Feature Details` 指向详情文件。
- 135/136 行与详情状态保持 `Ready for Review` 不动；135/136 规格树与 dated 证据字节不变。
- 本阶段为 docs-only：未运行测试套件/`--full`（E3 `not-run-docs-only`）；`plan.jsonl` 记六字段证据。
