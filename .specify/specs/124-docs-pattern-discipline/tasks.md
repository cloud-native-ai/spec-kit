# Tasks: Documentation Pattern Discipline（文档模式化与索引纪律）

**Requirement ID**: 124
**Requirement Key**: 124-docs-pattern-discipline
**Related Feature**: 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**Input**: Design documents from `.specify/specs/124-docs-pattern-discipline/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (5 files: 23 primary + 8 sub-clauses = 31 clause bodies), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `f5fafa6f8`（Expected Artifact Set standard：27 成员；Mirror Obligations 3 源行 + 1 no-mirror 行；Fact Impact Sweep 8 事实 / 1 affected = F8 `tests/contract/test_expression_compatibility.py`）

**Tests Mode**: ON — 宪法 Principle IV（Test-First & Contract-Driven Implementation）要求先写/先跑测试；本特性交付类属 Principle VII 的 NON-NEGOTIABLE「Template-only features」条款，故测试形态是**结构契约模块** `tests/contract/test_docs_pattern_discipline.py`（五面：链接 / 孤儿 / 声明 / Source 指针 / owner 地标），不是 unit/integration 测试。红先义务按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T005），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=2`；`effective=not_evaluated`；`effective_reason=dependency-edge`（本阶段生成链为单一串行依赖链：读设计文档 → 生成任务行 → 结构校验 → 三门与覆盖读数 → registry → 提交；无子代理派发，故无 dispatch/settle 区间）。

**Organization**: 任务按用户故事分组；每个故事按 doc-feature 形态推进：author-section（owner 页 / 命令模板 / 技能内容）→ mirror-parity（副本与镜像经既有生成器扇出并核对）→ guard-verify（守卫面转绿）→ refresh-verify（终态复采）。共享守卫模块在 Foundational 先红，其五面绿点在 US6 按面序认领。

## Definition of Done (DoD)

- DoD-1: R1/R2 规范正文唯一落位 `docs/concepts/documentation-model.md` 两个增量节；owner 页顶部补 Readers/Purpose 两行；既有六节字节级不变
- DoD-2: 命令模板与两技能只做指针与义务增补（既有章节序列 / baseline 恰五个编号条目 / 边界字面均保留）；四份 per-tool 副本与两份技能镜像只经既有生成器产生
- DoD-3: 守卫模块五面经唯一入口先红后绿；每面至少一反例判红；变更集文档相对冻结基线零新增
- DoD-4: 冻结基线（孤儿 / 无声明 / 既有 broken-link / 镜像失败对 / 测试失败名）编辑前具名采集于 `test-evidence/`；变更集 ⊆ 允许差异集 ①–⑩；`.specify/constitution.md` 零改动
- DoD-5: 两顶帽子零新增漂移（`regen-command-copies.py --check` 与 `sync-mirrors.py --check` 对基线比较）；PA7 兼容条目日期化修订且断言不变
- DoD-6: registry 同步（`.specify/features.md` 124 行 + 详情文件）与 `verification.md` 的 SC 证据读数齐备

**DoD Status**: pending

## Completion Gate

