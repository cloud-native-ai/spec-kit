# Requirements Specification: Deterministic Checklist Gate（确定性 checklist 校验门）

**Requirement Branch**: `127-deterministic-checklist-gate`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 框架维护者（`scripts/python/` 校验器家族、`templates/checklist-template.md`、`shared/guidelines/checklist-methodology.md`、`skills/internal/create-checklist/`、`skills/internal/sanitize-materials/` 与 `sdd-loop-driver` 的维护者）与在下游项目运行 `/speckit.checklist` 的 SDD 使用者——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「checklist 确定性校验器检查哪些项、接口与退出码是什么、三条机械 lint 的口径是什么、checklist 模板与方法指引如何补齐 Readers/Reading scenario 与收敛 soft cap 冲突、checklist 阶段如何接入以及 pre-analyze 的划界、相邻的 Wrap-up `--feature` 与 sanitize unknown-residue 修复入口如何修、双身份镜像如何分发」时打开本规格，据 FR-001…FR-028 与 SC-001…SC-009 决定 clarify 与后续阶段是否放行
**Input**: User description: "处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程"
**Input (backlog 行 377 / improve-tools, verbatim)**: "无确定性 checklist validator(CHK 连续性/可追溯/禁起首/file:line 解析), 每次 checklist 运行手写脚本 | `scripts/python/`(新建引擎)"
**Input (backlog 行 381 / improve-skills, verbatim)**: "checklist 模板缺 Readers/Reading scenario 致 G-checklist-reader 首跑必败; soft cap 40 与 delivery/task ranges 冲突; 无 deterministic checklist validator | `templates/checklist-template.md`, `shared/guidelines/checklist-methodology.md`"
**Input (backlog 行 389 / speckit-requirements, verbatim)**: "checklist 机械 lint: FR/SC scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用 lint | `scripts/python/`(新 lint), `shared/guidelines/checklist-methodology.md`"
**Input (backlog 行 372 / direct-fix, 相邻, verbatim)**: "create-checklist Wrap-up 缺 `--feature`(driver U4 要求 feature key); sanitize migrate unknown-residue 修复入口未指 `/speckit.sanitize --lane layout` | `skills/internal/create-checklist/**`, `skills/internal/sanitize-materials/**`"

## Related Feature *(mandatory)*

**Feature ID**: 127
**Feature Name**: Deterministic Checklist Gate（确定性 checklist 校验门）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-12）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `003` Checklist Command | Completed | `/speckit.checklist` 命令面与 requirements-quality 清单的 append-only recheck 概念 | 本特性不改命令的生成语义与 recheck 形态；只新增确定性校验器/lint、收敛模板/方法指引缺口并接入 checklist 工作流 | 不改绑 |
| `010` Requirements Command | Completed | `/speckit.requirements` 与 `validate-requirements.py` 的结构校验面 | 本特性新增 checklist 专属校验器与 lint，不改 `validate-requirements.py` 的标签集与语义；lint 读取 requirements.md 作为输入而非替代其校验器 | 不改绑 |
| `119` Driver Gate Batch（驱动门批） | Ready for Review | driver 门的具名加法义务与读数（clause-form、验证器判死、预算授权等） | 相邻：本特性只对 checklist 阶段的确定性算子做划界并记录，不改 119 的门义务、检查点或读数模型 | 不改绑 |
| `114` Driver Stability Hardening（驱动流程稳定性加固） | Ready for Review | 驱动 U4/收尾/预算稳定性义务 | 相邻：Wrap-up 记账核验含 feature key 要求的 owner 是 driver；本特性只修 create-checklist Wrap-up 生成面缺 `--feature` | 不改绑 |
| `115` Closure Hard Gate（闭合硬门） | Ready for Review | implement 收尾的记录式硬门 | 正交：本特性不触碰 closure 判定、收尾记录或状态机 | 不改绑 |

裁定理由：无候选 Feature 以「确定性 checklist 校验器与机械 lint」「checklist 模板 Readers/Reading scenario 与 soft cap 冲突收敛」「checklist 阶段确定性算子接线」为范围；`003` 拥有命令面但从未拥有确定性校验器（多次 feedback 与 backlog 行 253/377/381/389 记录该缺口），`010` 拥有 requirements 结构校验器但不覆盖 checklist 产物。本特性需要新建确定性引擎、修订 checklist 模板与方法指引、接线 create-checklist/checklist 阶段并做两处相邻修复；注册义务：`.specify/features.md` 的 `127` 行与 `.specify/features/127-deterministic-checklist-gate.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

**clarify reuse-first 复扫（2026-12-16，Mode A 无人值守；A-12 关闭）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 复扫候选 `003` / `010` / `119` / `114` / `115` 及关键词命中（`checklist`、`CHK`、`validator`、`lint`）的既有详情：无候选拥有「确定性 checklist 校验器与机械 lint」「checklist 模板 Readers/Reading scenario 与 soft cap 冲突收敛」「checklist 阶段确定性算子接线」范围——`003` 只拥有命令面与 append-only recheck 形态、`010` 只拥有 requirements 结构校验器、`119`/`114`/`115` 分别拥有 driver 门义务/稳定性加固/闭合硬门；`019`/`113`/`116` 等命中仅为历史 checklist 运行记录中的顺带提及。裁定：**保留绑定 127、不改绑**（读数见 `test-evidence/clarify-facts.txt` F8）。

## Overview

用户委托来自 2026-12-16 feedback 消化的四条 backlog（行 377 / 381 / 389 / 372，原文逐字承载于 `**Input**`）：

- **无确定性 checklist validator（行 377）**：CHK 编号连续性、可追溯（每条 checklist 项对 FR/SC/验收的引用）、禁起首（checklist item 不得以什么开头）、`file:line` 解析等规则目前每次 checklist 运行都靠手写脚本临时检查——既不可复算，也无法被阶段门消费。
- **checklist 模板与方法指引缺口（行 381）**：`templates/checklist-template.md` 缺 `**Readers**:` / `**Reading scenario**:` 两行读者声明，而 checklist 阶段的阻断门 `G-checklist-reader`（`doc-consistency-check.py --faces reader`）要求这两行在前 40 个非空行内且值非空，导致由模板产出的 checklist 首跑必败；同时方法指引的「soft cap 40」与 feature 的 FR/delivery/task 规模区间（快车道准入实测范围为 FR 8–120、任务行 10–160）冲突，缺少可判定的收敛规则。
- **checklist 机械 lint（行 389）**：FR/SC scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用这三类机械可判的质量问题缺少确定性 lint。
- **两处相邻点（行 372）**：`create-checklist` 的 Wrap-up Run Determination 调用行缺 `--feature`（driver U4 Wrap-up 记账核验在 spec 目录存在时要求该条目带 `--feature` 且与 requirement key 一致）；`sanitize` / `migrate` 的 `unknown-residue` 修复入口未指向 `/speckit.sanitize --lane layout`（layout lane 正是退役容器遗留锚点/特性详情的收敛车道）。

本特性交付：(1) 一个只读、确定性、与既有校验器家族同形的 checklist 校验器引擎（`scripts/python/` 下新建；路径 [[STR-001]]，接口与输出 schema 见 FR-004），覆盖 CHK 编号连续性、可追溯性、禁起首与 `file:line` 解析；(2) 同一校验器引擎以 `--lint` 模式承载三条机械 lint（scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用），闭合词汇与阈值由引擎单一常量拥有、方法指引按指针引用（FR-010…FR-014）；(3) 修正 `templates/checklist-template.md` 的读者声明缺口与 `shared/guidelines/checklist-methodology.md` 的 soft cap 冲突收敛；(4) 把校验器接入 `create-checklist` 工作流并对 checklist 阶段确定性算子与 `pre-analyze-check.py --stage` 做划界记录；(5) 以机制侧修复补齐 `create-checklist` Wrap-up 的 `--feature`；(6) 让 `sanitize-materials` 的 unknown-residue 修复入口点名 `/speckit.sanitize --lane layout`；(7) 按既有镜像/命令副本/编译面机制同步框架源与运行时投影，并以定向测试守卫全部约束。

明确不做：不改既有 `validate-requirements.py` / `validate-tasks.py` / `pre-analyze-check.py` 的既有校验语义与标签集；不新增守护进程、linter 服务、第二套登记/评分系统或第二套规则副本（宪法 IX）；不改写既有 spec 目录与既有历史 checklist；不手工编辑 AUTO-GENERATED 的编译面或手改 `.specify/` 镜像；不 push。

## 现状锚点（2026-12-16 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **引擎家族**：`scripts/python/validate-requirements.py`（555 行；`LABELS` 6 项；位置参数 + `--json`；退出码 0/1/2）、`scripts/python/validate-tasks.py`（704 行；同形接口）在位；`scripts/python/` 下不存在 checklist 校验器或 checklist lint（`ls scripts/python | grep -i 'checklist\|lint'` 无命中）。`scripts/python/script_interface_cli.py` 提供 `-h/--help`/`--version` 与未知选项拒绝的共享 helper。
- **checklist 模板**：`templates/checklist-template.md` 44 行、1857 字节，与 `.specify/templates/checklist-template.md` `cmp` 逐字节一致；模板头部 meta 块无 `**Readers**:` / `**Reading scenario**:` 行。
- **方法指引**：`shared/guidelines/checklist-methodology.md` 178 行，与 `.specify/shared/guidelines/checklist-methodology.md` 逐字节一致；line 95 为 `- Soft cap: If raw candidate items > 40, prioritize by risk/impact`；line 99 起为 `## Prohibited Patterns (makes it an implementation test)`；无 `Readers` / `Reading scenario` 段落，无 validator/lint 规则段。
- **checklist 技能**：`skills/internal/create-checklist/SKILL.md` 162 行（与 `.specify/skills/internal/create-checklist/SKILL.md` 逐字节一致）；line 3 description 含 `soft-capped at 40`，line 109 含 `**soft cap 40 items**`；line 155 的 Run Determination 编译行（`--unit-id "skill:create-checklist" --unit-type skill`）的 source args 集合不含 `--feature`；line 151 标注 `AUTO-GENERATED by probe-utils.py --action compile-embeds`。
- **读者面门禁**：`scripts/python/doc-consistency-check.py` line 44–48 `READER_MARKERS` 要求 `**Readers**:` 与 `**Reading scenario**:` 两行，`READER_WINDOW = 40`；缺失或空值报 `reader-declaration-missing`；`shared/workflow/expression-gates.md` 的 checklist 阶段 blocking 算子 `G-checklist-reader` = `doc-consistency-check.py --faces reader`，`G-checklist-duplicate` = `--faces duplicate`。
- **pre-analyze 阶段花名册**：`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` line 99–103 `STAGES = {"requirements": (...), "plan": (...), "tasks": (...)}`——`--stage` 不接受 `checklist`（另有 `_DECLARED_STAGES` 可经声明层覆盖，line 211–216）。
- **driver 门与范围**：`skills/external/sdd-loop-driver/scripts/admission-check.py` lines 28–31 `FR_MIN=8 / FR_MAX=120 / TASK_MIN=10 / TASK_MAX=160`；`skills/external/sdd-loop-driver/references/stage-prompts.md` line 94：有 spec 目录上下文时 Wrap-up 条目 MUST 带 `--feature` 且与当前 requirement key 一致。
- **Wrap-up 编译源**：`scripts/python/run-determination.py` line 103–123 `ARG_MANIFEST` 的 `determine.source` 不含 `--feature` / `--feature-id`（parser 在 line 1663–1667 接受二者）；`scripts/python/probe-utils.py` line 945 `_IDENTITY_FLAGS = ("--unit-id", "--unit-type")`，line 1037–1044 从 manifest 渲染 required/source 占位；`probe-utils.py --action compile-embeds --check` 实测 `87 units, zero drift`。
- **sanitize / migrate**：`skills/internal/sanitize-materials/SKILL.md` 510 行（镜像逐字节一致）；Layout lane 段（line 399 起）描述 L1–L4 与 `anchor-layout-migrate.py`，全文无 `unknown-residue` 字样；`src/specify_cli/__init__.py` lines 4543–4553 与 5111–5117 的 `unknown-residue` 拒绝理由写 `repair entry: move or remove these objects manually after review, then re-run specify migrate`（未指向 `/speckit.sanitize --lane layout`）。
- **注册表**：`.specify/features.md` `**Total Features**: 120`、数据行 120 条；最新行 `125`；无 `127` 行；`.specify/features/127-deterministic-checklist-gate.md` 不存在。
- **backlog 来源**：派发简报 §1.2 逐字给出 backlog 行 377/381/389/372；本 worktree 的 `.specify/feedback/backlog.md` 为 363 行的较早快照，不含这 4 行（原文以简报 §1.2 为 canonical，逐字进入 `**Input**`）。
- **测试入口**：唯一入口 `scripts/bash/run-tests.sh`；`SPECKIT_PYTHON=/usr/bin/python3`；缺省 xdist 形态 `-n <effective> --dist load`。

