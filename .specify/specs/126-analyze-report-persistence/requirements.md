# Requirements Specification: Analyze Report Persistence（分析报告持久化）

**Requirement Branch**: `126-analyze-report-persistence`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: 框架维护者（`skills/internal/analyze-artifacts/**`、`templates/commands/analyze.md`、`skills/external/sdd-loop-driver/**`、`docs/reference/commands/analyze.md` 的修改者）、SDD 无人值守驱动者与评审者——需要判定 analyze 报告/ledger/digest 的持久化载体、稳定 finding ID 与跨轮次一致性、finding→locus+after-text digest、read-only 边界与分发接线时打开本规格
**Reading scenario**: 当需要决定 analyze 持久化规范落点与 owner、以何契约判定 report/ledger/digest 落盘与跨轮次一致、修复 coverage 命令接口不一致、以及裁定 segmented-run 全量基线回归边界时打开本规格，据 FR-001…FR-023 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程

用户在本轮已确认选择：启动 4 个并发 SDD（每条特性一条独立 SDD 线，跑完整 SDD 流程）。"

## Related Feature *(mandatory)*

**Feature ID**: 126
**Feature Name**: Analyze Report Persistence（分析报告持久化）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-10）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `002` Analyze Command | Completed | `/speckit.analyze` 命令与 analyze-artifacts 检测/验证/报告能力（含覆盖率核算程序接入） | 本线在既有分析能力之上**新增**报告/ledger/digest 的持久化载体与跨轮次契约，检测 passes、severity 推导与验证波方法仍归 `analyze-artifacts`（FR-015） | 不改绑 |
| `063` Review P1 Governance | Implemented | 覆盖核算接入 analyze 与 `coverage-baseline.txt` 冻结等治理切片 | 相邻消费方：本线只修正 analyze 面 coverage 命令参数的陈旧拼写（FR-016），不改覆盖算法与冻结义务 | 不改绑 |
| `105` Runtime Store Layout | Ready for Review | `.specify/` 顶层运行期 store 清册与布局 | 本线持久化落点在 per-feature spec 目录内，不新增运行期 store、不改 store 布局（FR-004、A-14） | 不改绑 |
| `114` Driver Stability Hardening | Ready for Review | 驱动流程稳定性义务与记录面 | 相邻消费方：driver 的 analyze 产物核验改为指向持久化产物（FR-017），不改驱动稳定性判定语义 | 不改绑 |
| `119` Driver Gate Batch | Ready for Review | 驱动门级义务与加法读数 | 相邻：本线只接线 analyze 门产物定位，不复用其规则正文 | 不改绑 |
| `124` Documentation Pattern Discipline | Ready for Review | 文档空间 R1/R2 内容与索引纪律 | `docs/reference/commands/analyze.md` 的同步更新遵守其指针规则；与本线正交 | 不改绑 |

裁定理由：无候选 Feature 以「analyze 报告/ledger 一等持久化 + stable IDs/dispositions + finding→locus+after-text digest」为范围；检索 `.specify/features/*.md` 中的 analyze report / ledger / digest 仅在若干历史评审叙事中顺带提及（非 owner）。本特性需要新增持久化载体契约与唯一 owner 文档、跨轮次与 digest 规则、analyze 面接线与确定性守卫，并同步框架源与分发投影。注册义务：`.specify/features.md` 的 `126` 行与 `.specify/features/126-analyze-report-persistence.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

## Overview

analyze 今天的产物只存在于巨大的阶段日志与会话正文里，缺少一等落盘载体与可复算的 finding 生命周期：

- `skills/internal/analyze-artifacts/SKILL.md` 引用 “findings JSONL”（lines 34、55）却没有承载文件，仓库中也没有脚本解析 `*findings*.jsonl`；`skills/internal/analyze-artifacts/references/validation-and-report.md` 写明 “Output a Markdown report. **No file writes.**”；`templates/commands/analyze.md` 把输出定义为 “one compact findings report, no artifact writes”；`skills/external/sdd-loop-driver/references/stage-prompts.md` 让 analyze 的 findings 报告正文仅输出于本次阶段日志。
- analyze → 修复 → 复检往返缺少每条 finding 的 locus（`file:line`）与 after-text 修复后核对摘要（digest）；7+ 条反馈记录了该缺口（简报 §2 原文）。
- 相关点的实测缺陷：analysis 面多处写 `account-clause-coverage.py --spec <spec-dir>`，而引擎只接受位置参数或 `--spec-dir`（`--spec` 触发 exit 2 `error: unrecognized option: --spec`）。
- 相关点边界：segmented-run 每阶段边界的全量基线回归与既有两槽位测试预算（`skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1）冲突，本线明确不采纳（FR-022）。

本特性把 analyze 的报告与 finding 记录变成 spec 目录下的**一等持久化制品**：人类可读报告 + 机器可读 JSONL ledger + 按 stable finding ID 关联的 locus/after-text digest；稳定 ID 与 dispositions 跨轮次一致（round 2 沿用上一轮 ID、不重复列旧 ID、C/H-only 轮残留行等）；持久化契约拥有唯一 owner 文档，其余面按指针引用；修正 coverage 命令接口不一致；driver 与框架源/镜像/init 分发同步接线；以确定性守卫把上述约束变成红/绿可判定的检查。analyze 对分析对象产物保持严格只读，只新增自己声明在 spec 目录内的写面。

明确不做：不新增守护进程/服务/`.specify/` 顶层运行期 store；不改既有检测 passes、severity 推导、验证波方法与同作者委派判据；不改测试预算 owner；不改既有 spec 目录（125 及更早）；不手改镜像或 per-tool 副本。

## 特性切片（逐字自派发简报 §2）

> 以下逐字承载派发简报 §2 的特性切片原文（含两条 backlog 原文与点名路径）。下文 Functional Requirements 是对该切片的可判定解读；解读不替代原文，两者冲突时以原文为准。

主题：**analyze 报告/发现的一等持久化与 finding digest**

backlog 行 379（improve-skills）原文：
> analyze report 无一等持久化(仅在阶段日志); `findings JSONL` 无载体; finding→locus+after-text digest 缺失(7+ entries) | `skills/internal/analyze-artifacts/SKILL.md`, `skills/internal/analyze-artifacts/references/validation-and-report.md`, `templates/commands/analyze.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`

backlog 行 388（speckit-requirements）原文：
> analyze report/ledger 一等持久化(stable IDs+dispositions); segmented-run 每阶段边界全量基线回归 | `skills/internal/analyze-artifacts/**`, `skills/external/sdd-loop-driver/**`

## 既有约束（按指针引用）

本节只指向既有约束的 owner，只声明「本线遵守」，不复述其规则正文。