- GATE-1: 守卫模块经唯一入口全绿且失败名零新增 — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py` 退出码 0；同名次 `--names-out` 失败清单相对 implement 入口冻结基线（路径与冻结动作归 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs）`comm -13` 无新增名字
- GATE-2: 镜像义务逐字节一致 — check: `python3 scripts/python/regen-command-copies.py --check` 对 docs 副本零漂移；`python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` 失败对集合与编辑前基线逐对相同；两对镜像 `cmp` 退出码 0
- GATE-3: 无遗留任务行 — check: `grep -cE '^- \[[ >]\]' .specify/specs/124-docs-pattern-discipline/tasks.md` 输出 0
- GATE-4: `**Path**: final` 的成功判据在 `verification.md` 为 pass（SC-001 / SC-002 / SC-003），且 smoke 记录三字段齐备（`smoke_command=` 一条、`smoke_exit_code=0`、`smoke_evidence_path=` 指向存在且非空文件；条件集 owner 为 `shared/workflow/acceptance-hardening.md` § Gates）
- GATE-5: red-run 记录完备且有效 — check: 对 `.specify/specs/124-docs-pattern-discipline/verification.md` 逐块扫描 `## Red-run record — ` 标签行且五键各恰一次（`red_run_command` / `red_run_exit_code` / `red_run_failing_count` / `red_run_failing_names` / `red_run_evidence_path`），退出码非零、失败数为正整数、失败名条数等于失败数、证据路径存在且非空（awk 块扫描与有效性规则归 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary）

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（恰 1 条：F8）+ `### Expected Artifact Set` 的 27 成员 + C-20 的**证据落点类**（族类一行，analyze 修复，2026-12-11）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/plan.md` | verify | T001, T029 | plan 阶段已产出；基线读数与允许差异集由它派生 |
| 2 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/research.md` | verify | T002, T029 | M-03/M-05/M-06 为基线采集的交叉核对（M-04 的「直达」口径为 Phase 0 历史记录，不与 FR-013 闭包读数混用） |
| 3 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/data-model.md` | verify | T004 | V-01…V-12 对应守卫五面 |
| 4 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/quickstart.md` | verify | T031 | S-2 / S-4 复跑写 `notes/quickstart-run.md` |
| 5 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/contracts/input-and-verbatim.contract.md` | verify | T009 | C-01 / C-02 复验 |
| 6 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/contracts/pattern-discipline.contract.md` | verify | T007, T008, T010, T011 | C-03…C-11 绿点分区 |
| 7 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/contracts/navigation-index.contract.md` | verify | T012, T014, T016, T017 | C-12…C-16 绿点分区 |
| 8 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/contracts/wiring-and-scope.contract.md` | verify | T017, T018, T019, T029, T030 | C-17…C-21 绿点分区 |
| 9 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/contracts/guard-module.contract.md` | verify | T004, T005, T021, T022, T023, T024, T025, T026 | C-22 + C-22.1…C-22.5 + C-23 绿点分区 |
| 10 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/feature-ref.md` | verify | T004, T026 | 共享交付根与 FR→条款表驱动断言分布 |
| 11 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md` | produce | T002 | 冻结基线的记账载体（FR-023） |
| 12 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/verification.md` | produce | T005, T018, T026, T027, T029, T030, T033, T034 | red-run / smoke / 范围读数 / SC 证据 |
| 13 | expected-artifact | `.specify/specs/124-docs-pattern-discipline/requirements.md` | update | T009 | 仅当逐字复验失败时就地修复 Input（update 票）；否则只读 |
| 14 | expected-artifact | `docs/concepts/documentation-model.md` | produce | T006, T007, T008, T010, T012, T014, T016 | R1/R2 规范正文唯一落点 + 顶部声明 |
| 15 | expected-artifact | `templates/commands/docs.md` | produce | T017 | Outline 内 `###` 指针子节 + 索引义务 |
| 16 | expected-artifact | `.claude/commands/speckit.docs.md` | produce | T019 | per-tool 副本（再生成器产出） |
| 17 | expected-artifact | `.github/prompts/speckit.docs.prompt.md` | produce | T019 | per-tool 副本（再生成器产出） |
| 18 | expected-artifact | `.qoder/commands/speckit.docs.md` | produce | T019 | per-tool 副本（再生成器产出） |
| 19 | expected-artifact | `.opencode/command/speckit.docs.md` | produce | T019 | per-tool 副本（再生成器产出） |
| 20 | expected-artifact | `skills/external/create-docs/SKILL.md` | produce | T017 | 索引义务段落 + Reconcile Loop R2/R6 增量 |
| 21 | expected-artifact | `.specify/skills/create-docs/SKILL.md` | produce | T019 | 镜像（同步引擎产出） |
| 22 | expected-artifact | `skills/external/improve-docs/SKILL.md` | produce | T017 | 证据/验证步骤的 R1/R2 指针与声明检查 |
| 23 | expected-artifact | `.specify/skills/improve-docs/SKILL.md` | produce | T019 | 镜像（同步引擎产出） |
| 24 | expected-artifact | `tests/contract/test_docs_pattern_discipline.py` | produce | T004, T005, T021, T022, T023, T024, T025, T026 | pinned-test；五面先红后绿 |
| 25 | affected-pinned-test | `tests/contract/test_expression_compatibility.py` | execute re-pin | T020 | F8：既有 improve-docs 允许条目追加日期化修订句；断言与容忍不变 |
| 26 | expected-artifact | `.specify/features/124-docs-pattern-discipline.md` | update | T032 | 详情文件随实现事实同步 |
| 27 | expected-artifact | `.specify/features.md` | update | T032 | 索引 124 行随实现事实同步 |
| 28 | evidence-sink (class) | `.specify/specs/124-docs-pattern-discipline/test-evidence/` 子树、`.specify/specs/124-docs-pattern-discipline/notes/` 子树、spec 根 `coverage-baseline.txt`、本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述） | produce | T001, T003, T005, T011, T013, T015, T017, T018, T019, T020, T021–T026, T028, T030, T031, T033, T034（含各阶段驱动器证据） | C-20 的证据落点类：不属 EAS 成员，按族类纳入范围审计的包含判定（#28 不是 EAS 第 28 成员） |

- **Fact Impact Sweep**: F1–F7 全部 `coincidental`（类名后缀 / 其他领域同形词 / 门禁与夹具既有断言）；F8 `affected` → T020 execute re-pin。
- **Action 词表**: `produce` / `update` 按模板；`verify` 用于 plan 阶段（`f5fafa6f8`）已落盘、implement 只消费/复验的成员——本文档对模板动作词表的窄扩展，理由为成员集整体早于 tasks 阶段。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（括号形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest），故无 Environment Prerequisites 节。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线与条款覆盖基线就绪；三条 Setup 行读写互不相交（证据文件各异）。