## 既有约束（按指针引用）

- **宪法**：XXI Script Interface Contract（新增脚本的 `-h/--help`/`--version`/未知选项/零副作用）、XXV Commission Fidelity（委托原文逐字承载与保真台账）、XVIII Grounded Naming、XIV One Source of Truth、XVI Fast Fail、XVII Directory Governance、XI Dogfooding（两顶帽子：framework source vs client runtime；机制修复优先于实例修补）、IX Framework Scope Discipline、XX Efficient Test Execution、VI Continuous Quality & Observability——`.specify/constitution.md` § Core Principles。
- **脚本接口契约**：`.specify/shared/definitions/script-interface-definitions.md`（必备标志、零副作用边界、未知选项拒绝、只读脚本分类）。
- **OSOT 与同源**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/checklist-methodology.md`（checklist 方法指引的当前 owner 页）。
- **封闭清单声明**：`.specify/shared/guidelines/closed-set-claims.md`（SC-009 的包含性声明按五要件书写）。
- **checklist 阶段规则**：`skills/internal/create-checklist/SKILL.md`；`templates/commands/checklist.md`；`.specify/shared/workflow/expression-gates.md`（checklist 算子 `G-checklist-reader` / `G-checklist-duplicate`）；`.specify/shared/definitions/flow-class-definitions.md`。
- **driver 规则**：`skills/external/sdd-loop-driver/references/stage-prompts.md`（U4 四条件与 Wrap-up 记账核验）；`skills/external/sdd-loop-driver/references/efficiency-model.md`（快车道 FR/task 区间与测试预算）；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`。
- **Wrap-up 机制**：`.specify/shared/definitions/probe-definitions.md`（Handler / HandlerBinding 与编译面占位约定）；`scripts/python/run-determination.py`；`scripts/python/probe-utils.py`。
- **镜像与分发**：`scripts/python/sync-mirrors.py`（`MIRROR_PAIRS` 与 `--check/--write/--only`）；`scripts/python/regen-command-copies.py`；`scripts/python/probe-utils.py --action compile-embeds`；`.specify/shared/definitions/dogfooding-definitions.md` § 2.1。
- **提交与忽略纪律**：`.specify/shared/workflow/artifact-commit-step.md`；`.specify/shared/guidelines/gitignore-discipline.md`（提交前分类与门控；只提交本特性产物）。
- **临时目录纪律**：`.specify/shared/guidelines/temp-directory-discipline.md`（证据/临时文件走受制裁根）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 委托原文逐字承载与范围闭合 (Priority: P1)

用户委托（2026-12-16 feedback 消化的授权行与四条 backlog 原文）在规格中逐字保留，后续任何阶段转述都受 Commission Fidelity 约束；本特性只触碰列明的框架源、模板、方法指引、技能与测试面，不改既有校验器语义、不新增服务、不改写既有 spec 与历史 checklist。

**Why this priority**: 委托保真与范围闭合是本仓硬纪律（宪法 XXV/XIV/IX）；原文是后续每个阶段判断「做了什么、没做什么」的唯一 canonical 锚点。

**Independent Test**: 逐字符比对 `**Input**` 各引文与派发简报 §1.1/§1.2；读取变更集相对 feature base 的差异，断言全部落在声明的允许集内。

**Acceptance Scenarios**:

1. **Given** 派发简报 §1.1 授权行与 §1.2 四条 backlog 原文块，**When** 读取 `requirements.md` 的 `**Input**` 行，**Then** 五段原文逐字符一致（原语言与标点不变、不增删改、不翻译不概括），回译比对读数记入 `test-evidence/verbatim-check.txt`（承载：FR-001、FR-028、SC-008）。
2. **Given** 本线工作树相对 feature base `3152eaa21` 的变更集，**When** 对照 plan 声明的 Expected Artifact Set 允许集，**Then** 允许集之外逐字节一致、无既有 spec/历史 checklist 被改写、无新服务或第二登记系统（承载：FR-002、FR-028、SC-009）。

---

### User Story 2 - 确定性 checklist 校验器：CHK 连续性、可追溯、禁起首、`file:line` (Priority: P1)

维护者与 checklist 阶段拥有一个只读、确定性的校验器：对任意 checklist 文件判定 CHK 编号是否从 CHK001 连续无缺、每项是否带有可解析的追溯锚、是否以被禁止的实现验证动词起首、`file:line` 引用是否可解析；判决由程序给出，接口与既有校验器家族同形。

**Why this priority**: backlog 行 377/381 的直接诉求是「无确定性 checklist validator，每次 checklist 运行手写脚本」；没有程序化判决，checklist 的质量口径无法复算，也无法接入阶段门。

**Independent Test**: 以红/绿 fixture 驱动校验器：种子化的缺号、重复、乱序、禁起首、悬空追溯引用、越界 `file:line` 各自判红；干净 checklist 判绿；`-h`/`--help`/`--version` 与未知选项按契约响应。

**Acceptance Scenarios**:

1. **Given** 一个 CHK 编号缺号/重复/乱序/非三位零填充的 checklist，**When** 运行校验器，**Then** 以非零退出码报告对应 `chk-contiguous`/格式 finding 并点名行号；干净序列 exit 0（承载：FR-005、FR-009、SC-001）。
2. **Given** 一个 checklist 项有可解析的 FR/SC/验收锚或显式缺口标记，**When** 运行校验器并提供可解析的 `requirements.md`，**Then** 追溯覆盖与引用解析被判绿；悬空引用或低于 80% 追溯底线判红（承载：FR-006、FR-009、SC-001）。
3. **Given** 一个以 `Verify` / `Test` / `Confirm` / `Check`（大小写不敏感）起首的 checklist 项，**When** 运行校验器，**Then** 命中禁起首规则并报告；以 `Are …` 等问句起首的项不误报（承载：FR-007、FR-009、SC-001）。
4. **Given** `file:line` 引用指向不存在的文件或超出文件行数的行号，**When** 运行校验器，**Then** 报告不可解析引用；合法引用放行；仓库根不可解析时显式降级而非静默通过（承载：FR-008、FR-009、SC-001）。
5. **Given** `-h` / `--help` / `--version` / 未声明选项，**When** 调用校验器，**Then** help/version 在做任何动作前回答且零写盘、version 输出单行标识、未声明选项非零拒绝（承载：FR-004、FR-009、SC-001）。

---

### User Story 3 - 机械 lint：scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用 (Priority: P1)

维护者拥有一组确定性 lint，能在 requirements.md 与 checklist 之间机械判定三类质量问题：FR/SC 范围谓词（scope predicate）漂移、规范情态动词一致性、credential/channel 交叉引用完整性；规则口径落 checklist 方法指引 owner 页，闭合词汇/阈值按路径+常量名引用引擎模块级常量。

**Why this priority**: backlog 行 389 明确要求这三类 lint；它们对照的是 FR/SC 与引用链的固定文本性质，属于 Program-First 应当程序化判定的命题。

**Independent Test**: 为每类 lint 构造红/绿 fixture，经 [[STR-001]] 的 `--lint` 模式调用（漂移的范围谓词、冲突的情态动词、悬空或不对称的 credential/channel 交叉引用各自判红；一致样本判绿）。

**Acceptance Scenarios**:

1. **Given** 一个 checklist 项对某 FR/SC 的引用携带与源行不一致的范围谓词（主体/条件/量词漂移），**When** 运行机械 lint，**Then** 报告 `scope-predicate-drift` finding 并点名双方位置；一致样本不报告（承载：FR-011、SC-002）。
2. **Given** FR 定义行使用规范情态 `MUST` 而被其承载的 SC 使用规范情态 `MAY`（档位不同），或 FR 定义行缺失规范情态动词/使用小写变体（反引号内代码跨度不参与提取与判定），**When** 运行机械 lint，**Then** 报告 `modal-verb-consistency` finding（双端档位冲突时点名双方行号）；描述式 SC 缺模态不报 finding、情态一致的样本不报告（承载：FR-012、SC-002）。
3. **Given** 行文涉及 credential（凭据）或 channel（通道）概念的 FR/SC 行存在悬空、单向或冲突的交叉引用，**When** 运行机械 lint，**Then** 报告 `credential-channel-cross-reference` finding；不涉及这两个概念的文档不产生误报（承载：FR-013、SC-002）。
4. **Given** lint 模式的接口调用（`--lint <rule|all>` 经 [[STR-001]]），**When** 检查 `-h/--help`、`--version`、未知选项与退出码 0/1/2 及 `--json` 载荷，**Then** 与校验器家族契约一致且零副作用（承载：FR-010、FR-014、SC-002）。

---

### User Story 4 - checklist 模板与方法指引缺口收敛 (Priority: P1)

模板产出即可通过 `G-checklist-reader`：`templates/checklist-template.md` 携带 `**Readers**:` 与 `**Reading scenario**:` 两行声明；soft cap 40 与 FR/delivery/task 规模区间的冲突在 `shared/guidelines/checklist-methodology.md` 得到可判定的收敛规则，其余载体只按指针引用。

**Why this priority**: backlog 行 381 指出模板缺口使 G-checklist-reader 首跑必败，soft cap 冲突使 checklist 要么超限要么漏覆盖；这两处是 checklist 阶段的结构性阻塞。

**Independent Test**: 用模板生成一份最小 checklist 并运行 `doc-consistency-check.py --faces reader`（首跑 pass；变异删掉声明行后判红）；检查方法指引的 soft cap 收敛规则与各引用面一致。

**Acceptance Scenarios**:

