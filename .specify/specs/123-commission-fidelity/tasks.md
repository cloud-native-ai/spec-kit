# Tasks: Commission Fidelity（委托保真）

**Requirement ID**: 123
**Requirement Key**: 123-commission-fidelity
**Related Feature**: 123 Commission Fidelity（委托保真）
**Input**: Design documents from `.specify/specs/123-commission-fidelity/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (5 files, 28 clauses), quickstart.md, feature-ref.md
**Basis**: plan `03d67a9ad`（Expected Artifact Set · standard 17 成员；Mirror Obligations 单 shared 对；Fact Impact Sweep 9 类零 affected）

**Tests Mode**: ON — 宪法 Principle IV（Test-First & Contract-Driven Implementation）要求先写/先跑测试；本特性交付类属 Principle VII 的 NON-NEGOTIABLE 条款「Template-only features」，故测试形态是**结构契约模块** `tests/contract/test_commission_fidelity.py`（18 个测试函数，内容/标题/封闭集/镜像一致性断言），不是 unit/integration 测试。红先证据义务按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T004），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=2`；`effective=not_evaluated`；`effective_reason=dependency-edge`（本阶段生成链为单一串行依赖链：读设计文档 → 生成任务行 → 结构校验 → 三门与覆盖读数 → registry → 提交，前件产出即后件输入；无子代理派发，故无 dispatch/settle 区间）。

**Organization**: 任务按用户故事分组；每个故事以「守卫存在（Foundational）→ 作者该故事负责的 owner 文档内容 → 运行该故事的守卫断言 → 认领条款绿点」推进。

## Definition of Done (DoD)

- DoD-1: owner 文档落框架源 `shared/definitions/commission-fidelity-definitions.md`，经镜像引擎投影，两处逐字节一致；五节各恰一次
- DoD-2: 结构守卫模块 18 个测试函数经唯一入口先红后绿，失败名相对冻结基线零新增
- DoD-3: 适用面映射只声明六个接触点（欠/不欠 + 一句判据），被点名文件与 `templates/commands/review.md` 零改动
- DoD-4: 范围读数齐备（变更集 ⊆ 允许差异集 ①–⑥、`.specify/constitution.md` 零改动、SC-006 / FR-019 计数 = 1）
- DoD-5: 收尾披露「待落位」状态与交接契约四项（`verification.md` + 状态脊）
- DoD-6: registry 载体随实现事实同步（`.specify/features.md` 123 行 + `.specify/features/123-commission-fidelity.md`）

**DoD Status**: pending

## Completion Gate