- **宪法**：XIV One Source of Truth、XV User-Facing Comprehension、XVII Directory Governance、XX Efficient Test Execution、XXI Script Interface Contract（新增脚本时）、XXV Commission Fidelity——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 纪律**：`.specify/shared/guidelines/one-source-of-truth.md`（owner 选择次序、三类合法重复、分歧处理）。
- **analyze 方法 owner**：`skills/internal/analyze-artifacts/SKILL.md` 与其 `references/detection-and-severity.md`、`references/validation-and-report.md`（检测 passes、severity、验证波、报告版式）。
- **驱动与测试预算 owner**：`skills/external/sdd-loop-driver/references/stage-prompts.md`（阶段骨架、U4 产物核验、Wrap-up 记账例外）、`references/dispatch-recipes.md`（并发 analyze 波与确定性归并）、`references/efficiency-model.md`（两槽位测试预算、`targeted-set-v1`）。
- **确认门控与提交纪律**：`.specify/shared/guidelines/confirmation-gates.md`、`.specify/shared/workflow/artifact-commit-step.md`。
- **双落地与分发**：`scripts/python/sync-mirrors.py`（`skills/`、`shared/`、`templates/` 到 `.specify/` 镜像）、`scripts/python/regen-command-copies.py`（`templates/commands/` 到 per-tool 副本）、`specify init` 既有复制路径（`src/specify_cli/__init__.py` 的 `copy_local_templates`）。
- **写作与声明纪律**：`.specify/shared/guidelines/bilingual-expression.md`、`.specify/shared/guidelines/user-facing-comprehension.md`、`.specify/shared/guidelines/closed-set-claims.md`、`.specify/shared/definitions/pinning-definitions.md`。
- **测试执行唯一入口**：`scripts/bash/run-tests.sh`（派发/记录口径按 `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3）。
- **既有守卫不回退**：`tests/contract/test_clause_coverage.py`（含 `test_c5_analyze_skill_runs_the_accountant_as_a_fixed_read_only_step` 的 `--spec` 子串断言）、`tests/contract/test_closed_set_claims.py`、`tests/contract/test_expression_compatibility.py`、`tests/contract/test_mirror_parity_suite.py`、`tests/contract/test_decision_governance_contracts.py` 等既有相关守卫 MUST NOT 被削弱。

## 现状锚点（2026-12-16 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **analyze 面现状**：`skills/internal/analyze-artifacts/SKILL.md` 246 行——line 21 “strictly read-only on artifacts”、line 34 与 line 55 “findings JSONL” 措辞、line 110 `python3 .specify/scripts/python/account-clause-coverage.py --spec <spec-dir>`；`references/validation-and-report.md` 123 行——line 76 “Output a Markdown report. **No file writes.**”；`references/detection-and-severity.md` 173 行；`templates/commands/analyze.md` 87 行——line 50 只读声明、line 54 `account-clause-coverage.py --spec <spec-dir>`、line 55 输出“one compact findings report, no artifact writes”。
- **driver 面现状**：`skills/external/sdd-loop-driver/references/stage-prompts.md` 490 行——line 92 把 analyze 阶段产物定义为“findings 报告正文输出于本次阶段日志——只读命令不产新提交”；`references/dispatch-recipes.md` 423 行——line 199“产物 = findings 报告正文（只读命令，不产新提交）”。
- **镜像与副本**：`.specify/skills/internal/analyze-artifacts/SKILL.md` 与源 `diff -q` 一致；`.specify/skills/sdd-loop-driver/references/stage-prompts.md` 与源一致；per-tool analyze 命令副本 3 份在位（`.claude/commands/speckit.analyze.md`、`.qoder/commands/speckit.analyze.md`、`.opencode/command/speckit.analyze.md`）；生成器 `scripts/python/sync-mirrors.py` 与 `scripts/python/regen-command-copies.py` 在位。
- **coverage 引擎接口实测**：`python3 scripts/python/account-clause-coverage.py --spec .specify/specs/125-gitignore-discipline` → rc=2，stderr `error: unrecognized option: --spec`；同引擎 `--spec-dir .specify/specs/125-gitignore-discipline` → rc=0（脚本 643 行；argparse 声明 `[target]` 位置参数与 `--spec-dir`）。
- **既有 `--spec` 守卫断言**：`tests/contract/test_clause_coverage.py` line 1061–1078——`ANALYZE_SKILL` / `ANALYZE_CMD` 常量与 `test_c5_analyze_skill_runs_the_accountant_as_a_fixed_read_only_step` 对每条含 `account-clause-coverage.py` 的行断言 `"--spec" in line`（`--spec-dir` 同时满足该子串断言）且 `--freeze` 不出现。
- **无 findings JSONL 解析器**：全仓检索未见解析 `*findings*.jsonl` 的脚本（`skills/internal/analyze-artifacts/` 无落盘载体）；`docs/reference/commands/analyze.md` 86 行——line 74 “Strictly read-only — does not modify any files”。
- **注册表与规格现状**：`.specify/features.md` `**Total Features**: 120`、数据行 120 条（`^| NNN |`）；最新 spec 目录 `125-gitignore-discipline`；`126` 尚无 spec 目录/注册行（本阶段创建）。
- 以上读数记录于 `test-evidence/measurements-2026-12-16.txt`（可复算）。

## 边界：与既有特性与原则的关系（引用，不复述）

- **与 `002`（Analyze Command）**：`002` 拥有 analyze 的检测/验证/覆盖率核算能力；本线在其上增补持久化载体与 digest 契约（加法），不改检测方法本身（FR-015）。
- **与 `063`（Review P1 Governance）**：覆盖算法、`coverage-baseline.txt` 冻结与 analyze 内覆盖步骤的存在性归 `063`；本线只把命令参数形态修正为引擎接受的形式，并保持既有 `--spec` 子串断言为绿（FR-016）。
- **与 `105`（Runtime Store Layout）**：持久化文件落在 per-feature spec 目录内，不进入 `.specify/` 顶层 store 清册（FR-004、A-14）。
- **与 `086` / `114` / `119`（测试预算与驱动）**：两槽位预算、阶段骨架与门级义务仍归各自 owner；本线只改 analyze 门产物定位的指针与 driver 文案（FR-017），不修改预算规则；segmented-run 每阶段边界全量基线回归明确不采纳（FR-022）。
- **与 `124`（Documentation Pattern Discipline）**：`docs/reference/commands/analyze.md` 与 docs 层表述更新遵守其 R1/R2 指针纪律，不复制规则正文（FR-015、FR-019）。
- **与 XIV（OSOT）**：持久化契约只有一个 owner 文档；其他面按路径引用（FR-014）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - analyze 报告与 JSONL ledger 成为 spec 目录下的一等持久化制品 (Priority: P1)

框架维护者或 SDD 驱动者运行一次 analyze 后，能在被分析特性的 spec 目录下按确定性路径找到人类可读报告与机器可读 findings ledger（真实 JSONL 文件）；报告不再只存在于巨大的阶段日志里。零 finding 的一轮也留下显式结论文件；analyze 对分析对象产物保持只读，只写自己声明在 spec 目录内的 report/ledger/digest 与既有 Wrap-up 记账。

**Why this priority**: 这是委托的核心：没有真实落盘载体，“findings JSONL” 就是无载体的措辞，跨轮次、digest 与门禁输入都无从谈起。

**Independent Test**: 对 fixture spec 运行 analyze 流程后按路径约定定位报告/ledger；断言文件存在、JSONL 逐行可解析、零 finding fixture 也落盘显式结论；对比运行前后分析对象产物字节不变。

**Acceptance Scenarios**:

1. **Given** 一次有 finding 的 analyze 运行，**When** 运行结束，**Then** spec 目录下按确定性路径存在非空报告文件与可解析的 JSONL ledger，且集合与报告主表一致（承载：FR-002、FR-003）。
2. **Given** 一次零 finding 的 analyze 运行，**When** 运行结束，**Then** 报告与 ledger 仍存在并携带显式零 finding 结论与检测/抽样证据，而非以缺文件表达（承载：FR-005）。
3. **Given** analyze 运行前后的分析对象产物（requirements/plan/tasks/checklists/registry/constitution），**When** 比对字节，**Then** 全部未变；新增/更新仅限声明的 report/ledger/digest 路径（承载：FR-004）。
4. **Given** 规范面中保留 “findings JSONL” 措辞的位置，**When** 解析该措辞，**Then** 它指向磁盘上的真实 ledger 文件，MUST NOT 指向不存在的载体（承载：FR-003）。

---

### User Story 2 - stable finding IDs、dispositions 与跨轮次一致 (Priority: P1)

复检轮次 (round 2+) 读取上一轮持久化 ledger，沿用同一 finding 的 ID（不重新编号、不把旧 finding 当 New 列出），为新 finding 分配新 ID；每条 finding 携带封闭 disposition 与理由；C/H-only 轮把上一轮所有 open 的 MEDIUM/LOW finding 作为 residue row 列出；Resolved / New / Carried over 的 rerun delta 可由前后持久化记录确定性派生；每轮记录不被销毁。

**Why this priority**: 委托原文点名 “stable IDs+dispositions” 与跨轮次规则一致；没有 ID 稳定性，rerun delta 与门禁判定（“已处置”）都无法复算。

**Independent Test**: 用两轮 fixture 运行：第一轮 ledger 含若干 finding；第二轮复检部分修复、部分残留、加入新 finding；断言 ID 沿用/新分配规则、残留行集合等于上一轮 open M/L、delta 分类可由 ledger 派生，上一轮记录仍可检索。

**Acceptance Scenarios**:

1. **Given** round 1 ledger 含 finding `H-01`（open），**When** round 2 复检该 finding 仍存在，**Then** round 2 沿用 `H-01`（不铸造新 ID，不作为 New 列出）（承载：FR-006、FR-009）。
2. **Given** round 2 发现一个新问题，**When** 写入 ledger，**Then** 它获得一个符合类别首字母前缀且未被占用的新 ID（承载：FR-006、FR-009）。
3. **Given** C/H-only 的 round 2 且 round 1 有 open 的 MEDIUM/LOW finding，**When** round 2 落盘 ledger，**Then** 每条上一轮 open M/L finding 都以 residue row 出现（status + disposition + 理由）；缺一即该轮不得读作关闭门禁（承载：FR-008）。
4. **Given** 两轮落盘后，**When** 运行确定性派生，**Then** Resolved / New / Carried over 与 ledger 的 ID 差和 disposition 一致；无 `fixed` + digest 证据的 finding 不计入 Resolved（承载：FR-009、FR-013）。
5. **Given** 第二轮运行结束，**When** 检索第一轮报告与记录，**Then** 它们仍按路径/轮次可检索且未被覆盖（承载：FR-010）。

---

### User Story 3 - finding→locus+after-text digest 与确定性核对 (Priority: P1)

每条 finding 携带可解析的 locus（`path:line`）与（修复后的）after-text 核对摘要，按同一 stable finding ID 持久化在 spec 目录内；对声明 `fixed` 的 finding，确定性检查器对照当前文件复算 locus 文本与 after-text：一致通过、行漂移或文本变化判 stale 并报告、缺 digest 不算关闭。

**Why this priority**: 7+ 条反馈记录了 analyze → 修复 → 复检往返缺少 locus 与修复后摘要；这是让复检可机械核对的关键。

**Independent Test**: 构造 finding + locus + after-text 的 match/mismatch/stale 三态 fixture，运行确定性检查器；断言判决正确且缺 digest 的 `fixed` 不通过。

**Acceptance Scenarios**:

1. **Given** 一条 finding 记录，**When** 解析 locations，**Then** 每个位置形如 `path:line` 且可定位到被分析产物中的一行/区间（承载：FR-011）。
2. **Given** 一条声称 `fixed` 的 finding 且 digest 的 after-text 与当前 locus 文本一致，**When** 运行确定性检查，**Then** 判通过（match）（承载：FR-012、FR-013）。
3. **Given** 一条声称 `fixed` 的 finding，但文件缺失、行号漂移或该行文本已不同，**When** 运行确定性检查，**Then** 判 stale 并报告，不计为 fixed（承载：FR-013）。
4. **Given** 一条 `fixed` 声明但没有对应 digest 条目，**When** 判定关闭状态，**Then** 不构成关闭证据（承载：FR-013）。

---

### User Story 4 - OSOT：持久化契约的唯一 owner 文档与指针接线 (Priority: P2)

report/ledger/digest 的完整规范正文（路径约定、最小字段 schema、ID 规则、disposition 词表与残留规则、跨轮次规则、digest 契约、只读例外）只有一处定义点；analyze 技能、命令模板、driver 文案与 docs 页按路径/锚点指针引用，不复述规则表；既有 owner 的 scope 不被改写。

**Why this priority**: OSOT / pointer-not-copy 是本仓硬纪律；两处写规则表必然漂移。

**Independent Test**: 检索规则正文定义点计数 = 1；检查各消费面只含路径指针；既有 owner 页仅指针加法且既有守卫不回退。

**Acceptance Scenarios**:

1. **Given** 持久化契约的完整规则正文，**When** 全仓检索定义点，**Then** 恰有一处 owner 文档/声明（计数 = 1），其他面只含摘要 + 路径指针（承载：FR-014）。
2. **Given** 既有 owner 页（analyze 方法、driver 预算/阶段、`shared/workflow/` 既有流程页），**When** 对比变更，**Then** 既有 scope 与正文保留，仅允许指针加法与守卫钉值同步（承载：FR-015）。
3. **Given** 只读例外（获准写面），**When** 检查定义位置，**Then** 它由 owner 文档单一定义，技能与模板按指针引用（承载：FR-004、FR-014）。

---

### User Story 5 - 相关点修复：coverage 命令接口不一致（`--spec` → exit 2）(Priority: P2)

analyze 面（技能源/镜像/命令模板/per-tool 副本）记录的覆盖核算命令改为引擎实际接受的参数形态（`--spec-dir` 或位置参数，以引擎 argparse/`--help` 为唯一事实源）；陈旧 `--spec <spec-dir>` 拼写从 analyze 面清除；确定性守卫检查记录的参数形态可被引擎解析（非 exit 2 参数错误）。

**Why this priority**: 这是被多次记录的已复现实测缺陷；修复小、可判定，且直接影响 analyze 覆盖步骤能否按文档执行。

**Independent Test**: 执行/解析 analyze 面记录的命令形态，断言不因参数错误 exit 2；全仓检索 `account-clause-coverage.py --spec` 在 analyze 源面计数 = 0；既有 `test_clause_coverage.py` 的 `--spec` 子串断言保持绿。

**Acceptance Scenarios**:

1. **Given** 当前 SKILL.md line 110 与模板 line 54 的 `account-clause-coverage.py --spec <spec-dir>`，**When** 以真实引擎执行，**Then** 判为缺陷（exit 2 `error: unrecognized option: --spec`）（承载：FR-016）。
2. **Given** 修正后的命令文本（默认 `--spec-dir <spec-dir>`，满足既有 `--spec` 子串断言），**When** 引擎解析/运行，**Then** 不出现参数错误（非 exit 2）（承载：FR-016）。
3. **Given** 全仓 analyze 源面与镜像，**When** 检索陈旧的 `--spec <spec-dir>` 形态，**Then** 计数 = 0 且守卫通过（承载：FR-016、FR-020）。

---

### User Story 6 - 自托管双身份：框架源、分发投影与 driver 接线 (Priority: P2)

改动落在框架源（skills/internal、skills/external、templates/commands、shared、docs）并经既有生成器投影到 `.specify/` 镜像与 per-tool 副本；`specify init` 既有复制路径把改动带到下游项目；driver 的 analyze 产物核验与门说明改为指向 spec 目录下的持久化报告/ledger（不再 log-only）；本仓 live 副本与源一致。

**Why this priority**: 本仓是 self-hosting 双身份项目；只改本仓 `.specify/` 副本不会到达下游，只改模板不会让本仓 live 生效。

**Independent Test**: 运行 `sync-mirrors.py --check` 与 `regen-command-copies.py --check` 无新增漂移；fresh init fixture/断言收到更新的技能/模板/owner 文档；driver 文案定位命中持久化产物路径约定。

**Acceptance Scenarios**:

1. **Given** 框架源修改，**When** 运行既有生成器检查，**Then** 触碰镜像与 per-tool 副本 byte-identical、无新增漂移（承载：FR-018、FR-019）。
2. **Given** 下游项目初始化，**When** 运行 `specify init` 复制路径，**Then** 项目收到更新后的 analyze 技能/命令模板/owner 文档（经既有 templates/skills/shared 复制）（承载：FR-018）。
3. **Given** driver 的 `stage-prompts.md` 中 analyze 产物核验与 `dispatch-recipes.md` 的 analyze 门说明，**When** 阅读文案，**Then** 它们按指针定位 spec 目录下的持久化报告/ledger，而非要求从阶段日志唯一取证（承载：FR-017）。
4. **Given** 本仓 live 副本与 `docs/reference/commands/analyze.md`，**When** 收尾核对，**Then** live 与源一致，docs 的只读表述与 owner 规则对齐（承载：FR-019）。

---

### User Story 7 - 相关点边界裁定：segmented-run 每阶段边界全量基线回归（明确不采纳）(Priority: P3)

维护者需要知道反馈中 “segmented-run 每阶段边界全量基线回归” 的处置：本特性明确不采纳，全量测试槽位的时点与顺序由既有两槽位测试预算 owner（`efficiency-model.md` §2.1）拥有，本特性不修改该 owner；如需采纳须走另一条修改该 owner 的变更。

**Why this priority**: 该相关点与既有预算规则直接冲突；显式边界避免需求范围失控或与测试预算 owner 打架。

**Independent Test**: 检查本特性变更集不触及效率模型的预算规则；评审记录与需求文本显式记载该边界与理由。

**Acceptance Scenarios**:

1. **Given** 本节与 FR-022，**When** 核对本特性范围，**Then** segmented-run 每阶段边界全量基线回归不在交付范围内，理由指向 `efficiency-model.md` §2.1（承载：FR-022）。
2. **Given** 本特性变更集，**When** 与既有测试预算 owner 的规则比较，**Then** 未修改两槽位预算规则与阶段运行程序（承载：FR-022）。

---

### Edge Cases

- **既有 spec 无历史 ledger**：第一次运行没有上一轮 ledger 时按 round 1 建立；有 ledger 但格式损坏时显式报错并保留原文件，不静默覆盖。
- **多轮/并发 analyze 波**：并发 Worker 的 findings 按既有确定性归并规则（读域次序、finding id 字典序、先声明先得破平）归并为单一 ledger；归并前不得依赖返回时刻。
- **同一 finding 跨轮 ID 冲突**：两个不同问题试图复用同一 ID 时判为校验失败（dup-id），绝不覆盖旧行。
- **finding 被证实不存在（误报）**：以 `rejected` + 理由记入 ledger（保留历史），不得悄悄删除旧 ID 以制造 “Resolved”。
- **locus 行号漂移**：修复改了行数导致 locus 不再指向原文时，digest 核对判 stale 并报告，须重新定位并更新 digest 后才能声称 fixed。
- **文本相同内容却换了对象**：digest 至少绑定 locus 与 after-text（或文本摘要），文件缺失或不匹配一律 stale。
- **零 finding 与未运行**：零 finding 必须落盘显式结论与检测/抽样证据；“没跑 analyze” 不得被当作零 finding。
- **只读验证波与持久化写盘先后**：验证波的 `git status --porcelain` 只读证明若在落盘之后执行会被合法写面污染；契约须规定落盘时机或声明豁免路径，不削弱只读保证（FR-004、A-07）。
- **write 面越界**：除声明的 report/ledger/digest 与 Wrap-up 记账外，analyze 不写任何文件；写其他路径（包括分析对象产物）即违规。
- **旧文档/计数声称**：规范正文中的计数/路径实测标注日期；`docs/reference/commands/analyze.md` 的 “不修改任何文件” 与持久化事实冲突时同步对齐。
- **`--spec` 修正与既有守卫**：改用 `--spec-dir` 保留既有 `test_clause_coverage.py` 的 `--spec` 子串断言；若改用纯位置参数则须同趟更新该守卫钉值（不削弱）。
- **downstream 无 `.specify/skills/internal/` 结构**：技能在 `skills/internal/` 嵌套层，经 `sync-mirrors.py` / init 复制；不复制到错误层级。
- **未跟踪/未提交的持久化文件被误当脏文件**：报告/ledger/digest 位于 spec 目录内属声明产物；提交与保留按既有提交步骤与阶段约定处理，不在本线改提交纪律。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与特性切片（US1–US7 共同基础）

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的用户授权原文（两段原样，不增删改、不翻译、不概括）；`## 特性切片（逐字自派发简报 §2）` 一节 MUST 逐字承载简报 §2 特性切片原文（含两条 backlog 原文与点名路径）。任何转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：与简报逐字符比对差为空，证据记入 `test-evidence/verbatim-check.txt`（SC-010）。