1. **Given** `templates/checklist-template.md`（及同步镜像），**When** 在前 40 个非空行内检查读者声明，**Then** 存在按 `READER_MARKERS` 精确语法书写的非空 [[STR-004]] 与 [[STR-005]] 两行（行不在围栏代码块内、冒号可半角 `:` 或全角 `：`、值非空）、模板不含 spec 本地的 `[[STR-NNN]]` 占位；由模板生成的最小 checklist 经 `doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0（删行或清值的变异探针报 `reader-declaration-missing` exit 1）（承载：FR-015、SC-003）。
2. **Given** 一份规模超出 40 项软上限的 features 范围（如 FR/task 规模接近准入上限），**When** 编写 checklist，**Then** 有唯一 owner 的可判定规则决定软上限如何让位于覆盖或如何声明溢出，create-checklist、命令模板与校验器计数口径一致且不出现第二份阈值副本（承载：FR-014、FR-016、FR-017、FR-022、SC-003）。

---

### User Story 5 - checklist 阶段接线与 driver U4 确定性算子裁定 (Priority: P2)

checklist 工作流在生成清单后调用确定性校验器并处置其判决；checklist 阶段的确定性算子边界（是否把 checklist 纳入 `pre-analyze-check.py --stage`）被显式裁定并记录；`create-checklist` 的 Wrap-up 在机制侧补齐 `--feature`，使 driver U4 的 Wrap-up 记账核验可通过。

**Why this priority**: 没有接线，新引擎只是孤立脚本；没有 `--feature`，checklist 阶段 U4 记账核验在 spec 上下文下失败（backlog 行 372）。

**Independent Test**: 运行 `create-checklist` 生成场景并检查它调用校验器并记录 verdict；读取编译后的 Wrap-up 行确认含 `--feature` 且 `compile-embeds --check` 零漂移；读取边界裁定记录。

**Acceptance Scenarios**:

1. **Given** create-checklist 按技能正文生成一份新 checklist，**When** 到达自检/报告步，**Then** 调用 [[STR-001]] 并把退出码/计数/verdict 写入报告与证据；非零时在报告前修复（承载：FR-018、FR-019、SC-004）。
2. **Given** checklist 阶段 U4 与 `pre-analyze-check.py --stage`，**When** 读取划界记录，**Then** 边界决策已裁定并记录：`pre-analyze-check.py --stage` 花名册保持 requirements/plan/tasks 三值不变（不纳入 checklist，既有 `--stage` 契约与门禁测试不被削弱）；checklist 阶段确定性结构读数由 [[STR-001]] 提供——`create-checklist` 落 `test-evidence/checklist-validator-<stem>.json` 并可被 driver checklist 阶段 U4 复跑读取（承载：FR-019、SC-004）。
3. **Given** `skills/internal/create-checklist/SKILL.md` 的 Wrap-up 段与其他编译面，**When** 检查 Run Determination 调用行与 `probe-utils.py --action compile-embeds --check`，**Then** 调用行携带 `--feature <FEATURE>` 占位（[[STR-003]]）、编译面无漂移、镜像同步（承载：FR-020、SC-004、SC-005）。

---

### User Story 6 - 相邻修复：sanitize unknown-residue 修复入口 (Priority: P2)

`sanitize-materials` 技能（及迁移相关指引）把 migrate 的 `unknown-residue` 修复入口明确指向 `/speckit.sanitize --lane layout`，与 layout lane 的 L1–L4 收敛机制一致。

**Why this priority**: backlog 行 372 的相邻 direct-fix；修复入口缺失使读者/agent 在 `unknown-residue` 拒绝面前不知道应走 layout lane。

**Independent Test**: 检索 `skills/internal/sanitize-materials/SKILL.md`（及镜像）中的字面量 [[STR-002]] 并确认其语境为 `unknown-residue` 修复入口；守卫测试断言该字面量。

**Acceptance Scenarios**:

1. **Given** 一个退役容器残留被 `unknown-residue` 拒绝的场景，**When** 读者查阅 sanitize-materials 技能的 layout/migration 指引（或 `specify migrate` 的拒绝理由与 migrate 命令文档），**Then** 修复入口逐字指向 [[STR-002]] 且与 L1–L4 及 archive-not-delete 一致（承载：FR-021、SC-005）。

---

### User Story 7 - 双身份镜像、分发与测试守卫 (Priority: P2)

所有框架源修改先落框架源（`templates/`、`shared/`、`scripts/`、`skills/`），再由既有镜像/命令副本/编译面机制同步到运行时投影与 per-tool 副本；定向守卫测试覆盖全部新约束且既有守卫不回退。

**Why this priority**: 本仓 self-hosting（两顶帽子）；只改 `.specify/` 镜像无法到达下游项目，手改镜像会被下一次 sync 覆盖（宪法 XI）。

**Independent Test**: `sync-mirrors.py --check` 对触碰镜像零新增漂移；fresh `specify init` fixture 收到更新后的模板/方法指引/引擎；定向测试相对冻结基线 `<spec-dir>/baseline-failed.txt`（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）零新增失败（`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 为空）。

**Acceptance Scenarios**:

1. **Given** 对 `templates/checklist-template.md`、`shared/guidelines/checklist-methodology.md`、新引擎与技能的框架源修改，**When** 运行 `sync-mirrors.py --write` 后再 `--check`，**Then** 触碰镜像逐字节一致；如命令模板变化，`regen-command-copies.py` 再生副本；如 manifest 变化，`probe-utils.py --action compile-embeds` 重编译且 `--check` 零漂移（承载：FR-020、FR-022、FR-023、SC-006）。
2. **Given** fresh `specify init` fixture 项目，**When** 运行 init，**Then** 下游项目收到更新后的 checklist 模板、方法指引与校验器脚本（承载：FR-024、SC-006）。
3. **Given** 定向测试与既有受钉守卫，**When** 经 `scripts/bash/run-tests.sh` 运行，**Then** 新守卫覆盖模板读者行、方法指引与 lint 规则、Wrap-up `--feature`、sanitize 修复入口字面量与引擎接口；既有守卫同趟更新且不削弱，失败名相对冻结基线 `<spec-dir>/baseline-failed.txt` 零新增（`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 为空）（承载：FR-025、SC-007）。

---

### Edge Cases

- **空/损坏输入**：checklist 文件不存在、不可读、非 UTF-8、或 0 条 checklist 项 → 校验器以退出码 2 报输入错误（不产生假绿）；`requirements.md` 缺失或不可解析（显式 `--requirements` 或默认推导）同以退出码 2 报输入错误，不静默判绿。
- **CHK 编号形态**：缺号、重复、乱序、非三位零填充（`CHK1` / `CHK0001`）、字母后缀（`CHK001a`）、行格式不是 `- [ ] CHK###` / `- [x] CHK###`（如缺少空格或 ID）→ 逐项报告，不归一化掩盖。
- **追溯底线边界**：追溯率 = 携带需求锚或显式缺口标记的项数 ÷ 总项数；恰好 80% 判过、79% 判红（error）；逐项无追溯元素报 warning 并点名行号，悬空锚报 error；`requirements.md` 缺失或 `--requirements` 不可解析按退出码 2 报输入错误（不得静默判绿）。
- **禁起首词边界**：闭合禁用起首词表 = `FORBIDDEN_LEADING = {Verify, Test, Confirm, Check}`（引擎单一常量）；按项正文首个词、大小写不敏感、词边界匹配（`Checklist` 等以其中一词开头但非独立词的正文不得误报）；以 `Are …` 等问句起首的项判绿。
- **`file:line` 边界**：解析形如 `<仓库相对路径含扩展名>:<行号>` 的引用；行号 0/负数/非数字/超文件行数、文件不存在、路径越出仓库根（含符号链接解析目标越界）→ 报 error finding 并点名行号；符号链接解析目标仍在仓库根内时放行；`--repo` 显式给出须为存在目录否则退出 2；仓库根无法推导（非 git 工作树且未给 `--repo`）→ `file-line` 检查判 `degraded` 并报 `repo-unresolvable` warning；无 error finding 时总 `status=degraded`（非 `ok`），存在 error finding 时总 `status=error`（`error` 优先于 `degraded`），不得静默通过。
- **lint 误报边界**：`scope-predicate-drift` / `modal-verb-consistency` / `credential-channel-cross-reference` 仅对 FR/SC 定义行及配对/被引用项判定；`## Clarifications` 历史行与纯叙述行不参与 scope-predicate 比对；modal-verb 的提取与判定排除行内代码跨度（反引号内文本）与围栏代码块（规则自身示例 `must` / `Should` 不误报），缺失规范情态动词只对 FR 定义行检查、描述式 SC 定义行缺模态不报 finding 且仅在 FR 与其承载 SC 双端均带规范情态动词时参与档位冲突比对，无规范情态动词的纯叙述行与问题式 checklist 项不参与；不命中 credential/channel 触发集的行不产生 credential-channel finding；scope-predicate 比较仅在双端同维均有提取值时判漂移（问题式省略不误报）。
- **模板读者声明**：精确语法 = `doc-consistency-check.py` 的 `READER_MARKERS` 两正则（`^\s*\*\*Readers\*\*\s*[:：]\s*(.*)$` 与 `^\s*\*\*Reading scenario\*\*\s*[:：]\s*(.*)$`），值 strip 后非空、声明行不在围栏代码块内、两行均在前 40 个非空行内（`READER_WINDOW = 40`）；只补行但值为空仍判 `reader-declaration-missing`；模板属分发资产，不得含 spec 本地的 `[[STR-NNN]]` 占位或其它 spec 专有 token。
- **soft cap 边界**：soft-cap 检查（`checks[]` label `soft-cap`）以 40 项为软上限：恰好 40 项无声明在 soft-cap 维度判过（不产生 soft-cap finding，不豁免其它检查）；41+ 项且头部 meta 块带非空 [[STR-006]] 溢出声明（`**Overflow**:` 后跟理由与覆盖映射）在 soft-cap 检查维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 结构检查及 lint 的 error findings，总退出码仍按 FR-004 由总 error 数决定）；41+ 项而无该声明由校验器报 `soft-cap-overflow-undeclared` warning finding（soft-cap `checks[]` 条目 `status=pass`、`count=1`；不改变由 error 决定的退出码）；不设第二数字硬顶（扩张以声明中的覆盖映射为界）；FR/task 规模顶到准入上限 120/160 时按同一声明规则让位，不得默默丢覆盖。
- **Wrap-up 编译面**：修复落在生成源 `scripts/python/run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（`probe-utils.py` 渲染器零改动渲染 `--feature <FEATURE>`）；手改编译段与重新编译冲突（`compile-embeds --check` 判漂移）；全量编译面都会出现该占位，必须整体重编译并按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序同步，不得只改单文件。
- **镜像与命令副本**：改了框架源未同步镜像 → `sync-mirrors.py --check` 漂移（`scripts` 为 strict 镜像对：新引擎必须同步到 `.specify/scripts/python/`，镜像独有文件即失败）；命令模板变化未再生 per-tool 副本 → 副本陈旧（4 个既有工具目录 `.claude/commands` / `.github/prompts` / `.opencode/command` / `.qoder/commands` 全量再生）。
- **既有历史**：既有 spec 的 checklist（含 40 项满载的 dated 文件）不被改写也不被新规则回扫判红；新规则只作用于新生成/新校验的 checklist。
- **脏文件与提交边界**：工作树既有脏文件不提交、不还原；不 push；只提交本特性产物。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与范围（US1）

- **FR-001**: 本规格的 `**Input**` MUST 逐字承载派发简报 §1.1 授权行与 §1.2 四条 backlog 原文块（行 377 / 381 / 389 / 372，含原语言与原标点，不增删改、不翻译、不概括）；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：五段引文与简报 §1 逐字符相等，比对读数记入 `test-evidence/verbatim-check.txt`（SC-008）。
- **FR-002**: 本特性的变更范围 MUST 限定在：新校验器/lint 引擎（`scripts/python/`）、checklist 模板与方法指引、`create-checklist` 与 `sanitize-materials` 技能、checklist 阶段/工作流接线及必要的 driver 引用、Wrap-up 生成源 `scripts/python/run-determination.py`（仅 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`，FR-020）、`src/specify_cli/__init__.py` 与 `docs/reference/commands/migrate.md`（仅 `unknown-residue` 报文/文档文本对齐，FR-021）、定向测试与守卫、特性产物与注册表、以及上述源对应的镜像/命令副本/编译面。MUST NOT 改变既有 `validate-requirements.py` / `validate-tasks.py` / `pre-analyze-check.py` / `doc-consistency-check.py` 的既有校验语义、标签集或门禁阈值；MUST NOT 新增守护进程、linter 服务、登记系统或第二套规则副本；MUST NOT 改写既有 spec 目录与历史 checklist；MUST NOT 重写 `specify migrate` 引擎语义（宪法 IX/XIV）。

#### 确定性 checklist 校验器（US2）