- [X] T001 Write `.specify/specs/124-docs-pattern-discipline/test-evidence/pre-change-measurements.md`：编辑前复采两顶帽子基线（`python3 scripts/python/regen-command-copies.py --check`；`python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs`）与 owner 页 reader 面读数（`python3 scripts/python/doc-consistency-check.py --action verify --path docs/concepts/documentation-model.md --faces reader --format json`，只读），逐条记录命令、完整输出与 2026-12-11 日期；失败名基线的路径与冻结动作归 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs（指针，不重述）；implement 入口已按该 SKILL 冻结的失败名基线 MUST 以**名称级清单**转录到本文件 `## Failure-name baseline (transcript)` 段（转录件是带日期的记录，不是槽位名单文件的第二拼写——冻结时点与路径仍归框架 owner；analyze 回环 3 修复：闭合 FR-023 / SC-010 / DoD-4 的「记录于 `test-evidence/`」与框架落点之间的位置缺口），验证：文件存在且每条读数带命令输出与日期、失败名段为名称级清单且与框架冻结名单逐名一致（analyze 修复：基线落点从 `notes/` 改为 `test-evidence/`，与 C-21 / DoD-4 的 MUST 位置一致）（2026-12-11 执行读数：派发树上未发现入口预冻结的槽位文件；按 checkpoint 06「E2 baseline 在 pkg1」与派发口径，于首次编辑前经唯一入口补采一次（rc=1 / 243 名）——前提以同一严格度重指，槽位仍恰一次）
- [X] T002 Freeze `.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md`：在首次编辑文档空间前具名采集三段名称级清单 `[orphans]` / `[no-declaration]` / `[broken-links]`（每行一个仓库根相对路径，行首 `#` 为注释；判定口径按 requirements A-03 与 FR-013 的**索引链传递闭包谓词**；`research.md` M-03/M-05/M-06 可作交叉核对，**M-04 的「直达」口径读数为 Phase 0 历史记录**——与闭包读数不同面、不得混用，如需比对以 FR-013 谓词在采集时重算；`docs/concepts/documentation-model.md` 自身出现在无声明与孤儿清单内属预期，存量不收敛、不修复）— 承载 FR-023，验证：文件存在、三节标题齐备、每项可解析为仓库路径，且格式与 C-22.2 / C-22.3 的守卫读取一致
- [X] T003 Freeze 条款覆盖基线 `.specify/specs/124-docs-pattern-discipline/coverage-baseline.txt`：`python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/124-docs-pattern-discipline --freeze > .specify/specs/124-docs-pattern-discipline/coverage-baseline.txt`（只读引擎、语料排除本 spec），随后运行记账并把 claimed / clause-uncovered / FR-lane 读数写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/coverage-accounting.txt`，验证：freeze rc 0 且账目文件记录两组读数（claimed 为冻结时读数，非网关判据）

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫模块与其红跑是一切 owner 页内容编辑的阻塞前提（先红后绿；C-22 的五面反例在内容缺席时即红）。

**⚠️ CRITICAL**: 任何 owner 页内容编辑（T006 起）MUST NOT 先于 T005 的红跑发生。

- [X] T004 [blockedBy: T002] Author 结构守卫模块 `tests/contract/test_docs_pattern_discipline.py`：五个可机械面各至少一个反例——face 1 链接（断链夹具经既有 `skills/external/create-docs/scripts/docs-utils.py --action validate` 判 `broken-link` 红 + 受检文档相对链接全解析）、face 2 索引（孤儿夹具红——按 C-13 的传递闭包源集与孤儿谓词，含 A↔B 无起点循环；受检文档与冻结基线名称级集合差空，方向 `current − baseline`）、face 3 声明（无声明夹具经既有 `scripts/python/doc-consistency-check.py` reader 面判 `reader-declaration-missing` 红 + 受检文档零 finding）、face 4 Source 指针（缺指针近拷贝红 + 两路径形 token / 目录路径 / 不可解析路径红 + 正例绿 + **fenced code block 内同形行不计**；近拷贝判定复用既有 duplicate 面的 `DUPLICATE_FUZZY_MIN = 40` 语义）、face 5 owner 地标（R1 两问 / 恰四项边界 / 无 owner 句；R2 裁决句 / Map 角色句）；经 `tests/script_api.py::run_engine_in_process` 在进程内复用两个既有引擎、不复制其判据；受检文档按 PA3 取单一变更集 docs 文档 `docs/concepts/documentation-model.md`；`pytestmark = pytest.mark.contract`；CPython ≥3.8 标准库 only；MUST NOT 修改或削弱既有 docs 契约测试 — 承载 FR-020、FR-021，[green: contracts/guard-module.contract.md#C-22]，验证：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_docs_pattern_discipline.py` 收集成功（rc 0）
- [X] T005 [blockedBy: T002,T004] Red run 先于任何 owner 页内容编辑：在 R1/R2 节与声明均缺席的树上经唯一入口运行 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py`（只读；可选 `PYTHONDONTWRITEBYTECODE=1` 与 `-p no:cacheprovider` 抑制缓存写，不改变唯一入口前提），把命令、完整输出与退出状态一次性捕获到 `.specify/specs/124-docs-pattern-discipline/test-evidence/red-first-2026-12-11.txt`；逐条判读失败原因为结构缺失（owner 节 / 声明 / 地标缺席），MUST NOT 为导入、正则或夹具错误；按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 在 `.specify/specs/124-docs-pattern-discipline/verification.md` 写五键 `## Red-run record —` 块，并在 `.specify/specs/124-docs-pattern-discipline/notes/red-first-evidence.md` 记录同一运行（证据路径指向捕获文件）— 承载 FR-020

---

## Phase 3: User Story 1 - R1 判别规则与指针形态（可复算）(Priority: P1) — MVP 成员