#### 一等持久化载体（US1）

- **FR-002**: analyze MUST 把 findings 报告持久化为 `<spec-dir>` 下的一等文件，按确定性路径约定可被人类与确定性工具定位，MUST NOT 只停留在阶段日志或对话正文中；analyze 阶段的产物判定 MUST 以该持久化报告/ledger 为对象（阶段日志副本可保留为补充）。路径约定与其单一定义点归 FR-014 的 owner 文档；具体目录名与文件命名由 plan 定稿。**可复算判据**：一次 analyze 运行后文件存在且非空、可按路径约定找到（SC-001）。
- **FR-003**: analyze MUST 把结构化 finding 记录持久化为机器可读 ledger 真实文件（JSON Lines，JSONL），位于 `<spec-dir>` 下；规范面保留的 “findings JSONL” 措辞 MUST 解析到该真实落盘文件，MUST NOT 指向不存在的载体。ledger 是 finding ID、severity、locus、disposition 与轮次来源的机器可读来源；报告主表与 ledger 记录集合 MUST 一致。**可复算判据**：ledger 文件存在、逐行可解析为 JSON、集合与报告主表一致（SC-001）。
- **FR-004**: analyze 对分析对象产物（requirements、plan、tasks、checklists、feature registry、`constitution.md`）MUST 保持严格只读（不改写、不删除）；获准写面仅限：本特性声明的 report/ledger/digest 文件（位于 `<spec-dir>` 内）与既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）。既有 validation wave 的只读证明（`git status --porcelain` 未变化）MUST 与获准写面相容（例如在验证波之后才落盘，或在证明中排除已声明的 report/ledger/digest 路径），MUST NOT 以削弱只读保证为代价。本特性 MUST NOT 新增守护进程、常驻服务或 `.specify/` 顶层运行期 store（不改 `runtime-store-layout`）。**可复算判据**：运行前后分析对象产物字节不变，仅声明路径新增/更新（SC-004）。
- **FR-005**: 零 finding 裁定 MUST 同样持久化：当检测通过零条 finding 时，报告与 ledger 文件 MUST 存在并携带显式零 finding 结论（运行了哪些检测 pass、抽样/证据范围），MUST NOT 以缺文件表达零发现。**可复算判据**：零 finding fixture 运行后文件存在且可解析出显式零结论（SC-001）。