- **FR-003**: 新增一个只读、确定性的 checklist 校验器引擎，落在 `scripts/python/` 下（路径 [[STR-001]]，与 `validate-requirements.py` / `validate-tasks.py` 命名家族对齐；clarify 已裁定，不再作候选）；MUST 仅用标准库、兼容 `pyproject.toml` 既有 Python 版本约束、无网络、无第三方新依赖、运行零写盘。
- **FR-004**: 校验器 MUST 满足脚本接口契约与家族接口惯例：接受 checklist 文件位置参数（必填），并支持可选 `--requirements <path>`（追溯锚解析；缺省从 checklist 所在 spec 目录推导：位于 `checklists/` 时取其上两级 `requirements.md`，否则取同目录 `requirements.md`；显式路径缺失/不可读/不可解析或推导目标缺失/不可解析时以退出码 2 报输入错误）、`--repo <root>`（`file:line` 解析根；缺省从 checklist 路径向上取最近含 `.git`（文件或目录）的祖先，显式 `--repo` 须为存在目录否则退出 2）、`--json`；`-h`/`--help` 与 `--version` MUST 经 `scripts/python/script_interface_cli.py` 契约在任何动作/写盘前回答（`--version` 输出单行 `<script-name> <framework-version>`，版本运行时读 `pyproject.toml`、不写死字面量）；未声明选项 MUST 非零拒绝（退出 2）；退出码语义 MUST 为 0 = 无 error（允许 warning）、1 = 至少一个 error、2 = 输入/解析错误（文件缺失、不可读、非 UTF-8、无 checklist 项、requirements 不可解析）；默认输出 MUST 给出逐检查项 pass/fail、计数与总 verdict 的人类可读摘要并逐条列出 finding（含行号），`--json` 输出同构载荷，顶层键为 `file`、`status`（`ok` / `error` / `degraded`）、`checks`（`{label, status, count}` 数组，status ∈ `pass` / `fail` / `degraded`）、`errors`、`warnings`、`findings`（`{label, severity, line, message}` 数组）、`scanned`（含 `lines`、`items`、`traceable`、`traceability_ratio`）。
- **FR-005**: 校验器 MUST 提供 `chk-contiguous` 检查：识别 `- [ ] CHK###` / `- [x] CHK###` 形态的 checklist 项；CHK 编号 MUST 从 CHK001 起无缺口、唯一、三位零填充、按文档顺序升序；缺号、重复、乱序、零填充不一致、字母后缀、行格式畸形 MUST 逐项报告并点名行号；0 条项 MUST 按退出码 2 处理。
- **FR-006**: 校验器 MUST 提供 `traceability` 检查：每条 checklist 项 MUST 至少携带一个追溯元素——需求锚（`[Req §...]`、`FR-nnn`、`SC-nnn`、验收场景/US `US-n`、Edge Case、契约条款锚 `C-nnn` 之一）或显式缺口类标记（闭合集 = `[Gap]` / `[Ambiguity]` / `[Conflict]` / `[Assumption]`，由引擎常量 `TRACE_MARKERS` 单一拥有并以指针写入方法指引）；追溯率 = 携带任一追溯元素的项数 ÷ 总项数，底线为 ≥80%（含 80% 通过、79% 判红；常量 `TRACEABILITY_FLOOR_PERCENT = 80`）；低于底线报 error finding；逐项无追溯元素报 warning finding 并点名行号；当 `requirements.md` 可解析时，每个被引用的 FR/SC/§/US/契约锚 MUST 解析到需求定义或章节，悬空引用按 error 报告；`requirements.md` 缺失或不可解析按退出码 2 报输入错误，不得静默判绿。
- **FR-007**: 校验器 MUST 提供 `forbidden-leading` 检查：checklist 项正文（CHK 标识之后的文本）首个词 MUST NOT 命中闭合禁用起首词表 `FORBIDDEN_LEADING = {Verify, Test, Confirm, Check}`（引擎常量单一拥有，与方法指引 § Prohibited Patterns 对齐并以指针引用，大小写不敏感、按词边界匹配：`Checklist` 等以其中一词开头但非独立词的正文不得误报）；命中 MUST 报告 error finding 并点名行号；以问句（如 `Are …`）起首的项 MUST 判绿、不得误报。
- **FR-008**: 校验器 MUST 提供 `file-line` 检查：解析 checklist 项中形如 `<仓库相对路径（含扩展名）>:<行号>` 的 `file:line` 引用，相对仓库根（`--repo` 或默认 `.git` 祖先推导）解析目标文件并断言文件存在且行号在 1..文件行数范围内；不存在、越界、行号 ≤ 0/非数字、路径越出仓库根（含符号链接解析目标越界）MUST 报 error finding 并点名行号；符号链接解析目标仍在仓库根内时放行；仓库根不可解析时 `file-line` 检查判 `degraded` 并报 `repo-unresolvable` warning（总 `status` 非 `ok`），不得静默通过。
- **FR-009**: 校验器 MUST 配有经唯一测试入口 `scripts/bash/run-tests.sh` 运行的测试（`tests/` 下的单元与契约测试）：覆盖 `chk-contiguous`、`traceability`、`forbidden-leading`、`file-line` 各自的红/绿 fixture、退出码 0/1/2 语义、`-h`/`--help`/`--version`、未声明选项拒绝与零写盘副作用；测试确定性、无网络。

#### 机械 lint（US3）

- **FR-010**: 三条机械 lint MUST 以同一校验器引擎 [[STR-001]] 的 `--lint` 模式实现（单一模块承载校验器与 lint，闭合常量同源；不新建兄弟脚本）：`--lint <RULES>` 接受封闭规则名 `scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference` 及 `all`（可重复或逗号枚举；不带 `--lint` 时运行默认结构模式五项检查——四项结构检查 `chk-contiguous`、`traceability`、`forbidden-leading`、`file-line` 加 soft-cap 检查（`checks[]` label `soft-cap`），带 `--lint` 时仅运行所选 lint 规则）；`--lint` 模式沿用 FR-004 的同一位置参数与参数/接口契约（位置 checklist 文件、`--requirements <path>`、`--repo <root>`、`--json`、`-h`/`--help`/`--version`、未知选项拒绝、退出码 0/1/2、零写盘）与同一 JSON 载荷 schema；lint finding 的 label 即规则名，对红 fixture 产生对应 finding 并以退出码 1 收束、对绿 fixture 零 finding 退出 0；并配有红/绿 fixture 测试。
- **FR-011**: `scope-predicate-drift` lint MUST 对 FR/SC 定义行及其 checklist 项/承载 SC 的规范范围谓词做确定性提取与归一化比对：提取三维——`quantifier`（闭含量词短语集：`all`、`every`、`each`、`any`、`no`、`none`、`only`、`both`、`at least`、`at most`、`exactly`、`always`、`never`、`所有`、`每个`、`任一`、`仅`、`至少`、`至多`、`恰好`、`全部`）、`condition`（闭含条件引导词 `when`/`if`/`unless`/`whenever`/`while`/`only when`/`only if`/`except`/`当`/`若`/`除非` 引出的从句，裁到逗号/分号/句末）、`subject`（定义行首个规范情态动词之前的主体短语；问句项取首助动词之后至首个动词前的主体短语）；归一化键 = ASCII 小写、去 Markdown 标记与反引号、空白折叠、去尾标点后的规范化短语集合；比对对 = 同一被引用 FR/SC 与其 checklist 项之间（项内 `FR-nnn`/`SC-nnn`/`Req §...` 锚）以及配对 FR 与其承载 SC 之间（SC 定义行 `承载：`/`承载` 列表点名的 FR 或 FR 行点名的 SC）；仅当双端在某维均有提取值且归一化集合不等时报告 `scope-predicate-drift` finding 并点名源行与目标行（问题式省略/单端缺该维不报）；`## Clarifications` 历史行与纯叙述行不参与比对。
- **FR-012**: `modal-verb-consistency` lint MUST 依据闭合的规范情态动词集合与强度档位（引擎常量 `MODAL_VERBS` 单一拥有：强档 `MUST`、`MUST NOT`、`SHALL`、`SHALL NOT`；中档 `SHOULD`、`SHOULD NOT`；弱档 `MAY`）检查 FR/SC 定义行（排除 `## Clarifications`），并排除行内代码跨度（反引号内文本）与围栏代码块内的字样（规则自身示例 `must`、`Should` 不参与提取与判定、不构成变体命中）：缺失规范情态动词的检查仅对 FR 定义行执行——SC 定义行可为描述式，缺模态不报 finding；定义行使用小写/混合大小写变体（如 `must`、`Should`）MUST 报告 finding；FR 与其承载 SC/引用 checklist 项之间双端均带规范情态动词时，强度档位不同（如 `MUST` 对 `MAY`）MUST 报告 finding 并点名双方行号（SC 定义行仅在双端均带规范情态动词时参与档位冲突比对）；纯叙述行与问题式无规范情态动词的 checklist 项不参与判定；集合与档位由引擎常量单一拥有、方法指引按指针引用，不保留第二份词表。
- **FR-013**: `credential-channel-cross-reference` lint MUST 对 FR/SC 定义行（排除 `## Clarifications`）按闭合触发集（引擎常量 `CREDENTIAL_TERMS = {credential, credentials, 凭据}` 与 `CHANNEL_TERMS = {channel, channels, 通道}`；ASCII 大小写不敏感且按词边界匹配，CJK 按子串）识别涉及 credential/channel 概念的行并检查交叉引用：行内每个被引用的 FR/SC/§ 锚 MUST 可解析（悬空报 finding）；携带 credential 触发词的行引用携带 channel 触发词的行（或反向）构成声明配对，配对的被引用行 MUST 回引引用方（单向缺失报 finding），若被引用行改引其他互补触发行或自引则报冲突 finding；不命中触发集的行 MUST NOT 产生 finding；所有 finding 点名触发行与目标行号。
- **FR-014**: 校验器检查项与三条 lint 的规则名称、闭合词汇（禁用起首词表 `FORBIDDEN_LEADING`、追溯标记集 `TRACE_MARKERS`、规范情态动词集 `MODAL_VERBS` 与档位、credential/channel 术语触发集 `CREDENTIAL_TERMS`/`CHANNEL_TERMS`）与数值阈值（`TRACEABILITY_FLOOR_PERCENT = 80`、`SOFT_CAP_ITEMS = 40`）的唯一机器可读定义点 MUST 为引擎 `scripts/python/validate-checklist.py` 的模块级常量（单一常量单一集合，不设第二份副本）；`shared/guidelines/checklist-methodology.md` 为规则叙述、溢出声明语法与红/绿示例的 owner 页，按路径+常量名引用引擎常量而不复述独立第二份词表/阈值；checklist 模板、技能正文与命令模板 MUST 只按指针引用 owner 页，MUST NOT 复制第二份词表/阈值；每条检查项与每条 lint MUST 至少有一对红/绿 fixture 示例。

#### 模板与方法指引缺口（US4）