- GATE-1: 守卫模块经唯一入口全绿且失败名零新增 — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_commission_fidelity.py` 退出码 0 且 `18 passed`；同名次 `--names-out` 失败清单与 implement 入口冻结基线 `.specify/specs/123-commission-fidelity/baseline-failed.txt`（冻结动作归 `/speckit.implement` 的 Test runs 契约）比较 `comm -13` 无新增名字
- GATE-2: 镜像义务逐字节一致 — check: `python3 scripts/python/sync-mirrors.py --check --only shared` 相对编辑前基线（2026-12-10 实测 rc 0、138 文件逐字节一致；T001 复采）无**新增**漂移，且 `cmp shared/definitions/commission-fidelity-definitions.md .specify/shared/definitions/commission-fidelity-definitions.md` 退出码 0
- GATE-3: 无遗留任务行 — check: `grep -cE '^- \[[ >]\]' .specify/specs/123-commission-fidelity/tasks.md` 输出 0
- GATE-4: 所有 `**Path**: final` 的成功判据在 `verification.md` 为 `SC-00N_status=pass`（SC-001…SC-005），且 smoke 记录三字段齐备（`smoke_command=` 一条、`smoke_exit_code=0`、`smoke_evidence_path=` 指向存在且非空文件；条件集 owner 为 `shared/workflow/acceptance-hardening.md` § Gates）
- GATE-5: red-run 记录完备且有效 — check: 对 `.specify/specs/123-commission-fidelity/verification.md` 逐块扫描 `## Red-run record — ` 标签行且五键各恰一次（`red_run_command` / `red_run_exit_code` / `red_run_failing_count` / `red_run_failing_names` / `red_run_evidence_path`），退出码非零、失败数为正整数、失败名条数等于失败数、证据路径存在且非空；schema 与有效性规则归 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（本特性为 0）+ `### Expected Artifact Set` 的 17 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/123-commission-fidelity/plan.md` | verify | T003, T022 | plan 阶段已产出；守卫文法与映射成员由它派生 |
| 2 | expected-artifact | `.specify/specs/123-commission-fidelity/research.md` | verify | T003 | M-10 解析文法 → 守卫解析器 |
| 3 | expected-artifact | `.specify/specs/123-commission-fidelity/data-model.md` | verify | T003 | V-01…V-17 与 18 函数名册对齐 |
| 4 | expected-artifact | `.specify/specs/123-commission-fidelity/quickstart.md` | verify | T031 | S-1 复跑并写 `notes/quickstart-run.md` |
| 5 | expected-artifact | `.specify/specs/123-commission-fidelity/contracts/principle-and-owner.contract.md` | verify | T005, T006, T007, T009, T010, T011 | C-01…C-06 绿点分区（一行一条款） |
| 6 | expected-artifact | `.specify/specs/123-commission-fidelity/contracts/ledger-and-classes.contract.md` | verify | T012, T013, T014, T015, T016, T017, T018, T019, T020, T021 | C-07…C-16 绿点分区 |
| 7 | expected-artifact | `.specify/specs/123-commission-fidelity/contracts/mapping.contract.md` | verify | T022, T027, T028 | C-17…C-19 绿点分区 |
| 8 | expected-artifact | `.specify/specs/123-commission-fidelity/contracts/contract-test.contract.md` | verify | T003, T004, T024 | C-20…C-23 绿点分区 |
| 9 | expected-artifact | `.specify/specs/123-commission-fidelity/contracts/scope-and-handoff.contract.md` | verify | T027, T028, T029, T030, T032 | C-24…C-28 绿点分区 |
| 10 | expected-artifact | `.specify/specs/123-commission-fidelity/feature-ref.md` | verify | T003 | FR→条款表（28 行）驱动断言分布 |
| 11 | expected-artifact | `.specify/specs/123-commission-fidelity/verification.md` | produce | T004, T007, T023, T027, T028, T032 | red-run / smoke / 范围读数 / 交接披露 |
| 12 | expected-artifact | `.specify/specs/123-commission-fidelity/requirements.md` | update | T005 | 仅当逐字复验失败时就地修复 Input（update 票）；否则只读 |
| 13 | expected-artifact | `shared/definitions/commission-fidelity-definitions.md` | produce | T008, T012, T013, T014, T015, T016, T017, T018, T019, T020, T021, T022 | 骨架 + 五节内容的唯一 owner |
| 14 | expected-artifact | `.specify/shared/definitions/commission-fidelity-definitions.md` | produce | T009, T025 | 镜像只由同步引擎生成 |
| 15 | expected-artifact | `tests/contract/test_commission_fidelity.py` | produce | T003, T004 | pinned-test；18 函数先红后绿 |
| 16 | expected-artifact | `.specify/features/123-commission-fidelity.md` | update | T026 | 详情文件随实现事实同步 |
| 17 | expected-artifact | `.specify/features.md` | update | T026 | 索引 123 行随实现事实同步 |

- **Fact Impact Sweep**: F1–F9 零 `affected`（F7 / F9 仅 coincidental 命中：`T138` 任务号与验收域同形词）→ 无 pinned-test re-pin 行。
- **Action 词表**: `produce` / `update` 按模板；`verify` 用于 plan 阶段（`03d67a9ad`）已落盘、implement 只消费/复验的成员——这是本文档对模板动作词表的窄扩展，理由为成员集整体早于 tasks 阶段。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本表不复述）；显式依赖用该模板定义的 blockedBy 标签写法（本文档不重述其括号形态）。所有路径以仓库根为基准。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点与冻结基线就绪；无外部环境依赖（本地仓 + CPython 标准库 + 既有 pytest），故无 Environment Prerequisites 节。