#### stable finding IDs、dispositions 与跨轮次一致（US2）

- **FR-006**: ledger 中每条 finding MUST 携带稳定 ID，遵守既有规则——以类别首字母为前缀（如 `C-01`、`H-02`），不带 scope 字母前缀或 scope 编号；同一 ledger 内 ID 唯一；一旦分配给某 finding，MUST NOT 复用给另一 finding。**可复算判据**：ledger 校验器验证前缀形态、唯一性与不复用（SC-002）。
- **FR-007**: 每条 finding 行 MUST 至少记录 id、category、severity（`CRITICAL`/`HIGH`/`MEDIUM`/`LOW` 封闭集）、claim/summary、locations（至少一处，形态见 FR-011）与 evidence 指针；经独立验证的 CRITICAL/HIGH MUST 保留验证结论与证据边界（confirm/downgrade/reject 及依据）。字段完整形态归 FR-014 的 owner 文档。**可复算判据**：ledger 校验器对最小必填字段逐条检查（SC-001）。
- **FR-008**: 每条 finding 行 MUST 携带 disposition，取值来自封闭词表（默认 `open` / `fixed` / `deferred` / `rejected`，最终词表由 owner 文档声明）；`deferred` 与 `rejected` MUST 带理由；C/H-only 的 round 2 MUST 把上一轮所有 open 的 MEDIUM/LOW finding 作为 residue row 列入 ledger（带 status、disposition 与理由），否则该轮 MUST NOT 被读作关闭门禁；notes 文件的散文残留不构成门禁输入。**可复算判据**：校验器判定残留行集合与上一轮 open M/L 集合相等（SC-002）。
- **FR-009**: 第 N+1 轮 MUST 读取已持久化的上一轮 ledger（MUST NOT 依赖会话上下文记忆）；对同一 finding MUST 沿用上一轮 ID（carried over，不铸造新 ID），MUST NOT 把上一轮已知 finding 重新编号或作为 New 列出，MUST NOT 把同一 ID 分配给不同 finding；Resolved / New / Carried over 的 rerun delta MUST 能由前后持久化记录确定性派生；只有带 `fixed` disposition 且带 digest 证据（FR-013）的 finding 才可计入 Resolved。**可复算判据**：两轮 fixture 的 ID 集合差与 disposition 派生通过（SC-002）。
- **FR-010**: 每次 analyze 轮次 MUST 在持久化载体中记录轮次标识与范围（轮次号、轮次输入/时间戳或等价标识），且新一轮 MUST NOT 销毁或覆盖上一轮的可检索记录（按轮文件保留或累计文件保留逐轮记录皆可）；增量复检轮 MUST 按既有协议把 round record 字段（touched-loci 集、reused domains 的 path+hash、逐 carried finding 的 disposition 与理由）持久化到同一载体，MUST NOT 只写在对话里。**可复算判据**：两轮运行后上一轮报告/记录仍可按路径/轮次检索（SC-002）。