- **FR-015**: `templates/checklist-template.md` MUST 在头部 meta 块新增非空 `**Readers**:`（[[STR-004]]）与 `**Reading scenario**:`（[[STR-005]]）两行声明；精确语法 = `scripts/python/doc-consistency-check.py` 的 `READER_MARKERS` 正则（`^\s*\*\*Readers\*\*\s*[:：]\s*(.*)$` 与 `^\s*\*\*Reading scenario\*\*\s*[:：]\s*(.*)$`；可带前导空白、冒号半角 `:` 或全角 `：`、值 strip 后非空），两行 MUST 位于前 40 个非空行内（`READER_WINDOW = 40`）且不在围栏代码块内；由模板生成的最小 checklist MUST 经 `python3 scripts/python/doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0（`G-checklist-reader` pass），删去任一声明行或清空其值的变异探针 MUST 报 `reader-declaration-missing` exit 1；模板属分发资产，MUST NOT 含 spec 本地的 `[[STR-NNN]]` 占位或其它 spec 专有 token；镜像 `.specify/templates/checklist-template.md` 经 sync 机制同步并逐字节一致。
- **FR-016**: soft cap 40 与 FR/delivery/task 规模区间的冲突 MUST 在唯一 owner `shared/guidelines/checklist-methodology.md` 收敛为可判定规则：软上限数值 = 引擎常量 `SOFT_CAP_ITEMS`（40）；≤40 项无需声明；当覆盖 FR/SC 与交付/任务范围需要超过 40 项时软上限确定性地让位——checklist 头部 meta 块 MUST 携带非空溢出声明行：行首字面 `**Overflow**:`（[[STR-006]]）后跟理由与覆盖映射；带该有效声明的超限 checklist 在 soft-cap 检查（`checks[]` label `soft-cap`）维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 结构检查及 lint 的 error findings；总退出码仍按 FR-004 由总 error 数决定）；>40 项而无该声明 MUST 由校验器报 `soft-cap-overflow-undeclared` warning finding（soft-cap `checks[]` 条目 `status=pass`、`count=1`；不改变由 error 决定的退出码）；不设第二数字硬顶（扩张以声明中的覆盖映射为界）；校验器 `scanned.items` 读数与 `create-checklist`、命令模板的输出描述 MUST 与该规则一致并只按指针引用 owner，不保留冲突的第二份阈值；历史已落盘 dated checklist 不被回扫。
- **FR-017**: `shared/guidelines/checklist-methodology.md` MUST 承载校验器与 lint 的规则说明（检查项 FR-005…FR-008、lint FR-011…FR-013 的口径、规则名称、溢出声明语法 `[[STR-006]]` 与红/绿示例）并指向引擎 `scripts/python/validate-checklist.py` 的闭合标签集与常量（不复述独立第二份词表/阈值）；既有方法指引章节（Core Concept、Category Structure、Traceability、Content Consolidation Rules、Prohibited/Required Patterns、Examples、Anti-Examples）MUST 以加法方式保留且不与新规则冲突；镜像 `.specify/shared/guidelines/checklist-methodology.md` 同步并逐字节一致。

#### 阶段/工作流接线与 U4 裁定（US5）

- **FR-018**: `create-checklist` 技能 MUST 在生成 checklist 后（报告前）调用 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <requirements.md> --json`（[[STR-001]]）并按其退出码处置：退出码 1（error）时先修复 checklist 并重跑至退出 0 再进入报告，退出码 2 按输入错误停下报告；退出码与 errors/warnings 计数及总 verdict MUST 写入技能报告，且 MUST 把该次 `--json` 输出写入 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json` 作为阶段证据；技能正文的追溯底线、禁起首与 soft cap 表述 MUST 指向方法指引 owner 与引擎常量指针而不复制规则数值正文。
- **FR-019**: checklist 阶段的确定性算子边界 MUST 被显式裁定并记录（本条即 clarify 裁定，不再留待 plan 二选一）：`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 的 `--stage` 花名册保持 requirements/plan/tasks 三值不变（不纳入 checklist，既有 `--stage` 契约与门禁测试不削弱）；checklist 阶段的确定性结构读数由 [[STR-001]] 提供——`create-checklist` 生成后调用并把 `--json` 载荷写入 `test-evidence/checklist-validator-<stem>.json`，driver checklist 阶段 U4 以同一命令复跑 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <spec-dir>/requirements.md --json` 读取 verdict（exit 0 且 `status=ok` 为完成条件之一）；该读数接口 MUST 在 `skills/external/sdd-loop-driver/references/stage-prompts.md` § Deterministic Gates 的 checklist U4 行有一行指针（驱动修改限此一行引用，镜像同步）。
- **FR-020**: `create-checklist` 的 Wrap-up Run Determination 调用行 MUST 携带 [[STR-003]] 占位 `--feature <FEATURE>`（requirement key 形态，与 driver U4 Wrap-up 记账核验要求一致）；因该 Wrap-up 段为 `AUTO-GENERATED` 编译面，修复 MUST 落在生成源——在 `scripts/python/run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（parser 已接受；渲染集 = manifest required + source，`probe-utils.py` 渲染器零改动即渲染 `--feature <FEATURE>` 占位；`--feature-id` 保持 parser-only 不渲染）——并经 `probe-utils.py --action compile-embeds` 整体重编译传播，MUST NOT 手改编译段；随后按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序同步；重编译后 `compile-embeds --check` 零漂移，全量编译面都携带该占位属可接受的机制级传播，受影响字节上限/钉值测试同趟更新。

#### 相邻点（US6）

- **FR-021**: `skills/internal/sanitize-materials/SKILL.md` 的 layout/migration 指引 MUST 把 migrate `unknown-residue`（退役容器中未认领残留）的修复入口明确写为字面量 [[STR-002]]，与 layout lane L1–L4 的收敛机制及 archive-not-delete 一致；该字面量 MUST 落在该技能（及镜像）可检索处并有守卫测试断言。A-08 范围裁定（clarify）：`src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 的 `unknown-residue` 行 MUST 同步指向同一修复入口 [[STR-002]]（纯报文/文档文本对齐，保持零删除、保留容器与 exit 3 语义及既有测试断言不变，不重写 migrate 引擎语义）。

#### 分发、镜像与双身份（US7）

- **FR-022**: 凡命令模板或技能描述中的 checklist 口径表述（如 `templates/commands/checklist.md` 的 ≥80%/soft cap 40 数值表述、`create-checklist` description 与 §5 的阈值表述）发生变化，MUST 按 owner 指针收敛（删去数值副本，只指向方法指引 owner 与引擎常量）并用 `scripts/python/regen-command-copies.py` 再生 per-tool 命令副本（既有 4 个工具目录 `.claude/commands` / `.github/prompts` / `.opencode/command` / `.qoder/commands` 全量再生）、用 `scripts/python/sync-mirrors.py --write` 同步镜像；不改动命令的既有入口与行为。
- **FR-023**: 所有框架源修改 MUST 先落框架源（`templates/`、`shared/`、`scripts/`、`skills/`），再经既有镜像机制按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序同步到 `.specify/` 运行时投影与 per-tool 副本（MUST NOT 手改 `.specify/` 镜像；`scripts` 为 strict 镜像对，新引擎必须同步至 `.specify/scripts/python/`）；`scripts/python/sync-mirrors.py --check` 对触碰镜像 MUST 零新增漂移且逐字节一致；涉及 probe 编译面的变更 MUST 经 `probe-utils.py --action compile-embeds` 重编译且 `--check` 零漂移；镜像同步与分发证据落 `test-evidence/`。
- **FR-024**: 分发面 MUST 被验证：fresh `specify init` fixture 项目收到更新后的 `templates/checklist-template.md`（含 Readers/Reading scenario 行）、`shared/guidelines/checklist-methodology.md` 与新校验器脚本（经 `src/specify_cli/__init__.py` 既有 `copy_tree_with_rewrite` 路径：`scripts/` → `.specify/scripts`、`shared/` → `.specify/shared`、`templates/`、`skills/`）；该项以 signed-contract 消费既有 init 分发能力，不改 init 代码语义。
- **FR-025**: MUST 新增定向守卫测试并保持既有守卫不退：引擎测试（`tests/unit/test_validate_checklist.py` 或 `tests/contract/test_checklist_validator.py`，最终文件名由 plan 定）覆盖 FR-004…FR-013 的红/绿 fixture、接口契约与退出码；契约守卫 `tests/contract/test_checklist_gate.py` 断言模板读者声明行存在且非空（含删行/清值变异探针被 `doc-consistency-check.py --faces reader` 判红）、方法指引含 soft cap 收敛规则与 lint/校验规则及红/绿示例、`create-checklist` 编译后 Wrap-up 行含 `--feature <FEATURE>` 占位、`sanitize-materials` 含 [[STR-002]] 字面量、driver checklist U4 指针行在位、`specify migrate` 报文/文档同指 [[STR-002]]；受本特性影响的既有钉值测试 MUST 在同趟更新（不削弱断言），至少含编译传播链守卫 `tests/contract/test_compile_propagation_order.py`、编译面字节上限测试 `tests/contract/test_feedback_step_reference_form.py`（`MAX_SECTION_BYTES = 2500`，实测当前最大 2389 B、余量 111 B）与 `tests/contract/test_docs_step_injection.py`、`tests/contract/test_review_p1_recheck_waiver.py`（create-checklist §5 recheck 形态保留）、`tests/integration/test_store_layout_migration_*`（unknown-residue 既有断言保留）；所有测试经 `scripts/bash/run-tests.sh` 运行，失败名相对冻结基线零新增：基线参照物 = `<spec-dir>/baseline-failed.txt`（由两槽位测试预算的 implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4），比较命令 = `comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 结果为空（零新增失败名）。

#### 证据、预算与范围闭合（横切）

- **FR-026**: requirements 阶段 MUST 产出并提交本特性产物：本 `requirements.md`、`checklists/requirements.md`、`.specify/features.md` 的 127 行（`**Total Features**` 同步）、`.specify/features/127-deterministic-checklist-gate.md`、以及 `test-evidence/` 下的 flow-class lookup、`validate-requirements.py` 输出、`pre-analyze-check.py --stage requirements` 输出、`requirements.jsonl`（E3 stage-status 行）、`verbatim-check.txt` 与 dated 实测记录；`**Flow Class**: execution`、`**Flow Type**: -`。
- **FR-027**: 验证与提交纪律 MUST 遵守：测试执行唯一入口为 `scripts/bash/run-tests.sh`；本阶段为文档型阶段，E3 stage-status 记 `status=not-run-docs-only` 与六字段（`stage`、`row_type`、`status`、`selection_basis`、`changed_paths`、`evidence_ptr`，`stage_base=3152eaa216f281b881e5df14ca68180fac3e142c`）；不 push、只提交本特性产物、既有脏文件不提交不还原。
- **FR-028**: 范围闭合 MUST 以包含性声明遵循 `.specify/shared/guidelines/closed-set-claims.md` 五要件：基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = plan 声明的 Expected Artifact Set 产物类与证据落点类（含 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下后续阶段 dated checklist 产物类）；允许差异集由 plan 具名（本阶段仅消费既有实测）；允许集之外逐字节一致、允许集之内通过结构不变量（无未展开占位、既有节序列不变、指针可解析）；未定义聚合词清零；违规计数 = 0。

### 显式排除项（Out of Scope）

- **不改既有校验器语义**：`validate-requirements.py`、`validate-tasks.py`、`pre-analyze-check.py`、`doc-consistency-check.py` 的既有规则、标签集与门禁阈值不改（仅按声明/指针使用其既有能力）；checklist 阶段的 `pre-analyze --stage` 经 clarify 裁定保持 requirements/plan/tasks 三值不变（FR-019，不纳入 checklist）。
- **不新增守护进程/服务/登记系统**：不新增守护进程、linter 服务、评分系统、第二登记表或第二套规则副本（宪法 IX）。
- **不改写既有规格与历史 checklist**：既有 spec 目录与各特性的 dated checklist（含 40 项满载历史文件）不被改写、不被新规则回扫判红；`src/specify_cli/__init__.py` 仅作为 init 分发的 signed-contract 消费方与 FR-021 裁定的 `unknown-residue` 报文文本对齐点，不重写 `specify migrate` 引擎语义。
- **不实现 AI/LLM 判断**：全部校验与 lint 判决由确定性程序给出；subagent/LLM 只按需求质量方法指引生成 checklist 内容，不进入本引擎判决路径。
- **不新建 `.gitignore` 规则面**：不新增运行期目录/临时目录；证据落在本 spec 既有 `test-evidence/`。
- **不 push、不改既有脏文件、不改其他线 worktree/状态脊**。

### Key Entities *(include if requirement involves data)*