- [X] T001 Create `.specify/specs/123-commission-fidelity/notes/` 并写 `.specify/specs/123-commission-fidelity/notes/pre-change-measurements.md`：复采镜像基线 `python3 scripts/python/sync-mirrors.py --check --only shared`（与 plan 阶段 dated record 对照）；失败名基线路径与冻结动作按指针归 `skills/internal/implement-feature/SKILL.md` § Test runs，此处不重述
- [X] T002 Freeze 条款覆盖基线 `.specify/specs/123-commission-fidelity/coverage-baseline.txt`：`python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/123-commission-fidelity --freeze` 输出重定向到该路径（语料排除本 spec），随后运行记账并把 claimed / clause-uncovered / FR-lane 读数写入 `.specify/specs/123-commission-fidelity/test-evidence/coverage-accounting.txt`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫模块与其红跑是先于一切 owner 文档落盘的阻塞前提（C-22：在 owner 文档落盘**前**留下红读数）。该模块是 US5 的机械载体、被全部故事共享，故置于 Foundational。

**⚠️ CRITICAL**: 任何 owner 文档内容（T008 起）MUST NOT 先于 T004 的红跑发生。

- [X] T003 [blockedBy: T001] Author 结构守卫模块 `tests/contract/test_commission_fidelity.py`：按 `contracts/contract-test.contract.md` § 断言分布 实现 18 个测试函数（六类断言，C-21）；五套固定文法解析辅助（`research.md` M-10：五节标题 / 字段表 `| 字段 | 语义 | 必填条件 |` / 两行取值域声明 / `### 要件 N：` + `- changes: ` / `- unchanged: ` / `### 步骤 N：` + `- 输入：` / `- 输出：` / `- 判定：` / 映射表 `| 接触点 | 路径引用 | 欠/不欠 | 判据 |`）；草案义务标签解析（草案节 `- **…**：` 形，恰六条，供 C-06 的标签缺席锚）；完整性谓词（分支负例集：至少十例 + 一例正例，分支清单见 C-08）；反向样本腿（`tmp_path`（仓库外）变异，守住「测试逻辑零写仓库树」边界）；`pytestmark = pytest.mark.contract`；CPython ≥3.8 标准库 only；随后经唯一入口证明收集：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_commission_fidelity.py`（期望 18 collected） [green: contracts/contract-test.contract.md#C-20] [green: contracts/contract-test.contract.md#C-21]
- [X] T004 [blockedBy: T003] Red run：在 owner 文档缺席的树上经唯一入口运行 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_commission_fidelity.py`（只读；可选：命令前加 `PYTHONDONTWRITEBYTECODE=1`、pytest 参数追加 `-p no:cacheprovider` 抑制解释器 / 运行器缓存写——可选项，不改变唯一入口前提）；把命令、完整输出与退出状态一次性捕获到 `.specify/specs/123-commission-fidelity/test-evidence/red-first-2026-12-10.txt`；逐条判读失败原因为**结构缺失**（owner 文档 / 节 / 可解析样例不存在），MUST NOT 为导入错误、正则笔误或夹具错误；按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 在 `verification.md` 写入五键 `## Red-run record —` 块（标签按该 owner 的标签规则点名本测试集） — 承载 FR-022 [green: contracts/contract-test.contract.md#C-22]

---

## Phase 3: User Story 1 - 原则草案与 owner 文档（可判定）(Priority: P1) — MVP 成员

**Goal**: 原则草案的指针关系可判定，owner 文档骨架五节可定位，镜像首次等价成立。

**Independent Test**: 复验 Input 逐字、草案六义务项 + Rationale 与指针 / 零表行、五节标题恰一次、两处 owner 文件逐字节一致（`::test_principle_pointer_consistency` 等通过）。

- [X] T005 [US1] Re-verify 本规格 `**Input**` 两段逐字保真并把读数写入 `.specify/specs/123-commission-fidelity/test-evidence/verbatim-check-implement.txt`；失败时就地修复 `.specify/specs/123-commission-fidelity/requirements.md` 的 `**Input**` 字段（该成员的 update 票）— 承载 FR-001 [green: contracts/principle-and-owner.contract.md#C-01]
- [X] T006 [US1] 经唯一入口运行 `tests/contract/test_commission_fidelity.py::test_principle_draft_six_obligations_and_rationale`，确认「待落位原则草案」节六义务项 + Rationale 逐字齐备（requirements 阶段已落盘，风险为漂移）— 承载 FR-002 [green: contracts/principle-and-owner.contract.md#C-02]
- [X] T007 [US1] 记录宪法零改动范围读数：`git diff --name-only BASELINE..HEAD -- .specify/constitution.md` 为空（BASELINE 取得方式参见 `.specify/specs/123-commission-fidelity/requirements.md` § Success Criteria 度量口径），把读数追加到 `verification.md` § Scope readings — 承载 FR-003 [green: contracts/principle-and-owner.contract.md#C-03]
- [X] T008 [US1] [blockedBy: T004] Author `shared/definitions/commission-fidelity-definitions.md` 骨架：双语标题；开篇 owner 声明（声明五节所拥有的内容面、框架源与镜像路径、其余位置 MUST 按路径引用）；五节标题逐字按 C-05 固定；每节一句归属声明；MUST NOT 转述原则的义务清单与 Rationale 结论句、MUST NOT 以编号引用原则（`XXV` / 小写 `xxv` 缺席；含原则名行不出现 `25` 与结构性罗马数字词元——缩写白名单 `ID`/`CLI`/`XML`/`MD` 豁免）— 承载 FR-005、FR-006
- [X] T009 [US1] [blockedBy: T008] 首次生成镜像：`python3 scripts/python/sync-mirrors.py --write --only shared`，随后 `cmp shared/definitions/commission-fidelity-definitions.md .specify/shared/definitions/commission-fidelity-definitions.md` 逐字节一致，且 `--check --only shared` 相对 2026-12-10 基线无新增漂移（五节内容完成后的最终复采为 T025）— 承载 FR-004 [green: contracts/principle-and-owner.contract.md#C-04]
- [X] T010 [US1] [blockedBy: T009] 经唯一入口运行 `tests/contract/test_commission_fidelity.py::test_owner_document_five_sections`，五节标题各恰一次且可解析、`^## ` 节计数恰为 5（无第六节） — 承载 FR-005 [green: contracts/principle-and-owner.contract.md#C-05]
- [X] T011 [US1] [blockedBy: T010] 经唯一入口运行 `::test_principle_pointer_consistency` 与 `::test_principle_draft_has_no_field_tables`，原则草案含 owner 指针且零表行；owner 文档按名称引用原则、不引用编号（`XXV` / 小写 `xxv` 缺席、含原则名行无 `25` 与结构性罗马数字词元——缩写白名单 `ID`/`CLI`/`XML`/`MD` 豁免、`MILD`/`LID` 不误报）、不转述草案义务标签与 Rationale 结论句 — 承载 FR-006 [green: contracts/principle-and-owner.contract.md#C-06]

**Checkpoint**: US1 独立可验——草案指针 + 五节骨架 + 镜像等价成立。

---

## Phase 4: User Story 2 - 保真台账与要件四类（可复算）(Priority: P1) — MVP 成员

**Goal**: § 台账字段封闭集（五字段 / 3+3 取值域 / 必填条件 / 落点与排序）、§ 规范载体、§ 要件四类（判别与样例）成文且被守卫复算。

**Independent Test**: `::test_ledger_field_closed_set`、`::test_ledger_value_domains_and_required_conditions`、`::test_ledger_completeness_negative_cases`、`::test_ledger_placement_and_ordering`、`::test_canonical_carrier_forms`、`::test_load_bearing_classes_and_discriminator`、`::test_class_samples_one_changes_one_unchanged`、`::test_terminology_merge_ban` 全绿。

- [X] T012 [US2] [blockedBy: T011] Author `shared/definitions/commission-fidelity-definitions.md` § 2 台账字段封闭集：表头 `| 字段 | 语义 | 必填条件 |` + 恰五行代码跨度字段（`source_span` / `kind` / `target_span` / `disposition` / `reason`，逐字段语义；语义与必填条件两列非空；`disposition` 语义含「丢弃处置」限定语）；经唯一入口运行 `::test_ledger_field_closed_set` — 承载 FR-007 [green: contracts/ledger-and-classes.contract.md#C-07]
- [X] T013 [US2] [blockedBy: T012] Author § 2 取值域两行声明（`kind` 恰三值；`disposition` 恰三值）+ 必填条件句（`source_span` / `kind` / `target_span` 恒必填——`dropped` 时 `target_span` 承载具名缺口位；`disposition` 仅 `dropped` 必填；`reason` 在 `renamed` 或 `excluded-with-reason` 必填）+ 完整性谓词（判定集：至少十例分支负例 + 一例正例，分支清单见 C-08）；运行 `::test_ledger_value_domains_and_required_conditions` 与 `::test_ledger_completeness_negative_cases` — 承载 FR-008 [green: contracts/ledger-and-classes.contract.md#C-08]
- [X] T014 [US2] [blockedBy: T013] Author § 2 落点与排序句：台账随转述工件共存（thinking 摘要 / 任务 brief / 派发载荷 / 评审记录）、载体从属与生命周期、不新建存储 / 索引 / 第二状态面、按 `source_span` 原文出现序排序、载体非字段语义 owner；运行 `::test_ledger_placement_and_ordering` — 承载 FR-009 [green: contracts/ledger-and-classes.contract.md#C-09]
- [X] T015 [US2] [blockedBy: T014] Author § 1 规范载体内容：原文保留位置（session / task brief / `requirements.md` 的 Input 字段）+ 两种提示词引用形态（内嵌原文块 + 稳定 id，或路径锚点）+ 两跳同规覆盖句；运行 `::test_canonical_carrier_forms` — 承载 FR-010 [green: contracts/ledger-and-classes.contract.md#C-10]
- [X] T016 [US2] [blockedBy: T015] Author § 3 要件四类：四类成员与成员判据、判别程序（删掉它，交付物会不会变？会变即要件）含「入口 ≠ 范围」「示例 ≠ 全集」；运行 `::test_load_bearing_classes_and_discriminator` — 承载 FR-011 [green: contracts/ledger-and-classes.contract.md#C-11]
- [X] T017 [US2] [blockedBy: T016] Author § 3 样例：每类恰一行 `- changes: ` 样例与恰一行 `- unchanged: ` 反例；运行 `::test_class_samples_one_changes_one_unchanged` — 承载 FR-012 [green: contracts/ledger-and-classes.contract.md#C-12]
- [X] T018 [US2] [blockedBy: T017] Author § 3 术语合并禁令：「设计模式」与「设计模型」未经确认 MUST NOT 合并；运行 `::test_terminology_merge_ban` — 承载 FR-013 [green: contracts/ledger-and-classes.contract.md#C-13]

**Checkpoint**: US2 独立可验——台账与要件判别从 owner 文档可复算（负例全部判定一致）。

---

## Phase 5: User Story 3 - 回译校验（行动前可判定）(Priority: P1) — MVP 成员

**Goal**: § 回译程序四步 × 三要素成文，两类处置与两条禁止可定位，两跳同规不豁免。

**Independent Test**: `::test_back_translation_four_steps`、`::test_back_translation_timing_and_dispositions`、`::test_both_hops_anchor_obligation` 全绿。

- [X] T019 [US3] [blockedBy: T018] Author `shared/definitions/commission-fidelity-definitions.md` § 4 回译程序四步（重建 → 逐要件 diff → 按台账 kind 分类 → 处置），每步含 `- 输入：` / `- 输出：` / `- 判定：`；运行 `::test_back_translation_four_steps` — 承载 FR-014 [green: contracts/ledger-and-classes.contract.md#C-14]
- [X] T020 [US3] [blockedBy: T019] Author § 4 行动前时机、两类处置（交互式提问 / 无人值守具名裁定 + 收尾披露）与两条禁止（静默压缩、静默丢弃）；运行 `::test_back_translation_timing_and_dispositions` — 承载 FR-015 [green: contracts/ledger-and-classes.contract.md#C-15]
- [X] T021 [US3] [blockedBy: T020] Author § 4 / § 1 两跳同规句与跨语言原文锚点义务（第二跳 MUST NOT 以「第一跳已保真」免除台账与回译）；运行 `::test_both_hops_anchor_obligation` — 承载 FR-016 [green: contracts/ledger-and-classes.contract.md#C-16]

**Checkpoint**: US3 独立可验——回译四步与处置成文，静默压缩被明文禁止。

---

## Phase 6: User Story 4 - 适用面映射（声明而非接线）(Priority: P2)

**Goal**: § 适用面映射声明封闭接触点集（六点名 + review 双路径），逐行欠/不欠 + 一句判据；被点名文件零改动。

**Independent Test**: `::test_mapping_closed_set_coverage` 与 `::test_mapping_rows_shape` 全绿；映射行只含路径引用、欠/不欠读数与判据。

- [X] T022 [US4] [blockedBy: T021] Author `shared/definitions/commission-fidelity-definitions.md` § 5 适用面映射：表头 `| 接触点 | 路径引用 | 欠/不欠 | 判据 |`；表体恰六行、一行一个接触点（>6 或 <6 均违例）；review 行同行点名 `skills/internal/review-feature-quality/SKILL.md` 与 `templates/commands/review.md`（只读路径引用）；逐行欠/不欠 + 一句判据 + 声明语义注记（现状读数、非待办、接线属后续特性）；运行 `::test_mapping_closed_set_coverage` 与 `::test_mapping_rows_shape` — 承载 FR-017 [green: contracts/mapping.contract.md#C-17]

**Checkpoint**: US4 独立可验——映射声明可解析，覆盖数 = 声明数，被点名文件零触碰。

---

## Phase 7: User Story 5 - 定向契约测试（结构守卫）(Priority: P2)

**Goal**: 守卫故事收口——完整 owner 文档上全模块转绿、失败名零新增、断言边界审计成立。

**Independent Test**: 唯一入口运行全模块 `18 passed`；断言集合只判文档结构与封闭集。

- [X] T023 [US5] [blockedBy: T022] 在五节内容完成的树上经唯一入口运行全模块 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_commission_fidelity.py`（只读；可选：命令前加 `PYTHONDONTWRITEBYTECODE=1`、pytest 参数追加 `-p no:cacheprovider` 抑制解释器 / 运行器缓存写——可选项，不改变唯一入口前提），期望 `18 passed`；完整输出 + 退出状态捕获到 `.specify/specs/123-commission-fidelity/test-evidence/green-run.txt`；`verification.md` 写 smoke 三字段（`smoke_command` = 该命令、`smoke_exit_code=0`、`smoke_evidence_path` = 该文件）；同名次失败清单 `comm -13` 相对 implement 入口冻结基线为空 — 承载 FR-020、FR-021
- [X] T024 [US5] [blockedBy: T023] 审计守卫断言集合的「非 linter」边界：只判文档结构与封闭集、测试逻辑只读（零写仓库树——复算读数：测试运行前后两次 `git status --porcelain` 剔除 `?? .pytest_cache/` 行后逐行一致 + 测试代码静态审计无仓库树写调用；解释器 / 运行器生成的缓存路径 `__pycache__` / `.pytest_cache` 不计入判据——`.gitignore` 覆盖或按剔除规则豁免；唯一例外是 `tmp_path` 内的夹具副本——仓库外临时目录）、无运行时记录扫描 / 网络、无新流程步骤、无新脚本、pytest 模块排除于脚本接口契约；审计记录写入 `.specify/specs/123-commission-fidelity/test-evidence/guard-boundary-audit.txt` — 承载 FR-023 [green: contracts/contract-test.contract.md#C-23]

**Checkpoint**: US5 独立可验——守卫全绿且其能力边界成文。

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: 镜像终态、范围 / 单一 owner / 命名 / 相对判据读数、quickstart 复跑与交接披露。本相位不携带故事标签（校验规则）。

- [X] T025 Final 镜像复采：`python3 scripts/python/sync-mirrors.py --write --only shared` 后 `--check --only shared` 无新增漂移 + `cmp` 两处 owner 文件逐字节一致（覆盖 plan § Mirror Obligations 的单 shared 行；对 T009 的终态复验）— 承载 FR-004
- [X] T026 [blockedBy: T023] 更新 registry 载体：`.specify/features/123-commission-fidelity.md`（Status Tracking 增 implement 行、Key Changes、Last Updated）与 `.specify/features.md` 123 行（实现读数 + Last Updated；状态按 implement 完成度读数，不在本行预先翻转）
- [ ] T027 [blockedBy: T022,T025] 范围审计（读数而非测试断言）：按 `.specify/specs/123-commission-fidelity/requirements.md` § Success Criteria 度量口径计算变更集（`git diff --name-only BASELINE..HEAD` ∪ 未跟踪文件），断言 ⊆ 允许差异集 ①–⑥、`.specify/constitution.md` 与七个映射点名路径不在变更集、无新脚本、镜像对逐字节一致；逐文件归类写入 `verification.md` § Scope readings — 承载 FR-003、FR-018、FR-024 [green: contracts/mapping.contract.md#C-18] [green: contracts/scope-and-handoff.contract.md#C-24]
- [ ] T028 [blockedBy: T027] 单一 owner 计数读数：对台账字段封闭集与映射成员集分别执行 SC-006 口径的全仓检索（含允许例外集归类），计数 = 1；命中清单与逐命中归类写入 `verification.md` § Scope readings — 承载 FR-019、FR-025 [green: contracts/mapping.contract.md#C-19] [green: contracts/scope-and-handoff.contract.md#C-25]
- [ ] T029 [P] Naming check：三个术语按 Grounded Naming 原样出现（Commission Fidelity（委托保真） / Fidelity ledger（保真台账） / Load-bearing classes（要件四类）），owner 文档落 `shared/definitions/`；记录写入 `.specify/specs/123-commission-fidelity/test-evidence/naming-check.txt` — 承载 FR-026 [green: contracts/scope-and-handoff.contract.md#C-26]
- [ ] T030 [blockedBy: T023,T025] 相对判据读数：记录镜像失败对集合（编辑前基线 vs 终态 `--check` 输出）与测试失败名集合（冻结基线 vs T023 运行）及其 `comm -13` 比较，写入 `.specify/specs/123-commission-fidelity/test-evidence/relative-criteria.txt`；不以「全绿 / 绝对通过」作判据 — 承载 FR-027 [green: contracts/scope-and-handoff.contract.md#C-27]
- [ ] T031 [P] Quickstart 复跑：重执行 `.specify/specs/123-commission-fidelity/quickstart.md` S-1 的第 1 / 3 / 4 条（读数不变）与第 2 条（实现后期望 `exit=0`；实现前的 `exit=1` 保持 dated record 不重写），把真实输出与 teardown（无）写入 `.specify/specs/123-commission-fidelity/notes/quickstart-run.md` — 承载 FR-028（入参可定位性）
- [ ] T032 [blockedBy: T027,T028,T031] 落位交接披露：在 `verification.md` 写入「待落位」状态与交接契约四项（入参 / 回指 / 不回写 / 非编号预留，逐项可定位）+ 线后 `/speckit.constitution` 的输入指针（本规格 + owner 文档）；MUST NOT 宣称原则已生效或已落位 — 承载 FR-028 [green: contracts/scope-and-handoff.contract.md#C-28]

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始
- **Foundational (Phase 2)**: 依赖 Setup；**阻塞所有故事**——守卫模块与红跑先于任何 owner 文档内容（C-22）
- **US1 (Phase 3)**: Foundational 之后；产出骨架与指针对象，后续各节的宿主
- **US2 (Phase 4)**: 依赖 US1（在已落盘骨架上填节）
- **US3 (Phase 5)**: 依赖 US2（尾随契约 C-14 需在 C-13 之后认领且同一文件）
- **US4 (Phase 6)**: 依赖 US3
- **US5 (Phase 7)**: 依赖 US4（全绿运行需要五节全部完成）
- **Polish (Phase 8)**: 依赖全部故事完成；T027 范围审计在 T025 镜像终态与 T026 registry 更新之后读取同一棵树

### User Story Dependencies

- US1 → US2 → US3 → US4（同一 owner 文档文件的顺序写链；绿点按条款序递增）
- US5 的机械载体在 Foundational 落地（红跑），其故事相位在 US4 后收口（全绿 + 边界审计）
- 各故事均可在其前置故事完成后独立按 Checkpoint 验证

### Parallel Opportunities

- Polish 内 T029 / T031 标 `[P]`：分别写 `naming-check.txt`、`notes/quickstart-run.md`，无共享写目标；T030 消费 T023 的失败名与 T025 的 `--check` 输出，显式依赖按 blockedBy 标注（`[blockedBy: T023,T025]`）
- US1 的 T005 / T006 / T007 串行：T005 在复验失败时可能写 `requirements.md`，T006 / T007 读取同一文件（write-conflict 风险），按序执行
- 其余行共享同一 owner 文档或 `verification.md` 写目标 → 串行（write-conflict 缺省）

### Within Each User Story

守卫已存在（Foundational）→ 作者该故事的 owner 文档节 → 经唯一入口运行对应测试函数 → 认领绿点 → 进入下一故事。

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3（三个 P1 故事的并集，同优先级且只有合在一起才构成独立可交付的完整纪律 owner 文档——只交 US1 的骨架或只交 US2 的台账都不构成「完整纪律」）。US4 与 US5 是两个 P2 增量。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（守卫 + 红跑，阻塞任何内容写作）
3. 完成 US1 + US2 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4（映射声明）与 US5（全绿 + 边界审计）
5. 完成 Polish（镜像终态 / 范围与计数读数 / quickstart 复跑 / 交接披露）

### Incremental Delivery

- US1：骨架 + 指针 + 镜像首次等价 → 可验证
- US2 / US3：逐节填充 `§ 1`–`§ 4`，每节由其守卫函数转绿
- US4：`§ 5` 映射声明，被点名文件零改动
- US5：全模块绿 + 断言边界审计
- Polish：范围闭合与落位交接读数

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；本文档的 `[P]` 行均只写各自证据文件
- `[green:]` 每条款恰认领一次（28 条款 / 28 认领），按契约内条款序递增；测试文件只有 T003 一个写者
- 绿点与 owner 文档内容的关系：测试函数先于内容存在（红跑），内容作者行是条款转绿的认领行
- 提交粒度：按相位逻辑组提交；不 push（派发约束）
- 既有失败基线以名字级集合差判定（FR-027），不以「全绿」作绝对判据
- 落位状态：本线交付「待落位原则草案」；`.specify/constitution.md` 零改动，落位归线后 `/speckit.constitution`