#### finding→locus+after-text digest（US3）

- **FR-011**: 每条 finding 的每个位置 MUST 以 `path:line`（仓库相对路径 + 行号，或等价的可解析行级定位）记录，指向被分析产物文本中可核对的一行/区间；locus MUST 可被确定性工具解析并与当前文件内容对照。**可复算判据**：位置格式解析器与行存在性校验通过（SC-003）。
- **FR-012**: 系统 MUST 持久化一份按 stable finding ID 键入的 digest，位于 `<spec-dir>` 下的声明载体；每条 digest 项 MUST 记录该 finding 的 locus 与 after-text（修复后核对摘要：locus 处的修复后文本原文，或由确定性程序复算的文本摘要/哈希加可读摘录）；digest 与 ledger 使用同一 ID 空间，不另立第二套 ID；修复后证据 MUST 随 ledger 一同可查，MUST NOT 只存在于报告叙述或对话中。**可复算判据**：digest 文件存在、按 ID 关联、包含 locus 与 after-text（SC-003）。
- **FR-013**: 对声明 `fixed` 的 finding，digest MUST 可被确定性检查器对照当前文件复算——locus 文本与 after-text/摘要一致方为通过；locus 失效（文件缺失、行号漂移、文本已不同）MUST 被判 stale 并报告，MUST NOT 计为 fixed，也 MUST NOT 直接关闭门禁；无 digest 条目的 `fixed` 声明不构成关闭证据。判决 MUST 由程序给出（MUST NOT 由模型主观判定）。**可复算判据**：match/mismatch/stale 三态 fixture 判定正确（SC-003）。

#### OSOT 单一 owner 与既有边界（US4）