**Goal**: R1 判别两问、允许/禁止形态与 `Source:` 指针文法在 owner 页成文且可复算；owner 页自身补 Readers/Purpose 两行。

**Independent Test**: R1 节地标可解析（两问恰两条、无 owner 句在场）；既有六节字节级不变；reader 面在 owner 页零 finding；逐字承载差为空。

- [X] T006 [US1] [blockedBy: T005] 在 `docs/concepts/documentation-model.md` 顶部（标题引文块之后、首个 `##` 节之前）补两行声明 `**Readers**:` 与 `**Reading scenario**:`（值非空，复用既有 reader 面窗口语义——窗口常量归引擎、按指针），既有六节字节级保持不变（M-12：`## Diagram Obligation for Readers` 节 ≤12 非空行、含 `arrive with` / `exempt` / `reported` 三点，不动即满足）— 承载 FR-021，验证：`python3 scripts/python/doc-consistency-check.py --action verify --path docs/concepts/documentation-model.md --faces reader --format json`（只读）零 finding，`git diff` 仅含新增两行声明（(α)(β) 插入点处的分节空行按 C-17 不计入，analyze 回环 3 修复）
- [X] T007 [US1] [blockedBy: T006] Author `docs/concepts/documentation-model.md` 追加节 `## R1 Content Discipline` 第一段：逐字标题行；**适用范围句**（取值陈述单元 + 单元粒度：表格→单元格 / 列表→列表项 / 散文→段落；模式论述不在判别范围）与**三行判定表**（S1 / S2 / S3 各一行，逐行按 requirements FR-004 的三态判定表落文——唯一表体，不复制到契约或任务）；逐字行 `1. **Owner question**` 与 `2. **Drift question**` 承载两问（owner 问三值：找到 / 不存在 / 无法判定，按 OSOT 次序；记录不是 owner）、逐字句 `An unowned concrete fact MUST NOT enter the documentation space.`、允许/禁止引用形态（路径 / 标识符 / 命令名 / 指向 owner 的链接句 / 带 [[STR-001]] 指针的派生投影 vs 会漂移的列表 / 值 / 计数 / 枚举正文）；MUST NOT 重列其他 owner 的枚举或值（自指，纯指针句；保留文件名指向宪法 X，六类目录 / notes 生命周期指向 create-docs baseline）— 承载 FR-003、FR-004、FR-005，[green: contracts/pattern-discipline.contract.md#C-03] [green: contracts/pattern-discipline.contract.md#C-04] [green: contracts/pattern-discipline.contract.md#C-05]
- [X] T008 [US1] [blockedBy: T007] Author R1 节内 Source 指针文法段（按 FR-005 的封闭文法）：单行（允许 `>` 引用前缀）字面量 `Source:`（大小写敏感）+ 单个空格 + 恰一个反引号包裹的仓库根相对路径 token（可选 `#anchor`）、路径形 token 恰一（自由说明可含标识符 / 命令名，禁第二路径形 token）、多 owner 多行、目标须为文件（目录路径违规）、投影完备性（每个 owner 至少一行）、放置规则（表格用表正前或正后紧邻一行、段落 / 枚举用同段末尾、表格列不允许）、解析义务（路径按仓库根解析存在；锚点完整性不宣称机械保证，归评审维度；投影新鲜度不在机械保证范围）；**文法示例与反例示范 MUST 置于 fenced code block（围栏内同形行不计，围栏外 Source 行即受检指针行）** — 承载 FR-005，[green: contracts/pattern-discipline.contract.md#C-05.1] [green: contracts/pattern-discipline.contract.md#C-05.2] [green: contracts/pattern-discipline.contract.md#C-05.3]
- [X] T009 [US1] [blockedBy: T008] Re-verify 本规格 `**Input**` 委托原文与 § 规则正文 R1/R2 逐字保真（复跑 requirements 阶段的逐行比对，差为空才通过；失败时就地修复 `.specify/specs/124-docs-pattern-discipline/requirements.md` 的两处承载——该成员的 update 票），读数追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/verbatim-check-implement.txt`；随后经唯一入口运行 guard face-4 的 Source 指针测试函数（只读），确认 R1 段可见后该面转绿 — 承载 FR-001、FR-002，[green: contracts/input-and-verbatim.contract.md#C-01] [green: contracts/input-and-verbatim.contract.md#C-02]

**Checkpoint**: US1 独立可验——R1 判定与指针文法成文，owner 页声明通过 reader 面。

---

## Phase 4: User Story 2 - R1 边界四例（封闭且可判定）(Priority: P1) — MVP 成员

**Goal**: 封闭四例边界 B1…B4 成文，豁免与主体集逐项可判定；R1 机械方向可运行。

**Independent Test**: R1 节边界条目恰四条（B1…B4 前缀）；owner 文档 / 带日期记录 / 测试钉值不在守卫主体集；face-4 测试函数可运行。

- [X] T010 [US2] [blockedBy: T009] Author R1 封闭四例边界（行首逐字 `- **B1 — Owner documents**:` / `- **B2 — Dated records**:` / `- **B3 — Test literal pins**:` / `- **B4 — Subject set**:`，恰四项、MUST NOT 增删；B2 条目 MUST 含 OSOT 限定句「记录被援引为现行权威时按真实 owner 判定，记录本身不是 owner」；B4 以正面主体集定义成文：`docs/` 文档空间以及 `/speckit.docs` 与 create-docs / improve-docs 的产出）— 承载 FR-007、FR-008、FR-009、FR-010、FR-011，[green: contracts/pattern-discipline.contract.md#C-06] [green: contracts/pattern-discipline.contract.md#C-07] [green: contracts/pattern-discipline.contract.md#C-08] [green: contracts/pattern-discipline.contract.md#C-09] [green: contracts/pattern-discipline.contract.md#C-10]
- [X] T011 [US2] [blockedBy: T010] 验证边界与 R1 机械方向：经唯一入口运行 `test_owner_landmarks_r1`（两问恰两条 / B1…B4 恰四项 / 无 owner 句）与 face-4 Source 指针测试函数（只读），并核对守卫主体集不含 owner 文档路径（B1 豁免）；运行输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/us2-guard-run.txt` — 承载 FR-006，[green: contracts/pattern-discipline.contract.md#C-11]

**Checkpoint**: US2 独立可验——四例边界封闭可判定，R1 机械方向在位。

---

## Phase 5: User Story 3 - R2 Readers/Purpose 声明与索引覆盖（无孤儿）(Priority: P1) — MVP 成员

**Goal**: R2 声明规则与索引可达规则成文；变更集文档声明零 finding、孤儿零新增。

**Independent Test**: R2 节声明两标记与无孤儿句可定位；face-2 / face-3 测试函数在变更集文档上转绿。

- [ ] T012 [US3] [blockedBy: T011] Author `docs/concepts/documentation-model.md` 追加节 `## R2 Navigation and Index Discipline` 的声明与可达性段：逐字标题行；Readers/Purpose 两标记（`**Readers**:` / `**Reading scenario**:`，在既有 reader 面非空行窗口内——窗口常量归引擎、按指针表述，**不重列数值**，不引入第三形式 / 等价扩展）；每份正式文档 MUST 可被**索引链传递闭包**到达（源集 = 根入口 `README.md` 与全部 `index.md`；孤儿谓词 = 正式文档 ∧ 不在 R；根入口与索引节点免到达性义务）、「根入口索引全部 `docs/`」按分层导航覆盖义务成文（非逐文件直链）、不允许孤儿、新增文档 MUST 在同一次变更中挂索引；notes 按既有 frontmatter / 生命周期治理（边界按 A-03 指针，不重列）— 承载 FR-012、FR-013，[green: contracts/navigation-index.contract.md#C-12] [green: contracts/navigation-index.contract.md#C-13]
- [ ] T013 [US3] [blockedBy: T012] 验证声明与索引面：经唯一入口运行 face-3 声明测试函数与 face-2 索引测试函数（只读）；确认 `docs/concepts/documentation-model.md` 与 `test-evidence/docs-pattern-baseline.md` 的孤儿 / 无声明名称级集合差为空（该文件在基线清单内属存量，零新增即通过）；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/us3-guard-run.txt` — 承载 FR-012、FR-013、FR-016

**Checkpoint**: US3 独立可验——声明与索引覆盖在变更集文档上零 finding、零新增。

---

## Phase 6: User Story 4 - R2 链接可解析与 reconcile 检出断链 (Priority: P1) — MVP 成员

**Goal**: 链接规则成文；断链反例经既有引擎判红、受检文档链接全解析。

**Independent Test**: face-1 测试函数转绿（夹具红 + 受检文档绿）。

- [ ] T014 [US4] [blockedBy: T013] Author R2 节内链接规则：跨文档引用 MUST 相对路径可解析、锚点 **MUST** 指向稳定标题（义务 MUST 与契约 C-14 同强度；锚点完整性验证归评审维度、不宣称机械保证，A-07）；引用断裂 MUST 在 `/speckit.docs` 的 reconcile 中被检出（机械最低面 = 既有 `docs-utils.py --action validate` 的 `broken-link`，锚点在检查中剥离）；修复沿用既有 `fix-links` / collateral repair，不引入第二套修复机制 — 承载 FR-014，[green: contracts/navigation-index.contract.md#C-14]
- [ ] T015 [US4] [blockedBy: T014] 验证链接面：经唯一入口运行 face-1 链接测试函数（只读；断链夹具经既有 validate 判 `broken-link` 红 + 受检文档相对链接全解析），输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/us4-guard-run.txt` — 承载 FR-014

**Checkpoint**: US4 独立可验——断链检出能力与受检文档链接解析同时成立。

---

## Phase 7: User Story 5 - R2 单一机器可读索引的 owner 裁决 (Priority: P2)

**Goal**: R2 节裁决句与 Map 角色句成文；reconcile 索引义务接线为增补；两顶帽子扇出并核对。

**Independent Test**: 裁决句逐字在场且按 § 度量口径 SC-006 计数对象计数 = 1；命令模板 / 两技能 diff 只含指针与义务；`regen --check` 与 `sync --check` 零新增漂移。

- [ ] T016 [US5] [blockedBy: T015] Author R2 节裁决句与角色句：逐字含 `The docs root index layer is the single machine-readable index.` 的裁决句（根入口 `README.md` 分层导航 + 各区域 `index.md`；**作者核对表，不落 owner 页正文**：裁决句组织时须体现所有权分层——索引面 owner = docs 根索引层唯一，R2 规则规范正文 owner = 本 owner 页 R2 节唯一，create-docs Desired-State Baseline 仅作「根入口 = README、覆盖全部 docs/」事实的指针目标，维护者 = `/speckit.docs` 的 reconcile 不是 owner；R2 节正文只落 C-15 强制的**一条裁决句与一条角色句**，分层说明 MUST NOT 写成第二、第三条独立句——SC-006 句子级计数 = 1）与逐字含 `The Documentation Map is not a second full index` 的角色句；MUST NOT 重列六类目录 / 保留文件名等他人枚举（自指，纯指针句；**保留文件名指向宪法 X**，六类目录 / notes 生命周期指向 create-docs baseline）— 承载 FR-015、FR-017，[green: contracts/navigation-index.contract.md#C-15]
- [ ] T017 [US5] [blockedBy: T016] Author 增补式接线（三文件，既有结构保留）：`templates/commands/docs.md` 仅在 `## Outline` 内新增 `###` 子节——R1/R2 owner 正文的「仓库路径 + 节锚点」指针与 reconcile 的索引维护 / 检查义务（MUST NOT 新增 `##` 顶章、MUST NOT 写 `R0 需求解析` 字样）；`skills/external/create-docs/SKILL.md` 在 Desired-State Baseline 加非编号索引义务段落（**义务指针**：duty 句 + owner 页路径锚点，非规范正文、不重述 R2 规则；MUST NOT 增第 6 个编号条目）并扩 Reconcile Loop R2/R6；`skills/external/improve-docs/SKILL.md` 在证据段与验证步骤加 R1/R2 指针与声明检查义务（单文档边界与 never-create/move 字面保留）；三处接线的定位记录（指针句与 reconcile 义务行的 `grep` 输出）写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/sc-005-wiring.txt`（SC-005 的具名证据生产者，analyze 修复）— 承载 FR-016、FR-018，[green: contracts/navigation-index.contract.md#C-16]
- [ ] T018 [US5] [blockedBy: T017] 验证单一 owner 落位与增补形态：按 SC-001 / SC-002 度量口径对「R1/R2 规范正文」做全仓检索并逐命中归类（允许例外集 (i)–(v)），计数 = 1 且落点唯一；**并执行 SC-006 的所有权声明计数检索**（按 requirements § 度量口径的 SC-006 计数对象：正面指派句、句子级、含描述式裁决句；反面角色句与根入口定义事实句不计；例外集同 (i)–(v)），计数 = 1；`git diff` 复核三处接线只含指针与义务增量（命令模板六章序列、create-docs baseline 恰五个编号条目、improve-docs 边界字面守恒）；读数写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/single-owner-readings.txt` 并摘录到 `verification.md`（SC-006 的具名证据生产者，analyze 修复）— 承载 FR-017、FR-018，[green: contracts/wiring-and-scope.contract.md#C-17] [green: contracts/wiring-and-scope.contract.md#C-18]
- [ ] T019 [US5] [blockedBy: T018] 两顶帽子执行：`python3 scripts/python/regen-command-copies.py`（再生成四份 docs per-tool 副本）与 `python3 scripts/python/sync-mirrors.py --write --only skills/external/create-docs --only skills/external/improve-docs`（生成两技能镜像）；随后 `python3 scripts/python/regen-command-copies.py --check` 复核零漂移、`python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` 失败对集合与 T001 冻结基线逐对相同；`cmp skills/external/create-docs/SKILL.md .specify/skills/create-docs/SKILL.md` 与 improve-docs 对逐字节一致；读数写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/two-hats.txt` — 承载 FR-019，[green: contracts/wiring-and-scope.contract.md#C-19]

**Checkpoint**: US5 独立可验——单一索引裁决与 reconcile 义务成文，副本与镜像零新增漂移。

---

## Phase 8: User Story 6 - 守卫、镜像与自指验收 (Priority: P2)

**Goal**: 守卫五面逐面转绿并收口全模块；PA7 兼容条目日期化修订；评审维度与人审清单移交。

**Independent Test**: 全模块经唯一入口通过；五面各自的反例判红可复跑；失败名相对基线零新增；评审维度记录在场。

- [ ] T020 [US6] [blockedBy: T019] PA7 execute re-pin：在 `tests/contract/test_expression_compatibility.py` 的 `ALLOWED_POST_BASELINE_CHANGES` 中，对 `skills/external/improve-docs/SKILL.md` 条目的理由串追加一条日期化修订句（2026-12-11 Feature 124：只加 R1/R2 指针，不改断言 / 标记 / 容忍），`markers` 与 `added_markers` 原样保留、断言零变更；随后经唯一入口运行该模块（只读）确认仍绿，输出写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/expression-compat.txt` — 承载 FR-022，验证：diff 仅含理由串追加，模块 rc 0
- [ ] T021 [US6] [blockedBy: T020] 经唯一入口运行 face-1 链接测试函数（node-id 选择：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py`（只读）），确认断链夹具判 `broken-link` 红、受检文档相对链接全解析；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt` — 承载 FR-020，[green: contracts/guard-module.contract.md#C-22.1]
- [ ] T022 [US6] [blockedBy: T021] 经唯一入口运行 face-2 索引测试函数（只读），确认孤儿夹具判红、受检文档与 `test-evidence/docs-pattern-baseline.md` 的名称级集合差为空；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt` — 承载 FR-020，[green: contracts/guard-module.contract.md#C-22.2]
- [ ] T023 [US6] [blockedBy: T022] 经唯一入口运行 face-3 声明测试函数（只读），确认无声明夹具判 `reader-declaration-missing`、受检文档零 finding；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt` — 承载 FR-020，[green: contracts/guard-module.contract.md#C-22.3]
- [ ] T024 [US6] [blockedBy: T023] 经唯一入口运行 face-4 Source 指针测试函数（只读），确认缺指针近拷贝 / 两路径字面 / **目录路径** / 不可解析路径四类反例判红、正例判绿、**围栏内同形行不计（围栏外 `Source:` 行受检）**；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt` — 承载 FR-020，[green: contracts/guard-module.contract.md#C-22.4]
- [ ] T025 [US6] [blockedBy: T024] 经唯一入口运行 face-5 owner 地标测试函数（只读），确认 R1 两问 / 恰四项边界 / 无 owner 句与 R2 裁决句 / Map 角色句全部可解析；输出追加到 `.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt` — 承载 FR-020，[green: contracts/guard-module.contract.md#C-22.5]
- [ ] T026 [US6] [blockedBy: T025] Full-module green run 与自指收口：在完整树上经唯一入口运行全模块，期望全部通过；完整输出与退出状态捕获到 `.specify/specs/124-docs-pattern-discipline/test-evidence/green-run.txt`；`verification.md` 写 smoke 三字段（`smoke_command=` 该命令、`smoke_exit_code=0`、`smoke_evidence_path=` 指向该文件）；同名次失败清单 `comm -13` 相对 implement 入口冻结基线为空（基线 owner 按指针）；孤儿 / 无声明集合差为空、变更集文档通过 R1/R2 检查 — 承载 FR-020、FR-021，[green: contracts/guard-module.contract.md#C-23]
- [ ] T027 [US6] [blockedBy: T026] Manual verification：按守卫契约 § 评审维度 逐项自查并记录——锚点完整性与稳定性、R1 语义判断（模式 vs 具体事实、混合表格逐单元）、**三态判定表的存在与三态归属（C-04，表体语义归 requirements FR-004）**、**投影新鲜度（C-05.3，评审与 reconcile 承担）**、Map 角色句之外的叙事一致性、冻结基线诚实性；MUST NOT 把评审维度宣称为已机械保证；记录写入 `verification.md` § Review dimensions — 承载 FR-020（非 pytest 面）

**Checkpoint**: US6 独立可验——五面全绿、自指成立、评审维度成文移交。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: 镜像终态复采、范围 / 相对判据读数、quickstart 复跑、registry 同步与 SC 证据收口。本相位不携带故事标签（校验规则）。

- [ ] T028 [P] [blockedBy: T019] Final 镜像复采（refresh-verify）：重跑 `python3 scripts/python/regen-command-copies.py --check`（零漂移）与 `python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs`（失败对集合与 T001 基线逐对相同）；`cmp` 两对镜像逐字节一致；对四份 per-tool docs 副本 grep 本线新增的指针子节句（副本含编辑的证据）；读数写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/mirror-parity-final.txt` — 承载 FR-019
- [ ] T029 [blockedBy: T020,T026,T028] 范围审计（读数而非测试断言）：按 requirements § Success Criteria 度量口径计算变更集（`git diff --name-only BASELINE..HEAD` ∪ 未跟踪文件），断言 **C-20 三合取**——① 变更集 ⊆ plan EAS ∪ 证据落点类（逐路径归类：EAS 成员 / 证据落点（本 spec 子树 `test-evidence/` 与 `notes/` 子树 + spec 根 `coverage-baseline.txt` + 本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述））/ 违规）；② EAS ∪ 证据落点类 ⊆ 允许差异集 ①–⑩；③ 变更集 ⊆ 允许差异集 ①–⑩；并断言 `.specify/constitution.md` 与范围外命令 / 技能不在变更集、零新增功能性脚本、集合内结构不变量逐项成立（含 ⑧ owner 页既有节 `git diff` 零删除 / 零修改）；逐文件归类写入 `verification.md` § Scope readings（analyze 修复：补 plan 级包含关系与证据落点类的验证）— 承载 FR-022，[green: contracts/wiring-and-scope.contract.md#C-20]
- [ ] T030 [blockedBy: T026,T028] 相对判据读数：记录镜像失败对集合（T001 编辑前基线 vs T028 终态）与测试失败名集合（T001 转录于 `test-evidence/` 的冻结基线 vs T026 绿跑）及其名称级 `comm -13` 比较，写入 `.specify/specs/124-docs-pattern-discipline/test-evidence/relative-criteria.txt` 并摘录到 `verification.md`；不以「全绿 / 绝对通过」作判据 — 承载 FR-023，[green: contracts/wiring-and-scope.contract.md#C-21]
- [ ] T031 [P] [blockedBy: T026] Quickstart 复跑：重执行 `.specify/specs/124-docs-pattern-discipline/quickstart.md` 的 S-2（守卫运行，期望 exit=0）与 S-4（冻结基线名称级差为空）场景，把真实命令输出与 teardown（无）写入 `.specify/specs/124-docs-pattern-discipline/notes/quickstart-run.md` — 承载 FR-020、FR-023
- [ ] T032 [blockedBy: T029,T030] 更新 registry 载体：`.specify/features/124-docs-pattern-discipline.md`（Status Tracking 增 implement 行、Key Changes、Last Updated）与 `.specify/features.md` 124 行（实现读数 + Last Updated；状态按 implement 完成度读数，不在本行预先翻转）
- [ ] T033 [blockedBy: T031,T032] `verification.md` 收口：为 SC-001…SC-010 **逐 SC 写一行**状态行与**具名证据指针**（十行齐备；`final` 路径：SC-001 / SC-002 / SC-003 必须 pass；`supporting` 路径按实测读数；具名生产者：SC-005 → `test-evidence/sc-005-wiring.txt` + face-2 输出，SC-006 → `test-evidence/single-owner-readings.txt` 的计数检索，SC-003 → 五面判红输出），并复核 SC-009 证据指针与 SC-008 变更集清单在场（analyze 修复：区间写法不构成逐 SC 证据）— 承载 FR-001…FR-023 的证据面
- [ ] T034 [blockedBy: T033] Completion Gate 终态复验：按本文件 § Completion Gate 逐条运行 GATE-1…GATE-5 的 check 命令并读取输出，把读数写入 `verification.md` § Completion Gate readings；任一未过即停并具名报告，MUST NOT 以任务行全勾代替门读数

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（三条行读写不相交，但按证据落点顺序执行）
- **Foundational (Phase 2)**: 依赖 Setup 的 T002（基线）与 T004；**阻塞所有 story 内容编辑**（T006 起 MUST NOT 先于 T005 红跑）
- **US1 (Phase 3)**: Foundational 之后；R1 节第一段与声明行是后续各节的宿主
- **US2 (Phase 4)**: 依赖 US1（同一 owner 页文件的顺序写链）
- **US3 (Phase 5)**: 依赖 US2（R2 节在 R1 节之后追加）
- **US4 (Phase 6)**: 依赖 US3（链接规则并入 R2 节）
- **US5 (Phase 7)**: 依赖 US4；接线与两顶帽子扇出
- **US6 (Phase 8)**: 依赖 US5（五面全绿需要全部内容与接线到位）
- **Polish (Phase 9)**: 依赖 US6 与 T019 的终态；T029 / T030 需要 T028 的终态读数

### User Story Dependencies

- US1 → US2 → US3 → US4 → US5（同一 owner 页文件的顺序写链；绿点按条款序递增）
- US6 的机械载体在 Foundational 落地（T004 / T005 红跑），其故事相位在 US5 后收口（逐面绿 + 全模块 + 评审维度）
- 各故事均可在其前置故事完成后独立按 Checkpoint 验证

### Parallel Opportunities

- T028（镜像终态复采，写 `test-evidence/mirror-parity-final.txt`）与 T031（quickstart 复跑，写 `notes/quickstart-run.md`）互不写同一文件，可并行
- 其余行共享同一 owner 页文件、`verification.md` 或生成器输入 → 串行（write-conflict 缺省）

### Within Each Story

守卫已存在（Foundational）→ author-section → mirror-parity（仅 US5 触达生成器）→ 经唯一入口运行该故事的测试函数 → 认领绿点 → 下一故事。

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3 + US4（四个 P1 故事的并集——R1 与 R2 两条纪律只有合在一起才构成委托要求的完整增量；单独任一条不构成「文档模式化与索引纪律」的独立交付）。US5 与 US6 是两个 P2 增量（单一索引裁决与守卫收口）。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（守卫 + 红跑，阻塞任何 owner 页内容编辑）
3. 完成 US1–US4 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US5（裁决 + 接线 + 两顶帽子）与 US6（五面绿 + 自指 + 评审维度）
5. 完成 Polish（镜像终态 / 范围与相对判据 / quickstart / registry / SC 证据）

### Incremental Delivery

- US1：R1 判定与指针文法 + owner 页声明 → 可验证
- US2：四例边界 → R1 完整
- US3 / US4：R2 声明、索引与链接规则 → R2 完整
- US5：单一索引裁决 + 命令 / 技能指针接线 + 副本 / 镜像扇出
- US6：五面守卫全绿 + 自指收口 + 评审维度移交
- Polish：范围闭合、基线比较与证据收口

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；本文档的 `[P]` 行仅写各自证据文件
- `[green:]` 每条款恰认领一次（31 条款 / 31 认领），按契约内条款序递增；守卫测试文件只有 T004 一个写者，T021–T026 只读运行
- 绿点与 owner 页内容的关系：守卫模块先于内容存在（T005 红跑），内容作者行是条款转绿的认领行；守卫模块的载体条款 C-22 由其作者行 T004 认领（analyze 修复：不再挂在红跑行 T005），逐面条款 C-22.1–5 由 T021–T025 认领，收口条款 C-23 由 T026 认领
- 提交粒度：按相位逻辑组提交；不 push（派发约束）
- 既有失败基线以名字级集合差判定（FR-023），不以「全绿」作绝对判据
- 锚点完整性与 R1 语义判断是评审维度（T027），MUST NOT 在 pytest 中宣称机械保证