- **Checklist Artifact（checklist 文件）**：头部 meta 块（含 Readers/Reading scenario 声明）、`##` 类别节、`- [ ] CHK### <item>` 条目行。
- **CHK Item**：稳定的 `CHK###` 编号 + 质量维度方括号标签 + 追溯引用 + 问句式正文；编号连续性/格式是确定性属性。
- **Trace Anchor（追溯锚）**：`[Req §...]` / FR-nnn / SC-nnn / 验收场景 / US / Edge Case / 契约条款 / `[Gap]` 等标记；解析目标为 requirements.md 或显式缺口。
- **Scope Predicate（范围谓词）**：FR/SC 定义行中界定承载主体、适用条件与量词的子句；漂移指引用项与其源行或 FR/SC 配对间的不一致。
- **Normative Modal（规范情态动词）**：FR/SC 行使用的闭合情态动词（`MUST` / `MUST NOT` / `SHALL` / `SHOULD` / `MAY` 等），用于情态一致性判定。
- **Credential/Channel Cross-Reference**：涉及凭据与通道概念的 FR/SC 行之间的相互引用；完整性由交叉引用 lint 判定。
- **Validator / Lint Engine**：`scripts/python/` 下的只读确定性程序及其退出码/JSON 输出；校验器与 lint 判决的唯一产生者。
- **Readers Declaration（读者声明）**：文档前 40 非空行内的 `**Readers**:` 与 `**Reading scenario**:` 两行非空声明。
- **Soft Cap Rule**：方法指引拥有的 checklist 项数软上限与超限裁决规则。
- **Compiled Wrap-up Face**：由 `probe-utils.py --action compile-embeds` 从 registry + 引擎 manifest 生成的 `## Wrap-up` 段（含 Run Determination 调用行）。
- **Mirror Pair / Command Copy**：框架源到 `.specify/` 投影与 per-tool 命令副本的生成映射（`MIRROR_PAIRS` / `regen-command-copies.py`）。
- **Repair Entry（修复入口）**：对某个拒绝/残留状态指明的修复动作入口；本特性涉及 `unknown-residue` 的 [[STR-002]]。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1.1 授权行与 §1.2 四条 backlog 原文块即委托原文，逐字进入 `**Input**` 各引文（FR-001）；原文及其语言为 canonical，任何转述遵守 Commission Fidelity；FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 校验器载体命名（clarify 已裁定）**：路径固定为 [[STR-001]]（与 `validate-requirements.py` / `validate-tasks.py` 家族命名对齐；早期 backlog 行 253 亦记为候选名 `scripts/python/validate-checklist.py`）；不再作候选，后续如需改名 MUST 同步 Shared Strings 与所有引用，且保持家族接口惯例。
- **A-03 机械 lint 载体（clarify 已裁定）**：由同一校验器引擎 [[STR-001]] 的 `--lint <rule|all>` 模式承载（不建兄弟脚本；闭合常量同模块单一拥有）；接口契约与红/绿 fixture 见 FR-010。
- **A-04 checklist 阶段确定性算子边界（clarify 已裁定）**：**划界**——`pre-analyze-check.py --stage` 花名册保持 requirements/plan/tasks 三值不变（不纳入 checklist，既有 `--stage` 契约与门禁测试不削弱）；checklist 阶段确定性结构读数由 [[STR-001]] 提供——`create-checklist` 落 `test-evidence/checklist-validator-<stem>.json`，driver checklist 阶段 U4 复跑同一命令读取 verdict，并在 driver `stage-prompts.md` § Deterministic Gates 增一行指针（FR-019）。
- **A-05 soft cap 收敛方向（clarify 已裁定）**：数值上限 = 引擎常量 `SOFT_CAP_ITEMS = 40`；超出时须在头部 meta 块带非空 `**Overflow**:`（[[STR-006]]）声明行（理由 + 覆盖映射）方允许；带有效声明时在 soft-cap 检查维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免四项结构检查与 lint 的 error findings；总退出码按 FR-004 由总 error 数决定）；无声明超限报 `soft-cap-overflow-undeclared` warning（不改变由 error 决定的退出码）；规则叙述/声明语法 owner = `shared/guidelines/checklist-methodology.md`；其它载体只按指针引用；历史 dated checklist 不回扫（FR-016）。
- **A-06 读者声明形态（clarify 已裁定）**：复用 `doc-consistency-check.py` 的 `READER_MARKERS` 两正则（`**Readers**:` / `**Reading scenario**:`，冒号半角/全角均可、值 strip 后非空、前 40 个非空行内、围栏代码块外）与 `READER_WINDOW = 40`，不引入第三形式；`G-checklist-reader` 的 blocking 判定不变（FR-015）。
- **A-07 Wrap-up `--feature` 修复机制（clarify 已裁定）**：根因在生成侧——`run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（parser 已接受），`probe-utils.py` 渲染器从 manifest 渲染故零改动渲染 `--feature <FEATURE>` 占位；经 `probe-utils.py --action compile-embeds` 整体重编译（顺序：`compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write`），不手改编译段；全量编译面新增该占位；受影响字节上限/钉值测试同趟更新（FR-020）。
- **A-08 unknown-residue 修复入口（clarify 已裁定）**：最小交付 = `skills/internal/sanitize-materials/SKILL.md`（及其镜像）的 layout/migration 指引逐字写明 [[STR-002]]；范围含 `src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 对应行的纯文本对齐（同指 [[STR-002]]），保持零删除/保留容器/exit 3 语义与既有测试断言不变，不重写 migrate 引擎语义（FR-021）。
- **A-09 双身份与镜像（clarify 已裁定）**：先改框架源，再按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序同步（严禁手改镜像）；`scripts` 为 strict 镜像对（新引擎必须同步至 `.specify/scripts/python/`）；命令模板变更再生 4 个工具目录副本；受影响既有钉值测试同趟更新（宪法 XI）。
- **A-10 只读与接口契约（clarify 已裁定）**：新校验器/lint 均为只读脚本（零写盘），按 `script_interface_cli.py` 契约实现 `-h/--help`/`--version`（版本运行时读 `pyproject.toml`）与未知选项拒绝（退出 2）；接口字段面、`--json` schema 与退出码 0/1/2 语义见 FR-004/FR-010。
- **A-11 本阶段文档型**：requirements 阶段不跑测试；E3 stage-status 记 `status=not-run-docs-only` 与六字段（`stage_base=3152eaa216f281b881e5df14ca68180fac3e142c`）；后续阶段经唯一入口 `scripts/bash/run-tests.sh` 取证（失败名基线参照物 = `<spec-dir>/baseline-failed.txt`，见 FR-025）。
- **A-12 特性绑定（clarify 已复扫裁定）**：固定身份 127 按派发简报 §0 建立；Feature 127 注册为 `Draft`；clarify 已按 reuse-first 门复扫候选（003 / 010 / 119 / 114 / 115 及关键词命中）并裁定**保留绑定 127、不改绑**（见 § Related Feature 与 `test-evidence/clarify-facts.txt` F8）。
- **A-13 注册时机**：`.specify/features.md` 的 127 行、`**Total Features**`（120 → 121）与 `.specify/features/127-deterministic-checklist-gate.md` 在本阶段同趟建立（符合 125 先例与固定身份）。
- **A-14 既有 checklist 不回扫**：既有 spec 的 checklist 与历史 dated 文档是 dated records，不被改写、不被新 lint 回扫判红；新规则只作用于新生成/新校验的 checklist。
- **A-15 lint 术语口径（clarify 已精化）**：`scope predicate 漂移`、`modal-verb 一致性`、`credential-channel 交叉引用` 是用户原始标签（逐字保留于 `**Input**`），作为三条 lint 的规则名（`scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference`）；提取/归一化键、闭合触发集与双向一致判据见 FR-011…FR-013，闭合词汇与阈值的唯一定义点见 FR-014。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（新校验器/lint 与守卫测试的收集执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-16）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增与既有相关守卫经唯一入口运行，失败名相对冻结基线 `<spec-dir>/baseline-failed.txt`（implement 起点全量槽位 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）零新增（`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 为空）（SC-001、SC-002、SC-007） | FR-009, FR-025, FR-027 | EP-006 |
| RS-002 | 脚本接口 helper（`-h/--help`、`--version`、未知选项拒绝与版本单一源） | signed-contract | 本仓既有 helper（只消费，零改动） | `scripts/python/script_interface_cli.py` 在位（实测 2026-12-16） | `scripts/python/script_interface_cli.py` | 校验器与 lint 的 help/version/未知选项行为与 exit 2 契约成立，且零写盘（SC-001、SC-002） | FR-004, FR-010 | EP-005 |
| RS-003 | 镜像同步（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-16） | `scripts/python/sync-mirrors.py` | `--check` 对触碰镜像零新增漂移且逐字节一致（SC-006） | FR-023 | EP-001 |
| RS-004 | 命令副本再生（命令模板 → per-tool 副本） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/regen-command-copies.py` 在位（实测 2026-12-16） | `scripts/python/regen-command-copies.py` | 若命令模板变化，`--check` 零漂移、副本同步（SC-003、SC-006） | FR-022, FR-023 | EP-001 |
| RS-005 | Wrap-up 编译面渲染（registry + engine manifest → 编译段） | signed-contract | 本仓既有引擎（只消费；manifest 数据随 FR-020 调整） | `scripts/python/probe-utils.py` 在位；基线 `compile-embeds --check` = 87 units zero drift（实测 2026-12-16） | `scripts/python/probe-utils.py` | 重编译后 `compile-embeds --check` 零漂移，`create-checklist` 行含 `--feature`（SC-004） | FR-020, FR-023 | EP-004, EP-005 |
| RS-006 | 读者声明面检查（`--faces reader` / `G-checklist-reader`） | signed-contract | 本仓既有检查器（只消费，零改动） | `scripts/python/doc-consistency-check.py` 在位（实测 2026-12-16） | `scripts/python/doc-consistency-check.py` | 模板派生 checklist 首跑 `reader=pass`；删声明行的变异探针判红（SC-003） | FR-015 | EP-002 |
| RS-007 | checklist 确定性校验器引擎（[[STR-001]] 及其镜像） | in-scope | 本特性 | 不适用（仓内程序交付） | — | CHK 连续性/可追溯/禁起首/`file:line` 红绿用例成立，接口契约与退出码成立（SC-001） | FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009 | EP-005, EP-006 |
| RS-008 | 机械 lint 引擎/模块（三条 lint） | in-scope | 本特性 | 不适用（仓内程序交付） | — | 三条 lint 红/绿 fixture 成立，接口契约与退出码成立（SC-002） | FR-010, FR-011, FR-012, FR-013, FR-014 | EP-005, EP-006 |
| RS-009 | checklist 模板（`templates/checklist-template.md` + 镜像，含读者声明与口径指针） | in-scope | 本特性 | 不适用（仓内模板交付） | — | 模板含两行非空读者声明且派生 checklist reader 首跑 pass；soft cap 口径只按指针引用（SC-003） | FR-015, FR-016 | EP-001, EP-002 |
| RS-010 | checklist 方法指引 owner 页（`shared/guidelines/checklist-methodology.md` + 镜像） | in-scope | 本特性 | 不适用（仓内文档交付） | — | soft cap 冲突收敛为可判定规则；规则叙述/溢出声明语法/红/绿示例落此 owner 页，闭合词汇/阈值只按路径+常量名引用引擎模块级常量（SC-002、SC-003） | FR-014, FR-016, FR-017 | EP-001 |
| RS-011 | checklist 工作流接线与相邻技能（`create-checklist`、`sanitize-materials` 与必要 driver 引用） | in-scope | 本特性 | 不适用（仓内技能/文档交付） | — | create-checklist 调用校验器并记录 verdict；边界裁定记录在案；Wrap-up 带 `--feature`；sanitize 指引含修复入口字面量（SC-004、SC-005） | FR-018, FR-019, FR-020, FR-021, FR-022 | EP-003, EP-004, EP-005, EP-008 |
| RS-012 | 定向守卫与测试模块（`tests/`） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 守卫断言模板/方法指引/Wrap-up/sanitize/引擎契约；既有钉值同趟更新不削弱（SC-001、SC-002、SC-007） | FR-009, FR-014, FR-025 | EP-006 |
| RS-013 | `specify init` 分发（模板/方法指引/脚本到 fresh 工作区） | signed-contract | 本仓既有 CLI（只消费，零改动） | `src/specify_cli/__init__.py` 在位（实测 2026-12-16） | `src/specify_cli/__init__.py` | fresh init fixture 收到更新后的模板/方法指引/校验器（SC-006） | FR-024 | EP-007 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`Input` 逐字文本义务）、FR-002（范围与非目标纪律）、FR-026（requirements 阶段制品与证据清单）、FR-028（包含性声明的写法义务）均不消费任何运行时能力；它们的验收分别由 SC-008、SC-009 与阶段门读数承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 框架源与 `.specify/` 镜像在本线触达面逐字节一致，且既有同步脚本（sync-mirrors / regen-command-copies / compile-embeds）可在本仓运行 | § 现状锚点（四对 `cmp` rc 0；`compile-embeds --check` 87 units zero drift；2026-12-16 实测） | verified | — |
| EP-002 | `doc-consistency-check.py --faces reader` 按 `READER_MARKERS` 与 40 非空行窗口判定，当前 checklist 模板缺两行声明 | § 现状锚点（`doc-consistency-check.py` lines 44–48；模板 44 行无 Readers/Reading scenario；2026-12-16 实测） | verified | — |
| EP-003 | `pre-analyze-check.py` 的 `--stage` 花名册为 requirements/plan/tasks（有声明层覆盖入口），当前不接受 `checklist` | § 现状锚点（`pre-analyze-check.py` lines 99–103、211–216；2026-12-16 实测） | verified | — |
| EP-004 | `run-determination.py --action determine` 的 parser 接受 `--feature`/`--feature-id`，而 `ARG_MANIFEST.determine.source` 未列出二者；`probe-utils.py` 的编译面从该 manifest 渲染占位 | § 现状锚点（`run-determination.py` lines 103–123、1663–1667；`probe-utils.py` lines 945、1037–1044；2026-12-16 实测） | verified | — |
| EP-005 | 既有校验器家族（validate-requirements / validate-tasks）与 `script_interface_cli` helper 提供可复用的接口形态与 `-h/--help`/`--version` 约定 | § 现状锚点（两校验器在位；helper 在位；`validate-requirements.py` `LABELS` 6 项、退出 0/1/2；2026-12-16 实测） | verified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/` 下的新增测试模块，且既有失败名可经 implement 起点全量槽位冻结为名字级基线（`<spec-dir>/baseline-failed.txt`，由 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）以做 `comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` targeted-set 比较 | 待 plan/implement 实测收集与基线冻结 | unverified | — |
| EP-007 | `specify init` 的资产复制覆盖 `templates/`、`shared/`、`scripts/`、`skills/` 到 fresh 工作区（含更新后的 checklist 模板、方法指引与校验器） | 待 plan 阶段以 fixture 实测复制路径与产物清单 | unverified | — |
| EP-008 | `sanitize-materials` 的 layout lane（L1–L4 / `anchor-layout-migrate.py`）在位；`skills/internal/sanitize-materials/SKILL.md` 当前无 `unknown-residue` 字样，`specify migrate` 拒绝报文写手动修复入口 | § 现状锚点（`skills/internal/sanitize-materials/SKILL.md` line 399 起；`src/specify_cli/__init__.py` lines 4543–4553、5111–5117；2026-12-16 实测） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `003` / `010` / `119` / `114` / `115`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 确定性 checklist 校验器交付并可判定：[[STR-001]] 对 `chk-contiguous`、`traceability`、`forbidden-leading`、`file:line` 四类检查各自的种子化红 fixture 全部判红、干净绿 fixture 判绿；`-h`/`--help` 与 `--version` 在任何写盘前回答且零副作用、`--version` 为单行标识、未声明选项非零拒绝；退出码 0/1/2 语义与 `--json` 输出经测试验证；全部经 `scripts/bash/run-tests.sh` 运行且确定性无网络（承载：FR-003、FR-004、FR-005、FR-006、FR-007、FR-008、FR-009；判据：红/绿用例逐项成立 + 退出码/帮助/版本/未知选项读数 + 测试通过；证据指针：新测试模块输出与 fixture 读数） **Path**: final
- **SC-002**: 三条机械 lint 可判定：`scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference` 经同一引擎 [[STR-001]] 的 `--lint` 模式各自对红 fixture 判出 finding 并点名源/目标位置、对绿 fixture 零 finding；接口契约（位置参数/`--requirements`/`--repo`/`--json`/help/version/未知选项拒绝/退出码 0/1/2/零写盘）与校验器同形；规则叙述（含规则名称）与红/绿示例落方法指引 owner 页，闭合词汇/阈值只按路径+常量名引用引擎模块级常量（唯一机器可读定义点）且方法指引不复述第二份词表/阈值，其它载体只按指针引用；测试经唯一入口通过（承载：FR-010、FR-011、FR-012、FR-013、FR-014；判据：每 lint 至少一对红/绿 fixture 成立 + 接口契约测试通过 + owner 页定位；证据指针：lint 测试输出与 fixture 读数） **Path**: final
- **SC-003**: 模板与方法指引缺口闭合：`templates/checklist-template.md`（及镜像）在前 40 非空行内携带按 `READER_MARKERS` 精确语法书写的非空 [[STR-004]] 与 [[STR-005]] 声明，由模板生成的最小 checklist 经 `doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0（删行/清值变异探针判 `reader-declaration-missing` 红）；soft cap 40 与 FR/delivery/task 规模区间的冲突在 `shared/guidelines/checklist-methodology.md` 收敛为可判定规则（soft-cap 检查维度：恰好 40 无声明判过 / 41+ 带 [[STR-006]] 溢出声明判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 结构检查及 lint 的 error findings，总退出码仍按 FR-004 由总 error 数决定）/ 41+ 无声明报 `soft-cap-overflow-undeclared` warning（不改变由 error 决定的退出码）/ 规模顶到准入上限按同一声明让位），其它载体只按指针引用且无冲突第二阈值；模板不含 spec 本地占位（承载：FR-014、FR-015、FR-016、FR-017、FR-022；判据：reader 面首跑 pass + 变异红 + 规则定位与边界样例 + 检索无第二阈值；证据指针：reader 面输出与变异探针读数、方法指引定位记录） **Path**: final
- **SC-004**: checklist 工作流接线成立：`create-checklist` 生成后调用 [[STR-001]] 并把退出码/计数/verdict 写入报告、`--json` 载荷落 `test-evidence/checklist-validator-<stem>.json`（非零 error 先修复）；checklist 阶段确定性算子边界已裁定并记录（`pre-analyze --stage` 花名册保持 requirements/plan/tasks 不变，读数由校验器提供；driver checklist 阶段 U4 以同一命令复跑读取 verdict，driver 引用增一行指针）；`create-checklist` 编译后 Wrap-up 的 Run Determination 行携带 `--feature <FEATURE>` 占位（[[STR-003]]）且 `probe-utils.py --action compile-embeds --check` 零漂移、镜像与命令副本同步（承载：FR-018、FR-019、FR-020；判据：技能调用点/记录定位 + 边界裁定记录 + 编译行含 `--feature` + `--check` 零漂移；证据指针：技能正文/编译输出/边界裁定记录） **Path**: final
- **SC-005**: 相邻修复落地：`skills/internal/sanitize-materials/SKILL.md`（及镜像）的 layout/migration 指引点名 [[STR-002]] 为 `unknown-residue` 修复入口且与 layout lane L1–L4/archive-not-delete 一致；`src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 对应行同指 [[STR-002]]（纯文本对齐、语义不变）；守卫测试断言该字面量；`create-checklist` Wrap-up 的 `--feature <FEATURE>` 占位（[[STR-003]]）与驱动 U4 feature key 要求对齐（承载：FR-020、FR-021；判据：字面量检索命中且语境正确 + 守卫测试通过 + 编译面断言；证据指针：检索输出与守卫测试输出） **Path**: supporting
- **SC-006**: 分发与镜像闭环：`scripts/python/sync-mirrors.py --check` 对触碰镜像零新增漂移且逐字节一致（含 `scripts` strict 对的新引擎镜像与 `templates`/`shared`/`skills/internal` 对）；命令模板变化时 `regen-command-copies.py --check` 零漂移（4 个既有工具目录副本全量再生）；probe 编译面 `compile-embeds --check` 零漂移；fresh `specify init` fixture 项目收到更新后的 checklist 模板、方法指引与校验器脚本（承载：FR-022、FR-023、FR-024；判据：三项 `--check` 读数 + init fixture 产物断言；证据指针：镜像/副本/编译检查输出与 init fixture 清单） **Path**: supporting
- **SC-007**: 既有守卫与机制不回退：新增守卫（引擎测试 + `tests/contract/test_checklist_gate.py`）断言模板读者行、方法指引规则、Wrap-up `--feature <FEATURE>`、sanitize/migrate [[STR-002]] 修复入口字面量、driver checklist U4 指针行、引擎接口契约与红/绿行为；受影响的既有钉值测试同趟更新且断言未被削弱（编译传播链、字节上限、create-checklist §5 recheck 形态、store-layout migration 断言）；定向/相关套件相对冻结基线失败名 `comm -13` 为空（零新增失败）——基线参照物 = `<spec-dir>/baseline-failed.txt`（由两槽位测试预算的 implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4），比较命令 = `comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 结果为空（零新增失败名）；新脚本在既有 `script-interface-check.py` 下不产生新增违规——基线面 = 以 feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 为参照（或 implement 起点在 `test-evidence/` 记录的基线读数）零新增违规（承载：FR-002、FR-025；判据：失败名差为空 + 新守卫通过 + script-interface 读数零新增；证据指针：定向测试输出、基线比较读数（`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>`）与检查器输出） **Path**: supporting
- **SC-008**: 委托原文逐字承载：`**Input**` 五段引文与派发简报 §1.1/§1.2 逐字符一致（原语言与标点不变，无改写/摘要/翻译）；证据记录在 `test-evidence/verbatim-check.txt`（承载：FR-001；判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-009**: 范围闭合与零新机制：基线参照物 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = plan 声明的 Expected Artifact Set 产物类 + 证据落点类（含 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下后续阶段 dated checklist 产物类）；允许集之外与基线逐字节一致、允许集之内结构不变量成立；未定义聚合词清零、违规计数 = 0；无新增守护进程/服务/登记系统/第二规则副本，`scan-confirmation-gates.py` 相对基线无新增违规（承载：FR-002、FR-028；判据：变更集与允许集之差 = 空 + 不变量逐项成立 + 扫描读数；证据指针：变更集归类记录与扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 新校验器测试模块输出（红/绿 fixture 断言、退出码、help/version/未知选项探针）与 `scripts/bash/run-tests.sh` 调用记录。
- **SC-002 Source**: 机械 lint 测试模块输出（每条 lint 的红/绿 fixture 断言与接口契约）与方法指引 owner 页定位记录。
- **SC-003 Source**: 模板派生最小 checklist 的 `doc-consistency-check.py --faces reader` 输出、删行变异探针读数、方法指引 soft cap 规则定位与边界样例计数。
- **SC-004 Source**: `create-checklist` 调用点文本定位、verdict 证据记录、边界裁定记录、编译后 Wrap-up 行与 `probe-utils.py --action compile-embeds --check` 输出。
- **SC-005 Source**: `sanitize-materials` 技能字面量检索输出（含镜像）、守卫测试输出、`create-checklist` 编译行断言输出。
- **SC-006 Source**: `sync-mirrors.py --check` / `regen-command-copies.py --check` / `compile-embeds --check` 输出与 fresh `specify init` fixture 产物清单。
- **SC-007 Source**: 经 `scripts/bash/run-tests.sh` 的定向测试输出、相对冻结基线 `<spec-dir>/baseline-failed.txt` 的失败名 `comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 比较读数、`script-interface-check.py` 输出（基线面 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 零新增违规）。
- **SC-008 Source**: 委托原文逐字符比对命令行、输出与差集读数（`test-evidence/verbatim-check.txt`）。
- **SC-009 Source**: 相对 `3152eaa216f281b881e5df14ca68180fac3e142c` 的变更集清单与逐文件归类记录、plan 的 Expected Artifact Set、`scan-confirmation-gates.py` 输出。

## Shared Strings *(if a string literal is consumed verbatim by tests, contracts, or snippets)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `scripts/python/validate-checklist.py` | FR-003, FR-018, FR-019, SC-001 |
| `STR-002` | `/speckit.sanitize --lane layout` | FR-021, SC-005 |
| `STR-003` | `--feature` | FR-020, SC-004 |
| `STR-004` | `**Readers**:` | FR-015, SC-003 |
| `STR-005` | `**Reading scenario**:` | FR-015, SC-003 |
| `STR-006` | `**Overflow**:` | FR-016, SC-003 |

**Citation convention**: FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析。

## Clarifications

### Session 2026-12-16（无人值守 requirements 阶段，自行裁决并记录）

- Q: 校验器与 lint 的载体与命名如何默认？ → A: 新建只读确定性引擎落在 `scripts/python/`：checklist 校验器默认 [[STR-001]]（与 validate-requirements / validate-tasks 家族命名与接口对齐）；三条机械 lint 由同族引擎动作或兄弟模块承载，最终拆分由 plan 裁定并保持同一接口契约（A-02、A-03、FR-003、FR-010）。
- Q: `pre-analyze --stage` 不接受 checklist，纳入还是划界？ → A: 默认**划界**——`pre-analyze-check.py` 保持 requirements/plan/tasks 跨制品预检职责不变；checklist 阶段的确定性结构读数由新校验器提供，接入 create-checklist 并可被 driver checklist 阶段 U4 取证；如 clarify/plan 依实证改为纳入须记录决策且不削弱既有契约（A-04、FR-019）。
- Q: soft cap 40 与 delivery/task ranges 冲突如何收敛？ → A: 在唯一 owner `shared/guidelines/checklist-methodology.md` 把软上限改为可判定规则：覆盖 FR/SC/交付/任务范围需要时软上限可让位并声明（溢出声明/合并映射或范围档位），`create-checklist`/命令模板/校验器计数只按指针引用，历史 dated checklist 不回扫（A-05、FR-016）。
- Q: `create-checklist` Wrap-up 缺 `--feature` 如何修？ → A: 这是生成侧缺陷（`run-determination.py` 的 `ARG_MANIFEST` 未列 `--feature`），按宪法 XI 在生成源补齐并经 `probe-utils.py --action compile-embeds` 整体重编译，不手改编译段；全量编译面新增该占位属可接受的机制级传播，镜像同步（A-07、FR-020）。
- Q: `sanitize migrate unknown-residue` 修复入口如何落地？ → A: 最小交付是在 `skills/internal/sanitize-materials/SKILL.md` 的 layout/migration 指引逐字点名 [[STR-002]] 作为修复入口；`src/` 中 migrate 拒绝报文若需同步由 clarify/plan 裁定范围，不默认改引擎语义（A-08、FR-021）。
- Q: 委托原文与范围边界如何确认？ → A: `**Input**` 五段引文逐字承载简报 §1.1 与 §1.2（原语言/标点不变），回译比对落 `test-evidence/verbatim-check.txt`；变更仅限本特性声明面，既有校验器语义与历史 spec/checklist 不改写（FR-001、FR-002、SC-008、SC-009）。

### Session 2026-12-16（无人值守 clarify 阶段，自行裁决并记录）

- Q: 校验器与 lint 的载体、接口契约字段面、输出 schema 及闭合词汇/阈值 owner 关系如何裁定？ → A: 单一引擎 `scripts/python/validate-checklist.py`（[[STR-001]]）同时承载四项结构检查与三条 lint（`--lint <rule|all>` 模式，封闭规则名 `scope-predicate-drift` / `modal-verb-consistency` / `credential-channel-cross-reference`；不带 `--lint` 跑默认结构模式五项检查（四项结构检查 + soft-cap 检查），带 `--lint` 仅跑所选 lint 规则），不新建兄弟脚本。接口经 `script_interface_cli.py`：位置 `<checklist.md>` + 可选 `--requirements <path>`（缺省从 checklist 所在 spec 目录推导）/`--repo <root>`（缺省 `.git` 祖先，显式须为存在目录否则退出 2）/`--json`/`-h`/`--help`/`--version`（单行 `<script-name> <framework-version>` 运行时读 `pyproject.toml`）/未知选项非零拒绝（退出 2）；退出码 0 = 无 error（允许 warning）、1 = 至少一个 error、2 = 输入/解析错误（缺失/不可读/非 UTF-8/0 项/requirements 缺失或不可解析）；`--json` 顶层键 `file` / `status`（`ok`/`error`/`degraded`）/`checks`（`{label,status,count}`，status ∈ `pass`/`fail`/`degraded`）/`errors` / `warnings` / `findings`（`{label,severity,line,message}`）/`scanned`（`lines`/`items`/`traceable`/`traceability_ratio`）。闭合词汇与阈值（`FORBIDDEN_LEADING` / `TRACE_MARKERS` / `MODAL_VERBS` 与档位 / `CREDENTIAL_TERMS` / `CHANNEL_TERMS` / `TRACEABILITY_FLOOR_PERCENT = 80` / `SOFT_CAP_ITEMS = 40`）的唯一定义点 = 引擎模块级常量；`shared/guidelines/checklist-methodology.md` 为规则叙述、溢出声明语法与红/绿示例 owner 页并按路径+常量名引用引擎常量；模板/技能/命令模板只按指针引用（FR-003、FR-004、FR-010、FR-014、A-02、A-03、A-10）。
- Q: 三条机械 lint 的规则细则如何裁定？ → A: `scope-predicate-drift`：对 FR/SC 定义行与 checklist 项/承载 SC 提取三维谓词——`quantifier`（闭含量词短语集 `all/every/each/any/no/none/only/both/at least/at most/exactly/always/never/所有/每个/任一/仅/至少/至多/恰好/全部`）、`condition`（闭含引导词 `when/if/unless/whenever/while/only when/only if/except/当/若/除非` 引出的从句，裁到逗号/分号/句末）、`subject`（定义行首个规范情态动词前的主体短语；问句项取首助动词后至首个动词前的主体短语）；归一化键 = ASCII 小写、去 Markdown/反引号、空白折叠、去尾标点的短语集合；比对对 = 被引用 FR/SC ↔ checklist 项锚、配对 FR ↔ 承载 SC（SC 行 `承载：` 列表或 FR 行点名）；仅双端同维均有值时集合不等即报 finding 并点名源/目标行；`## Clarifications` 与纯叙述行不参与。`modal-verb-consistency`：闭合情态集 `MODAL_VERBS` = 强档 {`MUST`,`MUST NOT`,`SHALL`,`SHALL NOT`} / 中档 {`SHOULD`,`SHOULD NOT`} / 弱档 {`MAY`}；提取与判定排除行内代码跨度（反引号内文本）与围栏代码块（示例 `must`/`Should` 不误报）；缺失规范情态动词只对 FR 定义行检查（SC 定义行可为描述式、缺模态不报 finding）；定义行出现小写/混合大小写变体报 finding；FR 与承载 SC/引用项双端均有规范情态时档位不同（如 MUST 对 MAY）报 finding（SC 仅双端均有规范情态时参与档位冲突比对）；纯叙述行与无规范情态的 checklist 问题项不判。`credential-channel-cross-reference`：触发集 `CREDENTIAL_TERMS = {credential, credentials, 凭据}`、`CHANNEL_TERMS = {channel, channels, 通道}`（ASCII 大小写不敏感词边界，CJK 子串）；对 FR/SC 定义行检查锚可解析（悬空 finding）、credential/channel 互补触发行引用构成配对须双向回引（单向缺失 finding；被引用行改引其他互补触发行或自引为冲突 finding）；不命中触发集零误报（FR-011、FR-012、FR-013、A-15）。
- Q: 模板读者声明的精确语法、G-checklist-reader 首跑约束，以及 checklist 阶段确定性算子边界与 driver U4 读数接口如何裁定？ → A: 读者声明复用 `doc-consistency-check.py` 的 `READER_MARKERS` 两正则 `^\s*\*\*Readers\*\*\s*[:：]\s*(.*)$` / `^\s*\*\*Reading scenario\*\*\s*[:：]\s*(.*)$`（[[STR-004]] / [[STR-005]]；冒号半角/全角均可、值 strip 后非空、前 40 个非空行内、围栏代码块外；`READER_WINDOW = 40`），模板派生最小 checklist 经 `doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0，删行/清值变异报 `reader-declaration-missing` exit 1；模板不含 spec 本地 `[[STR-NNN]]` 占位。边界裁定为**划界**：`pre-analyze-check.py --stage` 花名册保持 requirements/plan/tasks 三值不变（不纳入 checklist，既有契约/测试不动）；`create-checklist` 生成后调用 [[STR-001]] 并把 `--json` 载荷写入 `test-evidence/checklist-validator-<stem>.json`，driver checklist 阶段 U4 复跑 `validate-checklist.py <新 checklist> --requirements <spec-dir>/requirements.md --json` 读取 verdict（exit 0 且 `status=ok` 为完成条件之一），并在 `skills/external/sdd-loop-driver/references/stage-prompts.md` § Deterministic Gates 增一行 checklist U4 指针（镜像同步）（FR-015、FR-018、FR-019、A-04、A-06）。
- Q: `create-checklist` Wrap-up `--feature` 的机制修复面与 sanitize/migrate 修复入口（A-08）范围如何裁定？ → A: 生成源修复——`scripts/python/run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（parser 已接受；渲染集 = manifest required + source，`probe-utils.py` 渲染器零改动即渲染 `--feature <FEATURE>` 占位；`--feature-id` 保持 parser-only 不渲染），随后按 `probe-utils.py --action compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 整体传播（不手改编译段），`compile-embeds --check` 零漂移；全量编译面新增占位可接受，字节上限/钉值测试同趟更新。`sanitize-materials` layout 指引写 [[STR-002]] 字面量（最小交付），并纳入 `src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 对应行的纯文本对齐同指 [[STR-002]]（保持零删除/保留容器/exit 3 语义与既有测试断言，不重写 migrate 语义）（FR-020、FR-021、A-07、A-08）。
- Q: 双身份同步范围、守卫测试落点/受钉测试更新边界，以及 Feature 绑定 reuse-first 复扫结果如何裁定？ → A: 同步顺序固定 `compile-embeds` → `regen-command-copies.py`（4 个已有工具目录 `.claude/commands`/`.github/prompts`/`.opencode/command`/`.qoder/commands` 全量再生）→ `sync-mirrors.py --write`（`scripts` 为 strict 镜像对，新引擎必须同步至 `.specify/scripts/python/`；`templates`/`shared`/`skills/internal` 镜像逐字节一致）；`specify init` fresh fixture 经 `copy_tree_with_rewrite` 验证收到模板/方法指引/新校验器。守卫落点：引擎测试（`tests/unit/test_validate_checklist.py` 或 `tests/contract/test_checklist_validator.py`，plan 定名）+ 契约守卫 `tests/contract/test_checklist_gate.py`（模板读者行与删行/清值变异探针、方法指引规则/示例与指针、编译后 Wrap-up `--feature <FEATURE>`、sanitize/migrate [[STR-002]] 字面量、driver checklist U4 指针、迁移报文对齐）；受钉既有测试同趟更新且不削弱（编译传播链、编译面字节上限 `MAX_SECTION_BYTES=2500`（实测最大 2389 B）、create-checklist §5 recheck 形态、store-layout migration 断言）。Feature 绑定复扫：候选 003/010/119/114/115 及关键词命中均不拥有本特性范围，**保留绑定 127、不改绑**（FR-022…FR-025、A-09、A-12）。