- **FR-014**: report/ledger/digest 的完整规范正文（路径约定、ledger 字段与最小记录 schema、stable ID 规则、disposition 词表与残留规则、跨轮次规则、after-text digest 契约、只读例外）MUST 拥有恰一个权威 owner 文档或声明；其他面（`skills/internal/analyze-artifacts/SKILL.md`、其 `references/`、`templates/commands/analyze.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`references/dispatch-recipes.md`、`docs/reference/commands/analyze.md`）MUST 以路径/锚点引用该 owner，MUST NOT 复述规则表、词表或字段枚举。owner 落点默认见 A-02，由 plan 定稿，但全仓定义点计数 MUST = 1。**可复算判据**：定义点检索计数 = 1，指针可解析（SC-005）。
- **FR-015**: 既有 owner 边界 MUST 保留：`skills/internal/analyze-artifacts/` 继续拥有检测 passes、severity 推导、验证波方法与报告版式；`dispatch-recipes.md` / `efficiency-model.md` 继续拥有并发波、确定性归并与测试预算；`shared/definitions/` 既有定义页与 `shared/workflow/` 既有流程页的既有正文不被改写；需要交叉引用时只允许指针加法（与守卫钉值同步更新）。**可复算判据**：既有守卫不回退、既有 owner 页仅指针加法（SC-005）。

#### 相关点修复：coverage 命令接口（US5）

- **FR-016**: analyze 各规范面中的覆盖核算命令 MUST 使用 `scripts/python/account-clause-coverage.py` 实际接受的参数形态（位置参数或 `--spec-dir`，以引擎 `--help`/argparse 为唯一接口事实源）；已复现的 `--spec <spec-dir>` 形态（引擎 exit 2 `error: unrecognized option: --spec`）MUST 从所有 analyze 面（`skills/internal/analyze-artifacts/SKILL.md`、其镜像、`templates/commands/analyze.md` 及其 per-tool 副本）移除；默认采用 `--spec-dir <spec-dir>`（同时满足既有 `test_clause_coverage.py` 的 `--spec` 子串断言；若改用纯位置参数须同趟更新该守卫钉值且不削弱断言）。确定性守卫 MUST 校核记录的命令参数形态可被引擎解析（非 exit 2 参数错误）。**可复算判据**：命令执行/参数解析检查通过且陈旧形态在 analyze 源面计数 = 0（SC-006）。

#### 驱动接线与框架分发（US6）

- **FR-017**: `skills/external/sdd-loop-driver/references/stage-prompts.md` 的 analyze 阶段产物核验与 `references/dispatch-recipes.md` 的 analyze 门说明 MUST 改为指向 `<spec-dir>` 下的持久化报告/ledger（按 FR-014 owner 的路径指针），阶段日志可保留为补充而不再是唯一产物；同时保持 analyze 对分析对象产物只读（不要求 analyze 修改分析对象产物），并说明获准写面（FR-004）。驱动文案 MUST NOT 复述 ledger schema。**可复算判据**：driver 文案定位命中持久化产物路径约定且无 log-only 唯一产物措辞（SC-007）。
- **FR-018**: 对下游项目生效的改动 MUST 落框架源——`skills/internal/analyze-artifacts/**`、`skills/external/sdd-loop-driver/**`、`templates/commands/analyze.md`（经既有 `scripts/python/regen-command-copies.py` 生成 per-tool 副本）、`shared/` 下的新 owner（经 `scripts/python/sync-mirrors.py` 投影到 `.specify/shared/` 对应镜像）、以及需更新的 `docs/reference/commands/analyze.md`；运行时镜像与 per-tool 副本 MUST 由既有生成器产生（byte-identical），MUST NOT 手改；`specify init` 既有复制路径（templates / skills / shared）负责把改动带给下游项目。**可复算判据**：生成器检查无新增漂移 + fresh init 产物断言（SC-007）。
- **FR-019**: 本仓 live 副本（`.specify/skills/internal/analyze-artifacts/**`、`.specify/skills/sdd-loop-driver/**`、`.specify/shared/` 下对应镜像与 per-tool 命令副本）在收尾时 MUST 与框架源经生成器同步且一致；`docs/reference/commands/analyze.md` 的 “Strictly read-only — does not modify any files” 等与持久化相冲突的表述 MUST 与 owner 规则对齐（只读于分析对象产物 + 声明写面指针）；既有 spec 目录（125 及更早）不被改写。**可复算判据**：镜像 parity 检查 rc 0 且文档表述与 owner 一致（SC-007、SC-010）。

#### 确定性守卫与范围边界（US7）

- **FR-020**: MUST 新增确定性、无网络、经唯一测试入口 `scripts/bash/run-tests.sh` 运行的 pytest 守卫，至少覆盖红/绿用例：(a) 报告与 JSONL ledger 真实落盘且最小必填字段可解析；(b) 两轮 fixture 中 carried finding 沿用同一 ID、不重复列旧 ID、新 finding 获新 ID，C/H-only 轮补齐残留行；(c) digest locus `path:line` 与 after-text 匹配通过、行漂移/文本变化判 stale、缺 digest 不算 fixed；(d) coverage 命令参数形态被引擎接受（非 exit 2 参数错误）且陈旧 `--spec` 形态在 analyze 源面计数 = 0；(e) owner 单一定义点计数 = 1 且指针可解析（及镜像/分发 parity 或生成器检查）。既有守卫断言 MUST NOT 被削弱。**可复算判据**：守卫逐项红/绿通过（SC-008）。
- **FR-021**: MUST 提供一个确定性检查入口（脚本或等价可执行载体，接口与落点由 plan 裁定）对持久化 ledger/digest 做机械校验——JSONL 可解析、ID 形态与唯一性、disposition 封闭集与必需理由、残留行集合完整、digest locus 与 after-text 一致/过期判定；结果由程序退出码/结构化输出给出，供 analyze 门与消费方复算（MUST NOT 依赖模型判读）。MUST NOT 新增常驻服务或网络依赖。**可复算判据**：检查入口对 fixture 给出预期判决（SC-003、SC-008）。
- **FR-022**: 范围边界（相关点裁定）：segmented-run 每阶段边界全量基线回归在本特性**明确不采纳**——全量测试槽位的时点与顺序由既有两槽位测试预算 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1 拥有（baseline = implement 起点；closure = review 后；implement 内禁止第二次全量；中间阶段用 `targeted-set-v1`），本特性 MUST NOT 修改该 owner 或新增全量套件运行；若需采纳，须作为修改该 owner 的独立变更走另一条需求/特性。**可复算判据**：本特性变更集不触碰该 owner 的预算规则断言，且文档/评审记录显式记此边界（SC-009）。
- **FR-023**: 新增规范正文的核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现；面向人的消息遵守 User-Facing Comprehension；包含性/稳定性声明（如范围闭合）MUST 满足 Closed-Set Claims 五要件（基线参照物、比较单元、可派生允许差异集、补集断言 + 结构不变量、无未定义聚合词）；计数、路径与行号 MUST 以实测为准并标注日期（不虚构）；requirements 阶段为文档型阶段，测试预算记 `not-run-docs-only`。**可复算判据**：评审抽查 + SC-009 / SC-010（SC-010）。

### 显式排除项（Out of Scope）

- **不新增守护进程/服务/运行期 store**：持久化文件位于 per-feature spec 目录内；不新增 `.specify/` 顶层 store、不改 `runtime-store-layout`（FR-004、A-14）。
- **不改既有 analyze 检测方法**：检测 passes、severity 推导、验证波、同作者委派与零 finding 下限方法不变；只新增持久化载体、digest 与指针接线（FR-014、FR-015）。
- **不改测试预算 owner**：两槽位预算与 `targeted-set-v1` 规则不变；不采纳 segmented-run 每阶段边界全量基线回归（FR-022）。
- **不改既有 spec 目录与历史特性**：125 及更早 spec 不被改写；只新增 126 产物与注册行（FR-019）。
- **不手改镜像与 per-tool 副本**：必须由 `sync-mirrors.py` / `regen-command-copies.py` 生成（FR-018）。
- **不重新设计 coverage 引擎**：只修正 analyze 面调用参数拼写（FR-016）。
- **不改提交与门控判据**：`confirmation-gates.md`、`artifact-commit-step.md` 判据不变；不引入新的确认阻塞。
- **requirements 阶段不跑测试**：本阶段为文档型阶段，测试预算 `status=not-run-docs-only`（A-15）。

### Key Entities *(include if requirement involves data)*

- **Analyze Report（持久化分析报告）**：spec 目录下的人类可读 Markdown 报告文件；包含 findings 主表、覆盖/联动/宪章对齐摘要、指标、rerun delta（存在前轮时）与零 finding 证据。
- **Findings Ledger（findings JSONL 台账）**：spec 目录下的机器可读 JSON Lines 文件；每行是一条 finding 记录（id/category/severity/claim/locations/evidence/disposition/run 来源）。
- **Stable Finding ID**：以类别首字母为前缀的稳定标识；跨轮次沿用、唯一、不复用给不同 finding。
- **Disposition（处置）**：finding 生命周期状态封闭词表（默认 `open` / `fixed` / `deferred` / `rejected`）；`deferred`/`rejected` 带理由。
- **Locus（位置）**：`path:line` 形态的行级定位，指向被分析产物文本。
- **After-text Digest（修复后核对摘要）**：按 stable finding ID 键入的持久化记录，含 locus 与 after-text（修复后文本或确定性摘要/哈希），支撑 stale 核对。
- **Round Record（轮次记录）**：某轮 analyze 的标识与范围（轮次号、输入范围、touched-loci、reused domains path+hash、carried 处置）。
- **Owner Document（唯一 owner 文档）**：承载持久化完整规范正文的单一定义点；其余面按指针引用。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1 原文（两段）逐字进入 `**Input**`，§2 特性切片逐字进入本规格对应章节（FR-001）；原文及其语言为 canonical，任何转述遵守 Commission Fidelity。
- **A-02 owner 文档默认落点**：默认新建 `shared/definitions/analyze-report-definitions.md`（镜像 `.specify/shared/definitions/analyze-report-definitions.md` 经 `sync-mirrors.py` 生成）承载持久化契约全文；`skills/internal/analyze-artifacts/references/validation-and-report.md` 保留验证波/报告方法并以指针引用。clarify/plan 可裁定另一单一落点（例如指定 `validation-and-report.md` 为唯一 owner），但定义点计数 MUST = 1（FR-014）。
- **A-03 载体路径默认**：默认在 `<spec-dir>/analyze-reports/` 下按轮次/文件命名（例如 round 报告 + `findings.jsonl` + digest 文件），目录与文件名的最终拼写由 plan 定稿并写入 owner 文档；路径约定必须确定性、人类与脚本可按约定定位。不经 `.specify/` 顶层 store（FR-002、FR-003、A-14）。
- **A-04 “findings JSONL” 措辞**：保留该措辞的规范面必须解析到真实落盘 ledger 文件（FR-003）；若 plan 认为更清晰，可将措辞统一为具名 ledger 文件名，但不得留下无载体引用。
- **A-05 disposition 封闭集**：默认 `open` / `fixed` / `deferred` / `rejected`；最终词表与必填理由由 owner 文档声明（FR-008）。
- **A-06 digest 形态**：默认每条 digest 项含 `id`、`locus`（`path:line`）与 `after_text`（locus 处修复后文本原文）或等价确定性文本摘要/哈希加可读摘录；核对为确定性比较（FR-012、FR-013）。
- **A-07 只读证明与写盘时序**：默认 analyze 在 validation wave 完成且只读证明通过之后才落盘 report/ledger/digest（或证明明确排除已声明的持久化路径）；任何选择都不得削弱对分析对象产物的只读保证（FR-004）。
- **A-08 driver 产物核验**：默认 driver 的 analyze U4 产物核验检查 `<spec-dir>` 下持久化报告/ledger 文件存在（按路径约定），不再以阶段日志正文为唯一产物；analyze 对分析对象产物只读、不要求提交（提交按既有阶段约定与提交步骤处理）。
- **A-09 确定性检查器载体**：默认以 stdlib Python 脚本（或既有脚本面）实现 ledger/digest 校验，落点与旗标拼写由 plan 裁定；必须无网络、无新常驻服务、满足脚本接口契约（FR-021）。
- **A-10 特性绑定**：固定身份 126 按派发简报 §0 建立；Feature 126 注册为 `Draft`；clarify MUST 按 reuse-first 门复扫并裁定保留或改绑。
- **A-11 注册时机**：`.specify/features.md` 的 126 行与 `.specify/features/126-analyze-report-persistence.md` 在本阶段同趟建立；`**Total Features**` 120 → 121。
- **A-12 本线范围**：只改框架源、本仓 live 副本（经生成器）与本特性产物；既有 spec 目录、历史特性行与既有 owner 页正文不重写（指针加法与守卫钉值除外）。
- **A-13 相关点裁定**：`--spec` 接口不一致在本线纳入修复（FR-016）；segmented-run 每阶段边界全量基线回归明确不采纳（FR-022）。
- **A-14 不新增运行期 store**：持久化载体位于 per-feature spec 目录内，不进入 `.specify/` 顶层 store 清册（`runtime-store-layout` 不变）。
- **A-15 测试预算与证据**：requirements 阶段为文档型阶段，E3 记录 `status=not-run-docs-only`（六字段）；现状读数与逐字校验证据落于 `test-evidence/`。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（守卫收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 requires-python 约束（实测 2026-12-16）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 守卫经唯一入口运行，红/绿用例逐项成立（SC-008） | FR-020 | EP-003 |
| RS-002 | 覆盖核算引擎 `account-clause-coverage.py` 的 CLI 接口事实源 | signed-contract | 本仓既有脚本（只消费，零改动） | 脚本 argparse 声明位置参数与 `--spec-dir`（实测 2026-12-16：`--spec` rc=2、`--spec-dir` rc=0） | `scripts/python/account-clause-coverage.py` | 修正后的命令形态被引擎接受（非 exit 2 参数错误）；陈旧形态清空（SC-006） | FR-016 | EP-002 |
| RS-003 | 镜像同步（框架源 → `.specify/` 镜像） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-16） | `scripts/python/sync-mirrors.py` | `--check` 无新增失败对且触碰镜像 byte-identical（SC-007） | FR-018, FR-019 | EP-004 |
| RS-004 | per-tool 命令副本再生成（`templates/commands/` → per-tool 副本） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/regen-command-copies.py` 在位（实测 2026-12-16）；analyze 副本 3 份 | `scripts/python/regen-command-copies.py` | `--check` 无新增漂移；副本与模板同步（SC-007） | FR-016, FR-018, FR-019 | EP-004 |
| RS-005 | `specify init` 分发（templates / skills / shared 复制到下游项目） | signed-contract | 本仓既有 CLI（只消费，零改动） | `src/specify_cli/__init__.py` 在位（实测 2026-12-16） | `src/specify_cli/__init__.py` | fresh init fixture/断言收到更新后的技能、模板与 owner 文档（SC-007） | FR-018 | EP-004 |
| RS-006 | 持久化载体与 owner 契约（报告 / JSONL ledger / digest / owner 文档） | in-scope | 本特性 | 不适用（仓内文档与 spec 制品交付） | — | 路径约定可定位、字段最小集可解析、owner 定义点计数 = 1；指针可解析（SC-001、SC-005） | FR-002, FR-003, FR-005, FR-007, FR-008, FR-010, FR-011, FR-012, FR-014, FR-015 | EP-001 |
| RS-007 | 跨轮次 ID/disposition/digest 规则与确定性检查入口 | in-scope | 本特性 | 不适用（仓内规则与脚本/测试交付） | — | ID 沿用/不复用、残留行完整、digest match/stale 三态判定由程序给出（SC-002、SC-003） | FR-006, FR-008, FR-009, FR-012, FR-013, FR-021 | EP-005 |
| RS-008 | analyze/driver 接线与 read-only 例外对齐（技能、模板、driver 文案、docs 页） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 分析对象产物只读、声明写面可寻、driver 文案指向持久化产物（SC-004、SC-007、SC-010） | FR-004, FR-017, FR-019, FR-023 | EP-006 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（Input 逐字文本义务）、FR-022（相关点边界裁定的范围纪律）、FR-020 的测试模块结构断言部分（由 RS-001 的运行器消费）——其中 FR-001 的验收由 SC-010 承载，FR-022 的验收由 SC-009 承载，不消费新的运行时能力；FR-020 的守卫执行由 RS-001 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占独立 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | spec 目录内可新增报告/ledger/digest 持久化载体且不触碰既有 spec 目录与分析对象产物；repo 的 spec 目录约定可容纳该子目录 | § 现状锚点（125 spec 目录布局与 `test-evidence/` 等子目录先例；2026-12-16 实测） | verified | — |
| EP-002 | `account-clause-coverage.py` 的真实 CLI 接受位置参数与 `--spec-dir`，拒绝 `--spec`（exit 2）；既有 `test_clause_coverage.py` 的 `--spec` 子串断言对 `--spec-dir` 仍成立 | § 现状锚点（`--spec` rc=2 stderr `error: unrecognized option: --spec`；`--spec-dir` rc=0；`tests/contract/test_clause_coverage.py` line 1073–1078 断言为子串；2026-12-16 实测） | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增契约守卫并支持定向/全量名级比较 | 脚本在位（2026-12-16 实测）；N 用例收集待 plan/implement 实测 | unverified | — |
| EP-004 | 分发脚本（`sync-mirrors.py` / `regen-command-copies.py` / `specify init` 复制路径）覆盖本线触达的源（skills/internal、skills/external、templates/commands、shared、docs 不属复制面） | 三个载体在位；analyze 技能镜像与 driver 镜像 `diff -q` 一致；精确覆盖待 plan 实测（2026-12-16） | unverified | — |
| EP-005 | 既有相关守卫（`test_clause_coverage.py`、`test_closed_set_claims.py`、`test_expression_compatibility.py`、`test_mirror_parity_suite.py` 等）在位且允许加法式扩展与同趟钉值更新 | 测试模块存在（2026-12-16 实测）；具体断言边界待 plan 逐项核 | verified | — |
| EP-006 | 只读证明（`git status --porcelain`）可在持久化落盘前执行，或在声明路径排除后可复算；validator 无写盘副作用 | 现有 validation-and-report.md 的 canonical 指令（2026-12-16 实测）；时序实现待 plan/implement 实测 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `002` / `063` / `105` / `114` / `119` / `124`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 一等持久化载体可定位且可解析：一次 analyze 运行（含零 finding 运行）后，`<spec-dir>` 下按确定性路径约定存在非空人类可读报告与机器可读 JSONL ledger；ledger 逐行可解析、含最小必填字段（id/category/severity/claim/locations/evidence/disposition），且记录集合与报告主表一致；阶段日志不再是唯一产物（承载：FR-002、FR-003、FR-005、FR-007；判据：路径定位 + JSONL 解析 + 集合比对；证据指针：守卫测试输出与 fixture 报告/ledger） **Path**: final
- **SC-002**: 跨轮次 ID/disposition 一致性：两轮 fixture 中 carried finding 沿用同一 ID、无重复/无重编号、新 finding 获新 ID；C/H-only 轮的 residue row 集合等于上一轮 open MEDIUM/LOW 集合（每条带 status/disposition/理由）；rerun delta（Resolved/New/Carried over）由前后持久化记录确定性派生；只有 `fixed`+digest 证据计入 Resolved；上一轮记录仍可按路径/轮次检索（承载：FR-006、FR-008、FR-009、FR-010；判据：两轮 fixture 的集合差与派生结果；证据指针：守卫测试输出与两轮 ledger） **Path**: final
- **SC-003**: digest 可复算与 stale 判定：每条 finding 有至少一个 `path:line` locus；每条 `fixed` finding 有按 stable ID 关联的 digest（locus + after-text）；确定性检查器对 match 判通过、对文件缺失/行漂移/文本变化判 stale 并报告、对缺 digest 的 `fixed` 判不通过；判决由程序退出码/结构化输出给出（承载：FR-011、FR-012、FR-013、FR-021；判据：match/mismatch/stale 三态 fixture 断言；证据指针：检查器输出与 fixture digest） **Path**: final
- **SC-004**: 只读边界成立：一次 analyze 运行前后，分析对象产物（requirements/plan/tasks/checklists/registry/constitution）逐字节未变；新增/更新仅限声明的 report/ledger/digest 路径与既有 Wrap-up 记账；未新增守护进程/服务或 `.specify/` 顶层 store；只读证明机制与获准写面相容（承载：FR-004；判据：字节比对 + 路径清单 + 结构化搜索；证据指针：守卫输出与运行前后 diff 读数） **Path**: supporting
- **SC-005**: OSOT 单一 owner 与既有边界：持久化契约完整规范正文在仓内定义点计数 = 1（owner 文档/声明）；其余分析消费面（analyze 技能/参考、命令模板、driver 文案、docs 页）只含摘要 + 可解析路径指针，不复述规则表/词表/字段枚举；既有 owner 页仅指针加法且既有相关守卫不回退（承载：FR-014、FR-015；判据：定义点检索计数 + 指针解析 + 既有守卫输出；证据指针：检索命令输出与守卫运行记录） **Path**: supporting
- **SC-006**: coverage 接口修复：analyze 源面（技能源、镜像、命令模板、per-tool 副本）中的覆盖核算命令形态可被 `account-clause-coverage.py` 解析/执行且不因参数错误 exit 2；陈旧 `--spec <spec-dir>` 形态在 analyze 源面计数 = 0；既有 `test_clause_coverage.py` 的 `--spec` 子串断言保持绿（承载：FR-016；判据：命令执行/参数解析检查 + 全仓检索计数 + 既有守卫输出；证据指针：命令输出与检索记录） **Path**: supporting
- **SC-007**: 框架分发与 driver 接线：改动落框架源并经 `sync-mirrors.py` / `regen-command-copies.py` 投影到镜像与 per-tool 副本（byte-identical、无新增漂移）；`specify init` 既有复制路径可把改动带到下游（fresh fixture/断言）；driver 的 analyze 产物核验与 analyze 门文案指向 `<spec-dir>` 持久化报告/ledger 而非 log-only（承载：FR-017、FR-018、FR-019；判据：生成器 check 输出 + init fixture 断言 + driver 文案定位；证据指针：生成器输出与定位记录） **Path**: supporting
- **SC-008**: 确定性守卫齐全：新增 pytest 守卫经唯一入口 `scripts/bash/run-tests.sh` 运行且无网络依赖，覆盖 FR-020 的 (a)–(e) 红/绿用例（持久化落盘字段、两轮 ID/残留、digest match/stale、coverage 参数、owner 单点与镜像/分发）；既有守卫断言未被削弱；确定性检查入口对 fixture 给出预期判决（承载：FR-020、FR-021；判据：守卫逐项通过/红例被拒；证据指针：定向/全量测试运行输出与基线比较） **Path**: supporting
- **SC-009**: 范围闭合与边界：相对 feature base 提交 `3152eaa21` 的变更集闭合于本特性允许差异集（126 spec 产物/证据类、features.md 126 行与详情、框架源触达文件及其生成投影、新增守卫/检查脚本/owner 文档）；测试预算 owner（`efficiency-model.md` §2.1 两槽位规则）与既有 spec 目录零改动，segmented-run 每阶段边界全量基线回归不被纳入；未定义聚合词清零（承载：FR-022、FR-023；判据：变更集清单与允许集之差为空 + 结构不变量；证据指针：变更集清单与评审记录） **Path**: supporting
- **SC-010**: 文档与证据合规：`**Input**` 与简报 §1 逐字符一致、§2 特性切片逐字一致（`test-evidence/verbatim-check.txt`）；新增规范正文满足双语/指针/Closed-Set Claims 要求；计数、路径、行号均标注日期且可复算；`docs/reference/commands/analyze.md` 的只读表述与 owner 规则对齐；requirements 阶段 E3 记 `not-run-docs-only`（承载：FR-001、FR-019、FR-023；判据：逐字比对差为空 + 评审抽查 + 证据文件存在；证据指针：`test-evidence/verbatim-check.txt`、`test-evidence/requirements.jsonl`） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 守卫测试对 fixture spec 运行后按路径约定定位报告/ledger 的断言输出与 JSONL 解析结果；零 finding fixture 断言；报告主表与 ledger 集合比对记录。
- **SC-002 Source**: 两轮 fixture 测试输出的 ID 集合差、残留行枚举结果与 delta 派生记录；第一轮记录可检索断言。
- **SC-003 Source**: 确定性检查器对 match/mismatch/stale/缺 digest fixture 的退出码与结构化输出；fixture digest 与文件文本。
- **SC-004 Source**: 运行前后分析对象产物字节比对（哈希/`git status`）与写入路径清单；结构化搜索结果（无新服务/store）。
- **SC-005 Source**: 全仓规则正文定义点检索命令与输出、各消费面指针解析记录、既有相关守卫测试输出。
- **SC-006 Source**: 引擎参数解析/执行命令输出（`--spec` rc=2、修正形态 rc!=2 参数错误）、analyze 源面 `--spec <spec-dir>` 检索计数、`test_clause_coverage.py` 运行输出。
- **SC-007 Source**: `sync-mirrors.py --check` 与 `regen-command-copies.py --check` 输出；fresh init fixture/断言输出；driver 文案定位记录。
- **SC-008 Source**: 唯一测试入口 `scripts/bash/run-tests.sh` 运行输出（定向/相关守卫）与失败名基线比较；红/绿用例逐项结果。
- **SC-009 Source**: 相对 `3152eaa21` 的变更集清单与逐文件归类记录；`efficiency-model.md` 预算规则零改动检查；边界声明评审记录。
- **SC-010 Source**: `test-evidence/verbatim-check.txt` 逐字符比对输出；`test-evidence/requirements.jsonl` E3 行；评审抽查记录；docs 表述对齐检查。

## Clarifications

### Session 2026-12-16（无人值守 requirements 阶段，自行裁决并记录）

- Q: 持久化载体落在哪里、如何命名？ → A: 落在被分析特性的 `<spec-dir>` 内的确定性路径约定（默认 `<spec-dir>/analyze-reports/`，含人类可读报告、JSONL ledger 与 digest；精确拼写由 plan 定稿并写入 owner 文档）；不新增 `.specify/` 顶层运行期 store（A-03、A-14、FR-002、FR-003）。
- Q: 规范正文的唯一 owner 落在哪里？ → A: 默认新建 `shared/definitions/analyze-report-definitions.md`（镜像经 `sync-mirrors.py` 生成）；`references/validation-and-report.md` 保留验证波/报告方法并以指针引用；clarify/plan 可换落点但定义点计数必须 = 1（A-02、FR-014、FR-015）。
- Q: “findings JSONL” 措辞如何处置？ → A: 必须有真实落盘的 JSONL ledger 文件承载该措辞；规范面保留措辞时只能指向该文件，不得留下无载体引用（FR-003、A-04）。
- Q: stable ID 与 disposition 的封闭词表如何定？ → A: ID 沿用既有类别首字母前缀规则、唯一且不复用给不同 finding；disposition 默认 `open` / `fixed` / `deferred` / `rejected`（`deferred`/`rejected` 必须带理由）；C/H-only round 2 必须列 residue row，散文残留不构成门禁输入（FR-006、FR-008、A-05）。
- Q: after-text digest 的形态与核对方式？ → A: 每条 digest 项按 stable ID 绑定 locus（`path:line`）与 after-text（修复后文本原文或确定性摘要/哈希 + 可读摘录）；确定性检查器对照当前文件判定 match/stale，缺 digest 不算 fixed（FR-011、FR-012、FR-013、A-06）。
- Q: analyze 的只读承诺与持久化写盘如何相容？ → A: 对分析对象产物保持严格只读；获准写面仅限声明的 report/ledger/digest 与既有 Wrap-up 记账；只读证明在落盘前执行或在证明中排除声明路径，不削弱只读保证；不新增服务/store（FR-004、A-07、A-14）。
- Q: 两个相关点如何裁定？ → A: `--spec` 接口不一致纳入本线修复，默认改为 `--spec-dir <spec-dir>`（引擎接受且保留既有 `--spec` 子串断言）（FR-016）；segmented-run 每阶段边界全量基线回归明确不采纳，归既有两槽位预算 owner，如需采纳另行变更（FR-022、A-13）。
- Q: Feature 绑定是否保留 126？ → A: 保留绑定 126、不改绑；候选 002/063/105/114/119/124 均不以本线范围为 owner（§ Related Feature、A-10）。
