# Requirements Specification: MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）

**Requirement Branch**: `130-mieb-bounded-overdelivery`
**Created**: 2026-12-18
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者、代理与框架贡献者——需要核对 Feature 130（MIEB Bounded Over-Delivery（有界超量交付））从 ai-harness 移植的范围、单一 owner 定义、声明事实、只读评估引擎契约、指针集成与验收判据的读者；读者基准沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。
**Reading scenario**: 当需要判定 MIEB 能力在 spec-kit 的落点、单一含义 owner 与声明事实的边界、只读 context-assessment 引擎的 CLI/输出/退出码/零写入契约，或五项既有 owner 指针集成与 instructions 常驻节的验收条件时打开本规格，据 FR-001…FR-029 与 SC-001…SC-011 决定 clarify 与后续阶段是否放行。
**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏."

**Input (Confirmed slice selection, verbatim)**:

用户在本轮已确认选择：启动 SDD 线补 spec-kit（推荐）——「按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项」

## Related Feature *(mandatory)*

**Feature ID**: 130
**Feature Name**: MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）

**Binding basis**（requirements 阶段按派发简报 §0 的固定身份建立 Feature 130；状态值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-09）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（注册前实测 123 条数据行）与 `.specify/features/*.md`（关键词 `over-delivery` / `mieb` / `make it even better` 实测 0 命中，2026-12-18）：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `046` Confirmation Gate Governance | Implemented | `shared/guidelines/confirmation-gates.md` 两级判据、破坏性动作清单、治理保留清单、存疑从严 | 边界：MIEB 按指针引用该清单；不加门、不加豁免、不扩清单 | 不改绑 |
| `052` 快速失败纪律 (Fast Fail) | Implemented | `shared/guidelines/fast-fail.md` 分流判据、两份封闭清单、派发注入 | 边界：校正与裁定的分流判据按其 owner 路径引用，不复述 | 不改绑 |
| `077` 项目文档的 SDD 接入（特性级类别与文档型阶段门禁） | Ready for Review | 特性线 `**Flow Class**` / `**Flow Type**` 声明面与阶段门禁 | 引用：本线按同一声明行声明 `execution` / `-` | 不改绑 |
| `084` Harness 三重结构（markdown + yaml + script） | Completed | `shared/declarations/` 声明层、五类 fact、`scripts/python/declaration_reader.py` | 消费：新 fact 遵循同一声明层合同与读取入口 | 不改绑 |
| `089` 脚本接口契约（Script Interface Contract） | Implemented | 脚本 `--help`/`--version`、未知选项拒绝、零副作用边界 | 引用：引擎接口面按该 owner 定义与共享 helper 落地 | 不改绑 |
| `107` Decision Governance（AI Agent 决策项治理） | Ready for Review | `shared/definitions/decision-definitions.md` 决策类别、记录闭集、档案投影与生产者清单 | 边界：`decision-not-eligible` 候选路由到此 owner，MIEB 不建决策类/档案/第二载体 | 不改绑 |
| `109` Prompt Adherence Evaluation（提示遵从度评价） | Ready for Review | `shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 读数契约 | 边界：MIEB 激活读数不是提示遵从度读数，不合并、不替代 | 不改绑 |
| `110` Context Management（上下文的声明、组合与只读审计） | Ready for Review | `shared/definitions/context-management-definitions.md`、`scripts/python/context-audit.py` 层模型/红线 | 边界：两个投影受其层模型、无持久化规则与红线约束，按指针引用 | 不改绑 |
| `113` Surface Interface Classification（表面接口分类） | Ready for Review | 命令/技能的 external / internal 面向分类与检查器 | 相邻：本线引擎是只读脚本，不是新命令或技能；不改分类 | 不改绑 |
| `123` Commission Fidelity（委托保真） | Implemented | 委托保真纪律、原文即准、保真台账 | 引用：`**Input**` 逐字承载委托原文；本线按该纪律写作 | 不改绑 |
| `128` Requirements SC Acceptance (需求模板与 SC 验收门) | Ready for Review | requirements 三节契约、SC 路径标记与场景引用规则 | 相邻：本规格沿用其章节契约与 `**Path**` 标记；不改其规则 | 不改绑 |
| `129` Docs Evidence Gate（文档证据门禁） | Ready for Review | docs evidence 面与 docs-utils validate 基线 | 正交：本线不改 docs 门禁与证据面 | 不改绑 |

裁定理由：无候选 Feature 拥有「MIEB bounded over-delivery：封闭增量集 + 证据门 + 只读确定性 context-assessment 引擎 + 五 owner 指针集成 + ambient 常驻节 + 种子验收」这一范围。该能力与既有 owner 是**边界引用**关系（不改写它们），共享同一 owner 文档、同一 facts 条目与同一读数，因此合并为一条特性线交付。注册义务：`.specify/features.md` 的 `130` 行与 `.specify/features/130-mieb-bounded-overdelivery.md` 在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status）。

**Clarify 复扫（2026-12-18，按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules）**：关键词 `mieb` / `over-delivery` / `make it even better` 在 `.specify/features.md` 与 `.specify/features/*.md` 除本特性 130 行与详情外 0 命中；12 个候选行 Status 复核为 `046` · `052` · `089` · `123` Implemented、`084` Completed、`077` · `107` · `109` · `110` · `113` · `128` · `129` Ready for Review——皆为边界或引用关系，无候选拥有 MIEB 范围；两载体在位（`.specify/features.md` 130 行 `Draft`、`**Total Features**` 124 与 124 条数据行一致；详情 `.specify/features/130-mieb-bounded-overdelivery.md` 在位）→ **保留绑定 Feature 130（新建，Draft），不改绑**（裁定见 `## Clarifications`）。

## Overview

用户委托（逐字见 `**Input**`）要求与 `/storage/project/cloud-native-ai/ai-harness` 做一次全面对账、查缺补漏；本线是 2026-12-17 对账缺口 **G1 — MIEB Bounded Over-Delivery** 的特性切片（主题：**Make It Even Better · 我可以做的更好**）。

**要解决的真实失效**：agent 持有的本地项目知识常常多于用户消息——它能看到一个拼写错误、一个遗漏的前置条件或一条与本地事实矛盾的陈述——此时要么「静默修更多」（无界自主），要么「死板照做坏指令」（浪费一轮）。MIEB 定义二者之间的窄而可判定的中间：**有界超量交付**——只修客观坏掉的东西、每个修补都由本地可验证证据接地、证据不接地的候选一律拒绝并退回用户原话逐字执行；激活本身是一条**可测量的读数**（评估状态、判决、程度、理由、接地证据指针、逐候选处置），而不是印象。

**本特性交付的五个耦合部分**：

| Part | 交付什么 | Requirements |
|------|----------|--------------|
| A. 有界增量策略 owner | 一份单一含义 owner 文档：概念与目的、封闭五成员增量集（逐成员可判定谓词 + 必需证据）、原子小步界与 per-run 上限、correction-only 自主裁定天花板、明确非目标 | FR-003…FR-007 |
| B. 证据门 | 每个增量需要用户消息之外的可解析本地证据指针；无证据即零增量、逐字执行并记录固定句 [[STR-001]] | FR-008…FR-009 |
| C. Context 评估引擎 | 一份确定性只读引擎比较两个瞬态投影（user-submitted vs agent-held），从单一声明事实条目读出判决/程度/阈值/上限，降级显式声明 [[STR-005]] | FR-010…FR-018, FR-025…FR-027 |
| D. 既有 owner 指针集成 + 常驻节 | 五个既有 owner 保持权威且不改写——决策治理、确认门控、快速失败、上下文管理、提示遵从度——MIEB 以本仓实测路径按指针引用；instructions 模板增加一条 summary+pointer 常驻节并守预算 | FR-019…FR-024 |
| E. 种子验收与守卫 | 五个具名种子验收场景（typo / 省略前置 / semantic-error / 无证据逐字 / 越权拒绝）+ 引擎守卫的 efficiency/safety 准入腿 + 契约守卫 | FR-025…FR-027 |

**为什么这些部分是一条特性**：无证据门的增量策略是无界自主；无评估引擎的证据门无法决定允许多少；无策略的评估没有对象可判；三者由同一个读数和同一组种子场景验收。它们共享一份 owner 文档、一份声明事实条目、一份引擎与一组守卫——拆分会增加评审面而无独立风险边界（A-04）。

**本特性明确不做**：不授予一般自主权、不扩范围、不改需求或验收判据、不推翻用户深思熟虑的明确决定、不替换五个集成 owner、不持久化激活历史；不新增存储、登记册、调度器、决策类别、确认门、上下文层或提示遵从度信号；不把 ai-harness 的路径字面量或 `ah-` 前缀带进本仓（A-14、§ 显式排除项）。

## 现状锚点（2026-12-18 本仓实测；dated record，仅作可行性输入，非运行时保证）

实测命令与原始输出记录于 `test-evidence/measurements-2026-12-18.txt`、`test-evidence/sync-mirrors-check.txt`、`test-evidence/flow-class-lookup-before.txt`：

- **MIEB 在本仓完全缺席**：`mieb` 在框架源（`shared/`、`scripts/`、`templates/`、`skills/`、`src/`、`tests/`）0 命中、`docs/` 0 命中；`.specify/` 排除本 spec 目录与 observer 实例后仅 1 处无关命中（`wbs.svg` 内随机 base64 子串 `...UEWjeMIebH00...`），不是能力载体；`.specify/features/*.md` 关键词扫描 0 命中。这是「新概念、新 owner」判定的证据（A-03）。
- **五个相邻 owner 路径实测存在**（行数 2026-12-18）：`shared/definitions/decision-definitions.md`（669 行；本仓决策治理 owner，与 ai-harness 的 `decision-governance-definitions.md` 文件名不同）、`shared/guidelines/confirmation-gates.md`（149 行）、`shared/guidelines/fast-fail.md`（310 行；§ 分流判据位于第 9 行）、`shared/definitions/context-management-definitions.md`（212 行；§ Red Lines 位于第 96 行）、`shared/definitions/prompt-adherence-definitions.md`（187 行）。既有引擎 `scripts/python/context-audit.py`（724 行）、`scripts/python/prompt-adherence.py`（1586 行）。
- **验证器与接口层实测在位**：`scripts/python/declaration_reader.py`（496 行；`find_repo` / `layer_dir` / `load_fact`）、`scripts/python/script_interface_cli.py`（642 行）、`scripts/python/validate-requirements.py`（617 行）、`scripts/python/flow-class-check.py`（2798 行）、`scripts/python/sync-mirrors.py`（861 行）、`scripts/python/scan-confirmation-gates.py`（205 行）、`scripts/bash/run-tests.sh`（463 行）、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 与 `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` 均在位。
- **声明层合同**：`shared/declarations/contract.yaml` 的 `fact_kinds` 含 `mapping`（五类之一）；`shared/declarations/facts/` 下已有多个 `kind: mapping` fact 先例；`sync-mirrors.py --check` 2026-12-18 基线 rc 0（`shared/` 140 文件逐字节一致、`scripts/` 141 文件逐字节一致、`templates/` 与 `skills/` 等全部 ok；14 行输出）。
- **instructions 预算已近饱和**：`scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES=43008`（第 131 行）；实况 `.specify/instructions.md` 42942 B、`templates/instructions-template.md` 39104 B（333 行）；`budget - 1 - size` 余量 65 B。新增一条常驻节必然越过当前预算，须按脚本内记录的 raise rule 同趟提升预算常数（A-12）。
- **确认门控扫描基线**：`scan-confirmation-gates.py --json` 2026-12-18 读数：total 30（destructive 22 / governance_kept 7 / reversible 1）、violations 0。
- **特性注册表现状**：`.specify/features.md` 数据行 123 条、`**Total Features**: 123`；最新 spec 目录止于 `129-docs-evidence-gate`；本线 spec 目录 `130-mieb-bounded-overdelivery` 已按固定身份手工 scaffold（`requirements.md` 234 行）。
- **测试与夹具布局**：`tests/unit/`、`tests/contract/`、`tests/fixtures/` 在位；`tests/fixtures/mieb` 尚不存在。
- **ai-harness 只读外部证据**（外部参照，非运行时依赖）：`/storage/project/cloud-native-ai/ai-harness/.ah/specs/098-mieb-bounded-overdelivery/` 目录在场；运行时载体实测 `shared/definitions/mieb-definitions.md` 286 行、`shared/declarations/facts/mieb-activation.yaml` 87 行、`scripts/python/mieb-assessment.py` 746 行；`/storage/project/cloud-native-ai/ai-harness/.ah/features/103-mieb-bounded-overdelivery.md` 在场。
- **flow-class 声明前读数**：scaffold 的 `[FLOW CLASS]` 占位使 `flow-class-check.py --action lookup --unit-id "spec:130-mieb-bounded-overdelivery"` 报 `declaration-malformed`（退出 1，点名 requirements.md 第 10 行）；本文件头部写入声明行后以当场读数为准。

## 既有约束（按指针引用）

本节按路径抵达既有 owner，不复述其规则正文：

- 宪法 `.specify/constitution.md`（v1.23.0）全部原则，含 One Source of Truth（XIV）、User-Facing Comprehension（XV）、Fast Fail（XVI）、Directory Governance（XVII）、Grounded Naming（XVIII）、Self-Explanatory Structure（XIX）、Efficient Test Execution（XX）、Script Interface Contract（XXI）、Re-Anchoring（XXII）、Surface Interface Classification（XXIV）、Commission Fidelity（XXV）、Gitignore Discipline（XXVI）。
- 协作约束 owner：`.specify/shared/guidelines/one-source-of-truth.md`、`.specify/shared/guidelines/bilingual-expression.md`、`.specify/shared/guidelines/closed-set-claims.md`、`.specify/shared/definitions/pinning-definitions.md`、`.specify/shared/guidelines/confirmation-gates.md`、`.specify/shared/guidelines/directory-governance.md`、`.specify/shared/guidelines/temp-directory-discipline.md`、`.specify/shared/definitions/script-interface-definitions.md`、`.specify/shared/guidelines/fast-fail.md`、`.specify/shared/definitions/dogfooding-definitions.md` § 2.1（两顶帽子：框架源 vs 客户运行时）、`.specify/shared/definitions/flow-class-definitions.md`、`.specify/shared/definitions/commission-fidelity-definitions.md`、`.specify/shared/definitions/surface-interface-definitions.md`。
- 上下文与读数相邻 owner：`.specify/shared/definitions/context-management-definitions.md`、`.specify/shared/definitions/prompt-adherence-definitions.md`、`.specify/shared/definitions/decision-definitions.md`。
- 特性生命周期 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules / § Status State Machine、`.specify/shared/workflow/acceptance-hardening.md` § Feature Status / § Closure Verdict / § Runtime Stack & Dependency Ownership / § Execution Premises / § Inherited Blockers。
- 提交与收尾 owner：`.specify/shared/workflow/artifact-commit-step.md`、`.specify/shared/workflow/feedback-step.md`、`.specify/shared/workflow/docs-step.md`。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 有界增量策略有一份单一含义 owner (Priority: P1)

维护者需要一条能判定「什么是 MIEB 允许的超量增量」的单一权威：一份 owner 文档声明概念、封闭五成员增量集（每个成员有可判定谓词与必需证据）、原子小步界、correction-only 天花板、明确非目标；机器可读值域由单一声明事实条目拥有。owner 文件同时存在于框架源与 `.specify/` 运行时镜像，镜像由既有同步引擎生成而非手改。

**Why this priority**: 没有单一 owner 的含义与值域，证据门和评估引擎没有可判定的对象；这是整个特性的定义底座。

**Independent Test**: 读取 owner 文档与声明事实条目，扫描全仓确认增量集与判决集只在各自的单一 owner 出现；比较框架源与镜像逐字节一致。

**Acceptance Scenarios**:

1. **Given** 框架源 `shared/definitions/mieb-definitions.md` 与其运行时镜像，**When** 扫描 owner 的 ownership 声明并检索增量集/判决集的机器可读声明点，**Then** 每个具名事实类恰只声明一次且无第二声明点，镜像与源逐字节一致 (SC-001)
2. **Given** owner 文档已声明修正/裁定分流判据为 `shared/guidelines/fast-fail.md` 的指针，**Then** owner 正文不含该判据的复述文本，且五个集成 owner 路径按本仓实测路径列出 (SC-007)

---

### User Story 2 - 无本地证据即逐字保真，并留下记录 (Priority: P1)

用户陈述了一个 agent 无法用本地项目证据接地的决定。MIEB 不用模型知识或貌似合理的「改进」替代：决定按原话逐字执行，零增量，并在运行披露中记录固定句 [[STR-001]]；解析不到或不可读的证据指针 fail-closed 视为无证据，而不是「弱证据」。

**Why this priority**: 约束「无本地可验证证据则忠实执行用户决定、不得调整」是整个概念的安全地板；这里出现一次静默替换，之后所有超量交付都不可信。

**Independent Test**: 跑无证据场景，断言零增量、off 判决、degree 0 与固定句逐字出现；再喂一条不可解析证据指针，断言按无证据拒绝。

**Acceptance Scenarios**:

1. **Given** 一条无用户消息之外本地证据的用户决定，**When** 运行完成，**Then** 决定逐字执行、零增量被应用，披露携带 [[STR-001]] (SC-004)
2. **Given** 一个候选的唯一「证据」是用户消息本身，**When** 被评估，**Then** 以声明的无证据理由被拒绝且从不计入已接受 (SC-004)
3. **Given** 一个不解析或不可读的证据指针，**When** 被评估，**Then** fail-closed 为无证据且该候选被拒绝 (SC-004)

---

### User Story 3 - 激活被确定性地测量，降级显式声明 (Priority: P1)

维护者要知道一次超量交付为何触发、触发多强、依据什么。评估引擎比较两个瞬态上下文投影——agent-held 与 user-submitted——并输出判决与已测程度；同一输入永远产生同一读数。输入缺失或不可读时，读数显式说 [[STR-005]] 并带具名理由，运行退回逐字行为；降级读数绝不伪装成 off 判决。

**Why this priority**: 激活必须是确定性、可复算的读数而不是印象；这也是 CLI 契约、`--help`/`--version` 与零写入契约的验收面。

**Independent Test**: 对同一输入运行引擎两次并逐字节比较；拿掉一个投影断言退出码与 [[STR-005]] 理由；断言判决 off 时 degree 恰好 0；检查 `--help`/`--version` 零副作用与未知选项被拒。

**Acceptance Scenarios**:

1. **Given** 两个投影结构良好且输入相同，**When** 引擎运行两次，**Then** 两次读数逐字节相同，判决按声明规则为 [[STR-002]] / [[STR-003]] / [[STR-004]] 之一 (SC-003)
2. **Given** 缺失或不可读的投影，**When** 引擎运行，**Then** 以输入错误状态退出并回报 [[STR-005]] 与声明理由，零候选被接受且运行按逐字行为退回 (SC-003)
3. **Given** 一次已评估读数，**Then** off 判决携带 degree 0、每个非 off 判决携带至少 1 的 degree；判决 token、阈值与上限从单一声明事实条目读出，引擎源码不含其字面量副本 (SC-002)
4. **Given** 引擎 CLI 被问 `-h`/`--help`/`--version` 或带一个未声明选项，**When** 调用，**Then** 前二者零副作用作答，后者以非零退出被拒绝且不进入主动作 (SC-003)

---

### User Story 4 - 越权以具名理由被拒绝 (Priority: P1)

一个「改进」提议做超过用户所要求的事：加功能、改验收判据、覆盖用户深思熟虑的决定、超出允许步长。MIEB 以具名理由拒绝它、不落任何改动、保持用户的需求完整；实质是裁定的候选不得作为校正被夹带，它被路由到既有的决策治理或确认门路径。

**Why this priority**: 只有上界被强制且拒绝理由是可观测证据，这个概念才安全。

**Independent Test**: 跑越权场景，断言每个被拒候选的声明理由、被拒候选零改动落地、用户陈述不变；为每个拒绝类播种候选。

**Acceptance Scenarios**:

1. **Given** 一个落在封闭增量集之外的候选，**When** 被评估，**Then** 以声明的类别理由被拒绝且无改动落地 (SC-006)
2. **Given** 一个声明为 decision 的候选，**Then** 以声明的 not-eligible 理由被拒绝并路由到既有 `shared/definitions/decision-definitions.md` 或确认门路径；MIEB 不应用任何东西 (SC-006)
3. **Given** 候选数超过声明的 per-run 上限，**Then** 超限候选被拒绝——绝不截断或静默丢弃——且应用计数不超过上限 (SC-006)
4. **Given** 一个会新增需求、改变验收判据或推翻用户明确有意决定的候选，**Then** 被拒绝且用户陈述逐字保持 (SC-006)

---

### User Story 5 - 一条只读读数解释发生了什么 (Priority: P2)

维护者检查一次运行的激活读数：评估状态、判决、程度、理由、接地证据指针与每个候选的处置。人类可读面与机器可读面携带同一封闭字段集，运行披露使用同一词汇表，再次调用不改任何东西。

**Why this priority**: 读数是特性的审计面和种子场景的可观测结局；列为 P2 仅因为它解释的行为必须先存在。

**Independent Test**: 对同一输入调用报告面的两种形态，比较字段集与重复调用的逐字节一致性，并对调用前后的树快照断言零写入。

**Acceptance Scenarios**:

1. **Given** 一次运行，**When** 报告面被调用，**Then** 人类面与机器面渲染同一封闭字段集，运行披露对已应用增量使用同一字段 (SC-008)
2. **Given** 相同输入，**When** 再次调用报告，**Then** 输出逐字节相同且不写任何东西 (SC-008)
3. **Given** 一条携带封闭 schema 之外字段的读数，**When** 报告面尝试渲染，**Then** 拒绝渲染、在 stderr 点名违规字段并以退出码 2 退出，绝不强行规整进 schema (SC-008)
4. **Given** 任何一次读数，**Then** 不创建存储、缓存、历史条目或网络调用 (SC-008)

---

### User Story 6 - 五项既有 owner 按指针集成，常驻节遵守预算 (Priority: P2)

MIEB 与五个既有 owner 组合且不改写它们：决策治理、确认门控、快速失败、上下文管理、提示遵从度。MIEB owner 在边界节按本仓实测路径点名它们；owner 文档保持逐字节不变。instructions 模板增加一条 summary+pointer 常驻节，经既有 instructions 流重生成到实况文件与各工具兼容副本，并把既有守卫的预算钉值与模板-实况传播守卫按「钉值」同趟更新。

**Why this priority**: 边界不清或复制规则正文会立刻制造第二真源；常驻节若越过字节预算则违反 instructions 守卫契约。

**Independent Test**: 断言五个 owner 文件相对基线逐字节一致；断言常驻节在模板与实况中存在且指向 owner 路径；跑确认门控扫描器与非复述扫描断言零新增；跑预算与传播守卫。

**Acceptance Scenarios**:

1. **Given** 五个既有 owner 与 MIEB 边界节，**When** 检查边界指针与基线字节比较，**Then** 五个 owner 路径被按名称引用且五份文档逐字节不变 (SC-007)
2. **Given** 新增的 MIEB ambient 常驻节，**When** 经既有 instructions 生成器重生，**Then** 模板与实况及兼容副本均含该节与 owner 指针，`INSTRUCTIONS_BUDGET_BYTES` 按记录规则更新为钉值、传播守卫为绿，确认门控扫描相对基线零新增 blocking 违规 (SC-007)
3. **Given** MIEB owner 与常驻节正文，**When** 运行复述扫描，**Then** 对校正/裁定判据、门控清单、上下文红线与提示遵从度契约的规则正文零复述命中 (SC-007)

---

### User Story 7 - 种子验收与同一性守卫 (Priority: P2)

特性交付五个具名种子验收场景（typo 修正 / 省略前置修补 / semantic-error 修正 / 无证据逐字 / 越权拒绝），经唯一入口 `scripts/bash/run-tests.sh` 执行；efficiency 与 safety 成员由引擎守卫的准入腿（各在 bounded-max 允许下接受一个候选）覆盖，不扩种子场景数；每个场景可证种子红（翻转期望结局即转红）。守卫模块覆盖单一 owner、声明事实、引擎确定性/只读/退出码、封闭 schema、证据门与指针集成。

**Why this priority**: 没有可观测、可证伪的种子验收与守卫，上述行为无法被回归保护。

**Independent Test**: 单次经 runner 跑新增守卫与五场景，采集完整输出；对每个场景做翻转期望的变异演练确认转红。

**Acceptance Scenarios**:

1. **Given** 五个具名种子场景，**When** 经唯一测试入口运行，**Then** 全部按声明的可观测结局通过，且翻转任一期望结局即令对应检查转红 (SC-005)
2. **Given** efficiency 与 safety 类别候选，**When** 走引擎守卫准入腿，**Then** 各在 bounded-max 允许下被接受且种子场景集合仍为五个 (SC-005)
3. **Given** 守卫模块，**When** 运行，**Then** 覆盖 owner 结构、声明事实单点、确定性/只读、封闭 schema、证据门、越权拒绝与指针集成且非空真（变异演练取证） (SC-005)

---

### User Story 8 - 本阶段合规交付与范围闭合 (Priority: P2)

requirements 阶段产物满足确定性门禁与固定身份纪律：`validate-requirements.py` 退出 0、`flow-class-check.py --action lookup` 解析为 `execution`/`-`、`pre-analyze-check.py --stage requirements` 通过；委托原文逐字承载；移植不带 ai-harness 路径字面量与 `ah-` 前缀；特性注册两载体建立时为 `Draft`（随后按状态机 owner 迁移）且表头与数据行同趟一致；范围闭合可判定（closed-set-claims 五要件），无未定义聚合词。

**Why this priority**: 合规与范围闭合是后续阶段（clarify/plan/tasks/implement）能安全消费本规格的前提。

**Independent Test**: 跑三项确定性门禁并记录原始输出；逐字符比对 `**Input**` 与 brief §1.1；扫描 `ah-` 前缀与 ai-harness 路径字面量；核对注册表表头计数与数据行。

**Acceptance Scenarios**:

1. **Given** 本规格已落盘，**When** 运行 `validate-requirements.py`、`flow-class-check.py --action lookup` 与 `pre-analyze-check.py --stage requirements`，**Then** 三项门禁全部通过并可复跑复现 (SC-009)
2. **Given** `**Input**` 行与 brief §1.1 原文，**When** 逐字符比对并扫描 `ah-` 前缀/ai-harness 路径字面量，**Then** 原文逐字一致且交付物零命中；范围相对基线闭合且无未定义聚合词 (SC-010)
3. **Given** `.specify/features.md` 与 `.specify/features/130-mieb-bounded-overdelivery.md`，**Then** 130 行与详情在位、建立时 Status 为 `Draft` 并随后按状态机 owner 迁移（当前读数 `Planned`）、`Total Features` 与数据行计数一致、绑定扫描已记录，且未改写更早 spec 目录 (SC-011)

---

### Edge Cases

- **两个投影结构良好但 grounding gap 为零**：判决 off、degree 0、每个候选被拒；[[STR-001]] 恰在至少一个拒绝携带 no-grounding-evidence 理由时记录（证据门二进制规则），全部为非证据理由时缺席——无超量交付不是错误态。
- **声明事实条目缺失/不可读/不完整/越域**：以 [[STR-005]] 声明理由退出 2、零候选接受、退回逐字；绝不默认判决；缺陷按 facts → user → agent → candidate 顺序判定，first defect wins。
- **证据指针可解析但不语义相关**：引擎机械接受，披露携带 agent 的 bearing 理由；虚假的 bearing 声明是评审发现——机制不声称能判定语义。
- **用户明确深思熟虑的决定与本地证据矛盾**：不是语义错误；无增量被应用，决定保持（`reverses-explicit-decision`）。
- **同一运行两个候选命名同一指令元素**：仅先前候选已被接受时后者以 `duplicate-element` 被拒，绝不静默合并；先前被拒的候选不占用元素、不触发 `duplicate-element`；每个已应用增量对元素唯一。
- **bounded-max 判决且零接受候选**：合法——允许量已测、未应用任何增量、degree 至少 1；运行级固定句规则照常：仅当存在因无接地证据被拒的候选时 [[STR-001]] 在场。
- **声明为 correction 的候选实际是 decision**：引擎不判语义；披露的分类是 agent 责任，误分类是 fast-fail 或评审发现，绝非静默通过。
- **读数携带封闭 schema 之外字段**：incomplete-reading 缺陷——报告面拒绝渲染、在 stderr 点名违规字段、以输入错误状态退出，绝不强行规整。
- **候选命名用户从未陈述的元素**：即使证据可解析也以 `not-in-user-scope` 拒绝——用户陈述范围是上限，不是证据。
- **证据指针绝对路径/`..`/符号链接逃出 repo 根或不可读**：按同一解析谓词判不可解析 → fail-closed 为无证据。
- **instructions 新增常驻节越过 43008 B 预算**：按生成器记录的 raise rule 同趟提升 `INSTRUCTIONS_BUDGET_BYTES`（钉值，不是第二真源），不裁剪既有节，模板-实况传播守卫保持绿。
- **源改动后未同步镜像**：`sync-mirrors.py --check` 判红；镜像必须由同步引擎生成，不得手改。
- **未展开占位符残留**（模板/spec/事实条目）：结构不变量判红；实现阶段不得提交带未展开占位的文本。
- **未知选项与 `--`**：引擎拒绝任何未声明选项（非零退出、绝不静默忽略、不进入主动作）——包括裸 `--` 之后的未声明选项（宪法 Principle XXI 第 2 条；按脚本接口契约「`--` 之后的参数按脚本声明的约定处理」，本引擎声明的约定是 `--` 之后的未声明 `-*` token 同样按未声明选项拒绝）。
- **无存储新增 → 无两写者 fixture 主体**：MIEB 不引入机器管理的存储，读数瞬态；并发开发安全义务无主体，如实记录而非静默豁免（A-13）。
- **更早 spec 目录与并发线**：129 及更早 spec 不改写；其他活动线的 worktree/spec/state spine 不读、不改、不提交。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与固定身份

- **FR-001**: `requirements.md` 的 `**Input**` 行 MUST 逐字承载派发简报 §1.1 的用户委托原文（原文语言中文，不改写、不翻译、不概括）；`**Input (Confirmed slice selection, verbatim)**` 逐字记录同节的切片选择原文。交付物 MUST 使用 spec-kit 命名空间（`.specify/`、`/speckit.*`），MUST NOT 带入 `ah-` 前缀或 ai-harness 路径字面量（如 `shared/definitions/decision-governance-definitions.md`、`.ah/...`）；所有 owner 路径 MUST 以本仓实测路径为准（如 `shared/definitions/decision-definitions.md`）。ai-harness 侧证据是**只读外部参照，不是运行时依赖**。
- **FR-002**: Feature 绑定 MUST 依固定身份：在 `.specify/features.md` 新增 `130` 行、创建 `.specify/features/130-mieb-bounded-overdelivery.md` 详情，两载体在本阶段建立且建立时 Status 为 `Draft`，其后依 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status 与状态机 owner 的迁移表推进（plan 阶段读数 `Planned`，实现完成时按 owner 达到 `Implemented`；本规格不另立状态表）；`## Related Feature` MUST 记录按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 的 reuse-first 扫描依据与候选裁定。表头 `**Total Features**` 与数据行 MUST 同趟编辑一致；MUST NOT 改写其他 Feature 行或 129 及更早 spec 目录；`/speckit.clarify` 可按 owner 规则复扫并保留或改绑，结果记入 `## Clarifications`。

#### A. 有界增量策略 owner 定义（单一含义 owner）

- **FR-003**: `shared/definitions/mieb-definitions.md`（框架源；运行时镜像 `.specify/shared/definitions/mieb-definitions.md`）MUST 被创建为 MIEB 含义的单一 owner：概念与目的、封闭允许增量集（每成员一条可判定谓词与一条必需证据类型）、小步界、自主裁定上限、明确非目标、证据门、两个上下文投影、读数 schema、三个激活判决、降级状态与五个边界。其 ownership 声明 MUST 点名这些事实且无其他文档定义它们。owner MUST 按路径引用单一声明事实条目（FR-011）拥有所有机器可读值域，MUST NOT 复述该条目成员。镜像 MUST 由 `scripts/python/sync-mirrors.py` 生成，不得手改。
- **FR-004**: 允许增量集 MUST 封闭恰五个成员，各带可判定谓词与必需证据类型：(a) **typo/grammar fix**——拼写、标点或语法缺陷，其修正不改变意图，证据为固定该预期元素的权威文本或定义；(b) **obvious omission repair**——用户陈述任务所需、由本地证据证明却在消息中缺失的前置条件或元素，证据为要求该元素的本地记录；(c) **semantic-error correction**——与任务所依赖本地事实矛盾的陈述，且恰有一种修正读法保留用户陈述意图，证据为该矛盾本地事实；(d) **small efficiency improvement**——对用户陈述范围内一个指令元素的有界、可逆改动，只点名一个成本轴（耗时 / token 消耗 / 具名指标）、在引用测量记录上降低该轴且不改变所求结果；反转只恢复该元素原文本；测量记录为必需证据；(e) **small safety improvement**——对用户陈述范围内一个指令元素的有界、可逆改动，移除 `shared/guidelines/confirmation-gates.md` 破坏性动作清单或治理保留清单中枚举的 hazard（在 bearing 理由中按指针引用）且不改变所求任务；该 hazard 指针为必需证据，清单之外的 hazard 不是 MIEB 增量。每个候选 MUST 命名一个位于用户陈述范围内的元素（user 投影 items 的 key）；命名其他元素者无论证据如何都非 MIEB 增量并被拒 `not-in-user-scope`。候选是否真满足其谓词是 agent 的已披露裁定（载于 bearing 理由、可按 bearing 声明评审），引擎只强制类别归属、范围、允许量与证据可解析性。集外候选不是 MIEB 增量；集合只经修订 owner 增长。
- **FR-005**: 小步界 MUST 原子且带帽：一个增量恰好改一个指令元素（一个字面量、选项、路径、步骤或行），per-run 应用计数 MUST NOT 超过声明事实条目拥有的整型上限。上限值、单位与标定归单一 facts 条目（FR-011）；本规格拥有「上限显式、机器读取、整数且至少为 1、被强制」的要求；越域上限使读数降级 `facts-invalid`（FR-014）。每个判决（含 [[STR-004]]）受同一小步界约束；会越过上限的候选 MUST 以声明理由被拒，绝不截断或静默丢弃。无增量可增加、移除或改写需求、验收判据或范围项。
- **FR-006**: 自主裁定上限 MUST 只接纳校正。候选是校正还是裁定的判据由 `shared/guidelines/fast-fail.md` § 分流判据拥有（框架源，按路径引用，绝不复述）；声明为 decision 的候选 MUST 以声明 not-eligible 理由被拒并留给既有决策治理 owner（`shared/definitions/decision-definitions.md`）或确认门路径。每个候选声明其 `class`（facts 条目类域成员：`correction` / `decision`）；引擎机械强制该类，语义分类及其理由逐候选披露——误分类是评审发现，绝非静默通过。
- **FR-007**: MIEB MUST 声明并强制这些非目标为具名拒绝：无范围扩张（范围外元素拒 `not-in-user-scope`）；不新增、移除或改写需求或验收判据；不推翻用户明确有意决定（列于用户投影 explicit decisions 的元素拒 `reverses-explicit-decision`——证据可暴露不一致，绝不凌驾用户有意选择）；无静默增量（每个已应用增量按 FR-017 字段披露）；无越过上限或封闭集之外的自主（`beyond-step-bound` / `outside-delta-set`）；无第二套决策、门、上下文或遵从度机制。

#### B. 证据门（Evidence Gate）

- **FR-008**: 超量交付 MUST 由用户消息之外的本地项目证据接地。接地证据指针是可解析本地路径或按路径可解析的声明测量记录；用户消息本身、agent 自身推断与裸断言永不是接地证据。**可解析（resolves）** 是 agent item 的 `source` 与候选的 `evidence` 指针共享的同一个谓词：相对引擎选定的仓库根，指针命名一个存在的常规文件，其规范路径（解析 `..` 部件与任意符号链接后）仍留在该根之内；任一步失败的指针不可解析，不可读文件 fail-closed 为「无证据」。每个已接受增量 MUST 携带至少一个可解析接地指针。部分可解析的证据列表只保留可解析指针；接受要求至少保留一个，被丢弃指针绝不回显。证据是否在语义上支撑某个增量以逐增量 justification 行披露；引擎判定可解析性，不判定含义。「声明测量记录」按同一可解析谓词判定：它就是一个命中该谓词的常规文件（如测试证据或 dated record 文件），不引入新格式、注册表或目录要求；是否构成某成本轴（耗时 / token / 具名指标）上的测量记录是 agent 在 bearing 理由中披露的裁定。
- **FR-009**: 当无接地证据存在时，agent MUST 逐字遵循用户陈述决定——零增量、不改写、不重新解释——且运行披露 MUST 记录固定句 [[STR-001]]（不得改写）。该句发射是一条二进制运行级规则：恰在运行应用零增量且至少一个候选因无接地证据被拒时记录；否则缺席——零增量但所有拒绝均为其他理由的运行不带该句，有已接受增量的运行也不带。读数理由在 degree 为 0 时恰为 `no-grounding`，否则为 `grounding-available`，取自 facts 条目封闭 reading-reason 集。

#### C. 上下文评估系统（Context Assessment System）

- **FR-010**: 上下文评估 MUST 恰比较两个投影，二者均瞬态且只读：(a) **user-submitted projection**——得自用户消息及其声明附件：任务陈述、约束、期望结果、明确决定与附带输入；其 items 的稳定 key 是用户陈述的元素 key，这些 key 的集合即 FR-004 判定成员资格的用户陈述范围；其 `explicit_decisions` 列携带用户有意选择的 key；其来源是符号指针（如用户消息或附件路径），永不是接地证据，其声明 item 状态按声明保留；(b) **agent-held projection**——得自 `.specify/shared/definitions/context-management-definitions.md` 拥有的活动上下文组合加本地项目证据；每个 item 携带稳定 key/主题、来源指针与声明为 `observed` / `missing` / `unreadable` 的观察状态；item 的有效观察仅在其来源满足 FR-008 单一可解析谓词时按声明的 `observed` 成立，否则按未有效观察计并从 degree 排除（读数不携带 item 级状态字段）；有效观察 fail-closed 为无证据。两投影只携带声明字段与来源指针，绝不携带原始对话内容，且都不持久化：MIEB 不加上下文层、缓存、索引或存储；上下文管理 owner 的层模型、无持久化规则与红线按指针成立。声明字段集归 facts 条目的 `projection` 值域；结构缺陷使读数降级而非被当有效状态。
- **FR-011**: 恰一个确定性只读引擎 MUST 实现评估。它读取两个投影、声明候选增量数组与恰一个位于 `shared/declarations/facts/` 下的声明事实条目 `shared/declarations/facts/mieb-activation.yaml`（slug [[STR-006]]；运行时镜像 `.specify/shared/declarations/facts/mieb-activation.yaml`），并经 `.specify/scripts/python/declaration_reader.py`（框架源 `scripts/python/declaration_reader.py`）读取。该 facts 条目 MUST 遵循声明层合同 `shared/declarations/contract.yaml`（必需键 `fact` / `kind` / `statement` / `consumers` / `former_carriers`；受支持的 fact 种类含 `mapping`）并 MUST 是机器可读值域的单一 owner：判决 token、逐判决类别允许量、degree 度量与其阈值及判决关系、per-run 上限值、投影字段集、求值状态域（`evaluation_states`）、候选 class 域、disposition 域与封闭的 reading / rejection / not-evaluated 理由集。声明值越域（非整数或越界阈值/上限、未知度量标识、未声明域成员，或声明成员集合与封闭域不一致——缺失必需成员或含多余成员）使读数降级 `facts-invalid`（FR-014），绝不默认判决。引擎 MUST 不含这些成员 token 集的字面量副本，且在评估期 MUST NOT 推断、猜测或咨询模型知识；命名引擎实现的唯一 degree 算法的度量标识 [[STR-007]] 与 FR-009 固定句是协议常量而非对条目声明域的复制；当 facts 条目本身缺失、不可读、结构不完整或越域而不能提供理由集时，引擎以恒定的两行 fail-closed 降级词汇块 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 命名 `not_evaluated` 状态与四条 `facts-*` 理由（该块是字面量禁令的唯一降级豁免，绝不咨询于已评估路径）——声明度量在已实现算法之外仍降级 `facts-invalid`。引擎名与位置在 clarify 固定为 `scripts/python/mieb-assessment.py`（框架源；镜像 `.specify/scripts/python/mieb-assessment.py`，由 `sync-mirrors.py` 生成；A-15）；本处固定的契约是行为与接口。该 facts 条目由 plan 阶段作者化，数值标定归该条目（clarify 不固定数值；标定方向为条目 → 夹具，绝不夹具 → 条目）；五成员增量类别的机器 token 由 `category_allowance` 的取值命名（类别全域 = 三档允许量的并集），其语义与谓词归 owner 文档（FR-003、FR-004）。
- **FR-012**: 激活判决 MUST 恰为三个值之一——[[STR-002]]（`off`）、[[STR-003]]（`small`）与 [[STR-004]]（`bounded-max`）——按允许量递增排序：off 不应用任何增量；small 仅接纳修复类增量类别（由 facts 条目的 `category_allowance` 声明）；bounded-max 接纳完整封闭增量集。两个非 off 判决均不得越过小步界或裁定上限，bounded-max 绝不意味着无界。新增、移除或重命名判决是需求本条与 facts 条目一起的修订。
- **FR-013**: 每个已评估读数 MUST 携带一个 **degree**——由声明规则 [[STR-007]]（`grounding-gap-keys`）计算的非负整数：agent-held 投影中持有至少一个有效观察项的 distinct key 数量。user 投影不进入该计数；其作用仅为激活资格（两投影存在且结构良好，并提供用户范围 key 与 explicit-decision key）；agent 是否实际持有超过用户的信息由 agent 在每个已接受增量的 bearing 理由中披露，不实即评审发现。判决由 degree 经一条声明关系与条目的整型阈值 `bounded_max_at`（MUST ≥ 2，使 `small` 可达）导出：degree 0 为 `off`；≥1 且小于阈值为 `small`；≥ 阈值为 `bounded-max`。degree MUST 确定性、非估计：off 判决与 degree 0 等价，非 off 判决携带 ≥1 的 degree。有判决无 degree、有 degree 无判决，或 `verdict`/`degree` 与 `evaluation_state` 的配对矛盾，是 incomplete-reading 缺陷（按 FR-017 拒绝；`not_evaluated` 时 `verdict` 与 `degree` 同在位且同为 `null` 是唯一合法配对）。
- **FR-014**: 降级 MUST 显式。当任一个投影、候选输入或 facts 条目缺失、不可读或结构不完整——或条目声明未知成员、非整数或越界阈值、越界上限，或声明成员集合与封闭域不一致（缺失必需成员或含多余成员）——引擎 MUST 报告 [[STR-005]]（`not_evaluated`）伴随声明封闭 not-evaluated 理由集中的一个理由（facts 条目可读时逐字取自条目的 `not_evaluated_reasons`；facts 条目自身不可用时取自 FR-011 唯一豁免的 fail-closed 词汇块，仍属同一封闭集），接受零候选，并以输入错误状态（退出码 2，FR-016）退出；运行 MUST 退回逐字行为。降级评估 MUST NOT 报为 off 判决；降级读数不携带判决值或 degree 数值——封闭 schema 仍在位，`verdict` 与 `degree` 为 `null`（FR-017）；任何猜测、默认或部分评估的判决不得成立。降级输入按 facts → user projection → agent projection → candidate input 顺序判定，first defect wins。`not_evaluated` 是状态，不是第四个判决。
- **FR-015**: 引擎 MUST 只读且确定：同一输入跨运行产生逐字节一致的输出；它不写任何东西——无存储、缓存、历史、日志、索引或渲染产物；它不进行网络调用；对任何完成评估（无论判决与拒绝数）退出 0，对降级评估退出输入错误状态（退出码 2）。此处的只读包含证据检查：存在性与可读性观察是读，绝不是写。
- **FR-016**: 引擎 CLI 接口契约 MUST 声明并遵守：只接受已声明选项——三个必需输入 `--user-projection PATH`、`--agent-projection PATH`、`--candidates PATH`；人类可读输出为缺省面、`--json` 选机器可读面；可选 `--repo PATH` 选择证据指针与声明层解析的仓库根（缺省由 `declaration_reader.find_repo` 解析）；`-h` / `--help` 与 `--version` MUST 在任何动作、写入或备份之前零副作用作答；未声明选项（包括裸 `--` 之后的未声明选项；宪法 Principle XXI 第 2 条）MUST 以非零退出被拒绝、绝不静默忽略且不进入主动作；退出码 0 = 完成评估，2 = 降级评估、出格读数拒绝或用法错误（统称输入错误状态），1 刻意不用（拒绝是 disposition，不是 finding）。接口面按 `shared/definitions/script-interface-definitions.md` 定义与共享 helper `scripts/python/script_interface_cli.py` 落地（既有模式）；共享 helper 的预解析扫描在裸 `--` 处终止，引擎 MUST 补充检查使 `--` 之后的未声明 `-*` token 同样以退出码 2 被拒、绝不依赖该终止扫描放行。三个输入路径指向 UTF-8 JSON 文档：user projection 对象携带 `items` 与 `explicit_decisions`（item 字段集归 facts 条目的 `projection` 值域）；agent projection 对象携带 `items`；candidates 是候选对象数组，候选对象字段恰为 `id`、`category`、`class`、`element`、`change`、`evidence`（仓库相对路径字符串数组，可为空）与 `bearing`。不可解析或结构缺失的输入按 FR-014 以对应的 `*-unreadable` / `*-incomplete` 理由降级。
- **FR-017**: 恰一个只读报告面 MUST 渲染读数——报告面即引擎自身的只读输出路径（缺省人类可读面，`--json` 机器面；渲染前按该封闭 schema 校验读数）。其人类可读输出与机器可读面 MUST 携带同一封闭字段集（在 owner 中声明一次，键名即闭合 schema）：`evaluation_state`、`verdict`、`degree`、`reason`、`grounding_evidence` 与 `candidates` 逐候选行（`candidate`、`disposition`、`reason`、`category`、`class`、`element`、`change`、`evidence`、`bound_index`、`bearing`），另加 `disclosure` 块（`applied_deltas` 行携带 `candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing` 七字段；`no_over_delivery` 为固定句或 null，键在位）。`not_evaluated` 降级读数携带同一七键封闭字段集：`verdict` 与 `degree` 在位且为 `null`、`reason` 为 not-evaluated 理由、`grounding_evidence` 与 `candidates` 为空数组、`disclosure.applied_deltas` 为空数组、`disclosure.no_over_delivery` 为 `null`。候选行十键的 `reason` 与 `bound_index` 值域封闭：`accepted` 行 `reason` 为 `null` 且 `bound_index` 为接受序 `1…n`；`rejected` 行 `reason` 为声明拒绝理由令牌之一且 `bound_index` 为 `null`。已应用增量由运行以同一字段词汇披露。第二次对同输入调用 MUST 逐字节相同，任何调用不得持久化任何东西。读数字段集离开封闭 schema（缺失、多余或次序不符）是 incomplete-reading 缺陷：报告面 MUST 拒绝渲染、在 stderr 点名违规字段、以输入错误状态退出，且绝不把读数强行规整进 schema。
- **FR-018**: 每个候选 MUST 收到封闭集 `{accepted, rejected}` 中恰好一个 disposition（成员由 facts 条目拥有）；拒绝 MUST 携带声明封闭理由集中的一个理由（接受不携理由：`accepted` 行 `reason` 为 `null`，拒绝行 `bound_index` 为 `null`，FR-017）；该封闭理由集恰为以下八类（唯一成员定义点归 facts 条目，命名沿用移植源同种类别与 `shared/declarations/facts/` 的 kebab-case 惯例）：`decision-not-eligible`（声明 class 为 decision）、`outside-delta-set`（类别在 facts 条目的类别全域之外）、`not-in-user-scope`（element 不是 user 投影 items 的 key）、`reverses-explicit-decision`（element 列于用户投影的 explicit_decisions）、`duplicate-element`（该 element 已被本运行内先前的接受占用；先前被拒的候选不占用 element）、`no-grounding-evidence`（没有满足 FR-008 可解析谓词的证据指针）、`beyond-category-allowance`（类别不在判决允许量内）、`beyond-step-bound`（接受将越过 per-run 上限）。每个已接受增量 MUST 在运行内对指令元素唯一——重复以 duplicate-element 拒绝，绝不静默合并——其披露 MUST 携带 FR-017 的字段清单。作为输入畸形的候选（而非仅不具资格）是输入错误，不是拒绝。

#### D. 既有 owner 指针集成与 ambient 常驻节

- **FR-019**: MIEB MUST 以指针与五个既有 owner 集成且 MUST NOT 复述其规则：(a) 决策治理 `shared/definitions/decision-definitions.md`；(b) 确认门控 `shared/guidelines/confirmation-gates.md`；(c) 快速失败 `shared/guidelines/fast-fail.md`；(d) 上下文管理 `shared/definitions/context-management-definitions.md`；(e) 提示遵从度 `shared/definitions/prompt-adherence-definitions.md`。MIEB owner MUST 在其边界节按路径点名每一个；五个 owner 文档 MUST 保持未修改（实现入口基线逐字节一致）。ambient instructions 模板 `templates/instructions-template.md` MUST 新增一条 MIEB 常驻节（携带摘要与指向 owner 的指针），经既有 instructions 流（`scripts/bash/generate-instructions.sh`）重生成到实况 `.specify/instructions.md` 与各工具兼容文件。新节落地 MUST 同趟更新既有 instructions 守卫钉值——生成器大小预算常数 `INSTRUCTIONS_BUDGET_BYTES`（按生成器记录的 Feature 113 raise rule——smallest-N*1024 headroom rule：取最小 N*1024 使 `(N*1024 - 1) - 注入后实测大小 >= 1024`；Feature 107 的 +2,048 B T-001 裁定是其 Decision Items 节的一次性裁定，不适用——同趟更新为钉值并留 Raise record，不是第二真源）、模板-实况节传播与尺寸守卫（`tests/contract/test_instructions_section_propagation.py`、`tests/contract/test_instructions_size_budget.py`），以及 Fact Impact Sweep 判为 `affected` 的既有钉值测试（`tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、`tests/contract/test_decision_governance_contracts.py`）——且不裁剪既有节。
- **FR-020**: 决策路由 MUST 留在既有 owner：以 decision-not-eligible 被拒的候选按 `shared/definitions/decision-definitions.md` 的决策类别、档案投影、生产者清单与传播处置，或按适用情形走确认门。MIEB MUST NOT 创建决策类别、编号、档案条目、台账或第二推荐面；MIEB 增量记录不是决策记录。
- **FR-021**: 确认门控 MUST 保持权威：触及破坏性动作清单、治理保留清单或存疑从严规则的增量在应用前需要该门的确认，MUST NOT 自主应用。MIEB 不加门、不加豁免、不加新判据、不扩清单；新增/修改文本使 `scripts/python/scan-confirmation-gates.py` 相对基线零新增 blocking 违规（以设计规避实现，不扩大扫描器豁免）。
- **FR-022**: 快速失败 MUST 保持校正-裁定分流 owner：MIEB 以指针引用其判据与两份封闭清单；评估增量时遇到的异常按该纪律分流（上送报告 vs 顺手修复）。MIEB MUST NOT 复述该判据、清单或机械测试。
- **FR-023**: 上下文管理 MUST 保持上下文模型 owner：两个投影在其层与组合规则下派生；MIEB 不加层、不加物化形态、不加持久化；其红线（无存储、无网络、读数不含原始用户文本）按指针适用于 MIEB 读数。只读审计入口 `scripts/python/context-audit.py` MUST 保持未修改。
- **FR-024**: 提示遵从度 MUST 保持单独读数：MIEB 激活读数不是提示遵从度读数，MUST NOT 分叉、复制或替代其字段契约、状态、信号或盲区登记；`shared/definitions/prompt-adherence-definitions.md` 对任何遵从度声明保持权威；`scripts/python/prompt-adherence.py` MUST 保持未修改。两份读数可互相按路径引用但绝不合并。

#### E. 种子验收场景与守卫

- **FR-025**: 特性 MUST 交付可经项目唯一测试入口 `scripts/bash/run-tests.sh` 执行的种子验收场景，覆盖至少五个具名案例与可观测结局：(a) typo 修正；(b) 省略 flag 修补；(c) semantic-error 修正；(d) 携带 [[STR-001]] 的无证据逐字案例；(e) 越权拒绝。每个场景 MUST 声明其两投影、候选集、期望读数（评估状态、精确判决 token、精确 degree 与逐候选 disposition）与期望披露；每个 MUST 可证种子红（翻转任一期望结局即令其检查转红——变异演练）。efficiency 与 safety 成员由引擎守卫准入腿覆盖（各在 bounded-max 允许下接受一个该类候选），不设第六个种子场景；种子案例集合保持五个。场景载体：夹具根与场景 id 在 clarify 固定为 `tests/fixtures/mieb/`（`layer/`、`scenarios/<case>/`、`degraded/<reason>/`、`mutations/`），五场景 id 为 `typo`、`omitted-flag`、`semantic-error`、`no-evidence`、`over-reach`，每个 `<case>/` 携带 `user.json`、`agent.json`、`candidates.json`、`expected.json` 与 `evidence/`；测试模块名与拆分归 plan 固定（按移植源五类契约覆盖：owner、declarations、engine、readonly、scenarios）。
- **FR-026**: 场景的可观测结局 MUST 是引擎读数加运行披露：判决与 degree 从报告面读，已应用增量行与无超量交付固定句从披露读，越权场景 MUST 断言没有已拒候选落地改动。任何场景不得创建存储、缓存或历史条目；场景输入与输出位于批准的临时根或测试临时目录（`shared/guidelines/temp-directory-discipline.md`）。夹具标定以 facts 条目取值为准，方向为条目 → 夹具，绝不夹具 → 条目。
- **FR-027**: 守卫契约测试（`tests/contract/` 及按需 `tests/unit/`）MUST 至少守护：owner 文档结构与源/镜像逐字节一致；facts 条目单一归属、越域降级与引擎源码无字面量 token 副本；引擎确定性、只读、退出码与封闭 schema；证据门与无证据固定句二进制规则；越权拒绝理由与上限；五个种子场景与准入腿；指针集成（五 owner 字节不变、ambient 节存在且指向 owner、复述扫描零命中）；instructions 预算钉值与传播守卫；范围闭合。每个守卫 MUST 非空真：以变异演练（翻转期望 → 转红 → 复原 → 转绿）取证，不以当前树上通过代替证据。

#### F. 跨机制边界与范围闭合

- **FR-028**: 本特性 MUST 只新增这些表面：一份 owner 文档、一个声明事实条目（含镜像）、一个只读引擎及其报告面（含镜像）、一条 ambient instructions 常驻节、种子场景与守卫。MUST NOT 新增存储、登记册、台账、调度器、数据库、依赖、网络调用、决策类别、确认门、上下文层、提示遵从度信号或第二套词汇。每个新事实按制品类恰有一个声明点：机器可读值域在 facts 条目，含义与谓词在 owner 文档，必需行为在本规格。本规格陈述义务，不是任何值域、token 集或测量规则的声明点。
- **FR-029**: 实现阶段 MUST 只编辑声明目标集：owner 文档 `shared/definitions/mieb-definitions.md`、facts 条目 `shared/declarations/facts/mieb-activation.yaml`、`scripts/python/` 下的引擎 `scripts/python/mieb-assessment.py`、`tests/` 下的测试与夹具（五个新增契约守卫模块〔`tests/contract/` 及按需 `tests/unit/`〕与 `tests/fixtures/mieb/` 夹具树，以及 Fact Impact Sweep 判为 `affected` 的三个既有钉值测试文件——`tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、`tests/contract/test_decision_governance_contracts.py`）、`templates/instructions-template.md`、`scripts/bash/generate-instructions.sh`（仅预算常数钉值与 raise record）、由 `scripts/python/sync-mirrors.py` 生成的 `.specify/` 镜像（绝不手改镜像）、由 `scripts/bash/generate-instructions.sh` 重生成的实况 `.specify/instructions.md`（各工具兼容文件为指向它的符号链接，不产生独立变更路径）、本 spec 目录的文档与证据，以及生命周期载体 `.specify/features.md` 的 `130` 行与 `.specify/features/130-mieb-bounded-overdelivery.md`（仅状态迁移与实现注记/Last Updated）。范围闭合按实现入口基线判定：feature diff 的变更文件集 MUST 不含声明目标集之外的路径；每个生成镜像仅在其源在集内且镜像引擎报告 current 时被接纳；每个被编辑的 Markdown 或 YAML 制品可解析且无未展开占位；五个集成 owner 文档 MUST 与实现入口基线逐字节一致；源与镜像逐字节一致；129 及更早 spec 目录零改动。声明集之外必须改动的路径是上报的范围缺陷，绝不是静默扩围。

### 显式排除项（Out of Scope）

- 一般自主权、无界改进、范围扩张，或任何对需求/验收判据的增删改写。
- 编辑或替换五个集成 owner；新增第二套决策类别、确认门、上下文层、上下文存储或提示遵从度信号。
- 持久化激活历史、仪表盘、指标存储或读数的纵向对比。
- 评估降级时的模型侧猜测——降级运行应用零增量并如实说明。
- 自动判定证据是否语义支撑增量（超出逐增量披露的 bearing justification）。
- 五个具名种子案例之外的种子覆盖；案例集只经修订本规格增长。
- 在 spec-kit 落盘 ai-harness 的 spec/feature 文档副本、带入 `ah-` 前缀或 ai-harness 路径字面量。
- 将 MIEB 接入本仓既有 `/speckit.*` 命令模板或技能内部流程（本线只落 owner、facts、引擎、ambient 节与守卫；按指针集成）。
- 改写 129 及更早的 spec 目录或其他并发活动线的 worktree / spec / state spine。
- push、merge 或任何远程操作——本线纪律仅本地提交。

### Key Entities

- **MIEB 激活读数 (MIEB activation reading)**: 一次评估的瞬态记录——评估状态、判决、degree、理由、接地证据指针与逐候选 disposition。
- **上下文投影 (Context projection)**: 两个被比较视图之一——user-submitted 或 agent-held——由声明字段、稳定 key/主题、来源指针与观察状态构成，绝不携带原始对话内容。
- **接地证据指针 (Grounding evidence pointer)**: 接地一个增量的可解析本地路径或测量记录；用户消息永不是。
- **超量增量项 (Over-delivery delta)**: 用户陈述范围内对一个指令元素的原子改动，携带类别、证据、bound index、bearing justification 与其修复的用户 item key。
- **小步界 (Small-step bound)**: 原子性规则加由 facts 条目拥有的 per-run 整型上限。
- **激活判决 (Activation verdict)**: 封闭值 off、small 或 bounded-max 之一，伴随显式 not_evaluated 降级状态。
- **激活程度 (Activation degree)**: 声明的已观察 agent-held 证据 key 计数，非负整数并与判决配对；恰在判决为 off 时为 0。
- **声明事实条目 (Declared facts entry)**: 判决域、类别允许量、degree 规则与阈值、上限值、投影字段与理由集的单一机器可读 owner。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | MIEB 含义 owner 文档与声明事实条目 | in-scope | `shared/definitions/mieb-definitions.md`；`shared/declarations/facts/mieb-activation.yaml`（镜像 `.specify/` 同路径） | 本特性撰写；实测 2026-12-18 两路径尚不存在（`mieb` 0 命中） | `shared/declarations/contract.yaml` | owner 与 facts 条目存在，owner 引用条目与五边界，增量集与判决集各恰声明一次，源与镜像逐字节一致 (SC-001, SC-002) | FR-003, FR-004, FR-011 | EP-001, EP-003 |
| RS-002 | Context 评估引擎与只读报告面 | in-scope | `scripts/python/mieb-assessment.py`（框架源；镜像 `.specify/scripts/python/mieb-assessment.py` 同路径） | 本特性撰写；clarify 固定名与位置（A-15）；单脚本兼只读报告面 | `shared/definitions/script-interface-definitions.md` | 确定性、只读、退出码契约、封闭报告 schema 与五个种子场景为绿 (SC-002, SC-003, SC-005, SC-008) | FR-015, FR-016, FR-017, FR-018, FR-025 | EP-002, EP-008 |
| RS-003 | 声明层读取入口与合同 | signed-contract | `scripts/python/declaration_reader.py`；`shared/declarations/contract.yaml` | 实测 2026-12-18：reader 496 行，`find_repo`/`layer_dir`/`load_fact` 在位；contract `fact_kinds` 含 `mapping`；本特性不改 | `scripts/python/declaration_reader.py` | facts 条目经该入口读取；越域声明降级 `facts-invalid`；条目遵循合同必需键 | FR-011, FR-014 | EP-003 |
| RS-004 | Instructions 模板与生成器字节预算钉值 | in-scope | `templates/instructions-template.md`；`scripts/bash/generate-instructions.sh` | 实测 2026-12-18：模板 333 行 / 39104 B；生成器 `INSTRUCTIONS_BUDGET_BYTES=43008`；实况 `.specify/instructions.md` 42942 B（余量 65 B） | `scripts/bash/generate-instructions.sh` 的预算报告与 `tests/contract/test_instructions_section_propagation.py` / `test_instructions_size_budget.py` | 新增一条常驻节并重生成实况与兼容副本，预算常数按记录规则更新为钉值，传播守卫为绿 (SC-007) | FR-019, FR-027 | EP-004 |
| RS-005 | 决策治理 owner | signed-contract | `shared/definitions/decision-definitions.md` | 实测 2026-12-18：在位 669 行；本特性不改，基线逐字节比较 | `shared/definitions/decision-definitions.md` | owner 相对基线逐字节一致，边界按路径引用，decision-not-eligible 候选路由到此 (SC-007) | FR-020 | EP-005 |
| RS-006 | 确认门控 owner 与扫描器 | signed-contract | `shared/guidelines/confirmation-gates.md`；`scripts/python/scan-confirmation-gates.py` | 实测 2026-12-18：owner 149 行；扫描器基线 total 30（22/7/1）、violations 0；本特性不改 owner | `shared/guidelines/confirmation-gates.md` | owner 相对基线逐字节一致；扫描相对基线零新增 blocking 违规；无新增门 (SC-007) | FR-021 | EP-005, EP-006 |
| RS-007 | 快速失败 owner | signed-contract | `shared/guidelines/fast-fail.md` | 实测 2026-12-18：在位 310 行；§ 分流判据在第 9 行；本特性不改 | `shared/guidelines/fast-fail.md` | owner 相对基线逐字节一致；判据按路径引用且零复述 (SC-007) | FR-006, FR-022 | EP-005 |
| RS-008 | 上下文管理 owner 与只读审计入口 | signed-contract | `shared/definitions/context-management-definitions.md`；`scripts/python/context-audit.py` | 实测 2026-12-18：212 行 / 724 行；§ Red Lines 在第 96 行；本特性不改 | `shared/definitions/context-management-definitions.md` | owner 与审计入口相对基线逐字节一致；投影按其层模型派生且不加层 (SC-007) | FR-010, FR-023 | EP-005 |
| RS-009 | 提示遵从度 owner 与读数引擎 | signed-contract | `shared/definitions/prompt-adherence-definitions.md`；`scripts/python/prompt-adherence.py` | 实测 2026-12-18：187 行 / 1586 行；本特性不改 | `shared/definitions/prompt-adherence-definitions.md` | owner 与引擎相对基线逐字节一致；两读数分立不合并 (SC-007) | FR-024 | EP-005 |
| RS-010 | 镜像同步引擎 | signed-contract | `scripts/python/sync-mirrors.py` | 实测 2026-12-18：861 行；`--check` 基线 rc 0（14 行输出，各 pair 逐字节一致） | `scripts/python/sync-mirrors.py` | `--check` 无新增漂移；被触镜像与源逐字节一致（`cmp` rc 0） (SC-001, SC-007) | FR-029 | EP-007 |
| RS-011 | 确定性阶段门禁与唯一测试入口 | signed-contract | `scripts/python/validate-requirements.py`；`scripts/python/flow-class-check.py`；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`；`scripts/bash/run-tests.sh` | 实测 2026-12-18：四者均在位（行数 617 / 2798 / 实存 / 463） | `scripts/bash/run-tests.sh` | validator 退出 0；flow-class lookup 解析 execution / -；pre-analyze pass；runner 相对实现入口基线零新增失败名 (SC-009) | FR-029 | EP-008 |
| RS-012 | 守卫与夹具落点 | in-scope | `tests/contract/`、`tests/unit/`、`tests/fixtures/` 下本特性新增文件 | 实测 2026-12-18：三个目录在位，`tests/fixtures/mieb` 尚不存在 | `scripts/bash/run-tests.sh` | 守卫覆盖 FR-027 清单且经变异演练证明非空真；五场景为绿 (SC-005) | FR-025, FR-026, FR-027 | EP-009 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（委托原文逐字与移植纪律）、FR-002（注册与绑定）、FR-007 / FR-012 / FR-013（非目标、判决与 degree 规则义务）、FR-028（边界义务）不消费独立运行时能力；其验收分别由 SC-010 / SC-011 / SC-002 / SC-004 / SC-008 / SC-001 承载。任何后续把其中之一接到运行时能力上的变更 MUST 同趟补一行 RS。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | MIEB 在本仓框架源与文档中 0 命中，`.specify` 仅一处无关 SVG 子串，属新概念新 owner | 实测 2026-12-18：`grep -rIn -i mieb shared scripts templates skills src tests` = 0；`docs` = 0；`.specify` 排除本 spec 与 observer 后 1 处 `wbs.svg` 随机串（`test-evidence/measurements-2026-12-18.txt`） | verified | — |
| EP-002 | 引擎目标位置 `scripts/python/mieb-assessment.py`（clarify 固定）可在只读约束下实现并接入共享接口 helper | clarify 2026-12-18 固定路径；`scripts/python/script_interface_cli.py`（642 行）与 `declaration_reader.py`（496 行）实测在位 | unverified | — |
| EP-003 | 声明层合同接受 `mapping` 类 fact，读取入口 `load_fact` 可从 `shared/declarations/facts/` 读取 | 实测 2026-12-18：`contract.yaml` `fact_kinds` 含 `mapping`；多处既有 mapping fact；`declaration_reader.py` 的 `load_fact`/`find_repo`/`layer_dir` 在位 | verified | — |
| EP-004 | instructions 生成器预算常数与模板-实况传播守卫在位，且 `sync-mirrors.py --check` 基线干净 | 实测 2026-12-18：`INSTRUCTIONS_BUDGET_BYTES=43008`；模板 39104 B / 实况 42942 B；`test_instructions_section_propagation.py` 与 `test_instructions_size_budget.py` 在位；`sync-mirrors.py --check` rc 0 | verified | — |
| EP-005 | 五个集成 owner 文档在位且本阶段基线可逐字节比较 | 实测 2026-12-18：五路径均存在（669 / 149 / 310 / 212 / 187 行）；未做修改 | verified | — |
| EP-006 | 确认门控扫描器可给出零违规基线，新增文本可通过措辞规避 | 实测 2026-12-18：`scan-confirmation-gates.py --json` total 30 / violations 0 / baseline_delta null | verified | — |
| EP-007 | 框架源与 `.specify/` 镜像当前无漂移，可经 `sync-mirrors.py --check` 判定 | 实测 2026-12-18：`--check` rc 0，`shared/` 140 文件、`scripts/` 141 文件等所有 pair 逐字节一致（`test-evidence/sync-mirrors-check.txt`） | verified | — |
| EP-008 | 确定性阶段门禁与唯一测试入口在位并可运行 | 实测 2026-12-18：`validate-requirements.py`（617 行）、`flow-class-check.py`（2798 行）、`pre-analyze-check.py`（两镜像路径在位）、`scripts/bash/run-tests.sh`（463 行）；`validate-requirements` / `flow-class-check` 本阶段已运行 | verified | — |
| EP-009 | 测试目录与夹具将承载新增守卫与五场景，且 `tests/fixtures/mieb` 尚不存在 | 实测 2026-12-18：`tests/unit`、`tests/contract`、`tests/fixtures` 在位；`tests/fixtures/mieb` absent | verified | — |
| EP-010 | `flow-class-check.py --action lookup` 在声明行写入后可解析 `execution` / `-` | 写入前 scaffold 占位读作 `declaration-malformed`（rc 1）已记录；声明写入后实测结果见 `test-evidence/flow-class-lookup.txt` | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `046` / `052` / `077` / `084` / `089` / `107` / `109` / `110` / `113` / `123` / `128` / `129`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: MIEB owner 文档存在于框架源 `shared/definitions/mieb-definitions.md` 与运行时镜像 `.specify/shared/definitions/mieb-definitions.md` 且声明每个具名事实类恰一次——概念、五成员增量集、小步界、裁定上限、非目标、证据门、两投影、三判决、降级状态与五个边界；固定串扫描找不到增量集或判决集作为机器可读值域或 owner 含义的第二处声明（本规格的需求正文陈述义务，不是此类声明——FR-028）；源与镜像经 `sync-mirrors.py --check` 报告逐字节一致（判据：owner 结构断言 + 固定串扫描 + 镜像检查；证据指针：守卫输出与 `test-evidence/`） **Path**: final
- **SC-002**: 单一声明事实条目 `shared/declarations/facts/mieb-activation.yaml`（含镜像）存在并拥有 FR-011 点名的每个机器可读值域；引擎经 `scripts/python/declaration_reader.py` 读取它，且源码不含判决/状态/类/disposition/理由 token 集或上限值的字面量副本（唯一豁免：命名唯一 degree 算法的度量标识 [[STR-007]]、FR-009 固定句，以及 facts 条目自身缺失/不可读/不完整/越域时的两行 fail-closed 降级词汇块 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS`——仅命名 `not_evaluated` 与 `facts-*` 降级理由，绝不咨询于已评估路径）；改动条目声明值即改变声明的期望结局且无需改引擎源码——阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（变异演练；判据：条目结构断言 + 引擎源码扫描 + 变异前后读数；证据指针：守卫输出与 `test-evidence/`） **Path**: final
- **SC-003**: 引擎确定且只读：同输入两次运行逐字节一致；调用前后沙箱快照显示零文件写入；无网络调用、存储或缓存创建；`-h`/`--help`/`--version` 零副作用作答、未声明选项（含裸 `--` 之后）被非零拒绝且不进入主动作；完成评估退出 0、降级/出格读数拒绝/用法错误退出 2、1 刻意不用（判据：两次运行哈希比较 + 前后快照 + CLI 退出码读数；证据指针：守卫输出与 `test-evidence/`） **Path**: final
- **SC-004**: 证据门成立：无证据场景产出 off 判决、degree 0、零增量与逐字固定句 [[STR-001]]；固定句恰在运行应用零增量且至少一个候选因无接地证据被拒时记录、否则缺席；每个场景中的每个已接受增量都点名可解析接地指针；播种的不可解析指针腿令场景转红（判据：无证据场景读数与披露 + 零增量非证据腿 + 指针解析运行；证据指针：场景输出与 `test-evidence/`） **Path**: final
- **SC-005**: 五个种子验收场景经唯一入口 `scripts/bash/run-tests.sh` 运行并报告其声明的可观测结局；整个种子集通过，且翻转任一期望结局即令其检查转红；efficiency 与 safety 由守卫准入腿各在 bounded-max 允许下接受一个候选（判据：runner 完整输出逐名比对基线 + 每场景翻转腿的运行；证据指针：runner 输出与测试记录） **Path**: final
- **SC-006**: 越权以具名理由被拒：封闭增量集之外、声明为 decision、命名用户范围外元素、重复先前已接受的元素（先前被拒候选不占用元素）、超出上限、超出判决允许量或推翻用户明确有意决定的候选均以声明理由被拒，且无被拒候选落地改动；应用增量数绝不超过声明上限（判据：越权场景拒绝行 + facts 条目读出的上限值 + 每场景应用计数断言；证据指针：场景输出与 `test-evidence/`） **Path**: final
- **SC-007**: 指针集成成立：MIEB owner 在边界节点名五个 owner 路径（本仓实测路径）；ambient 常驻节存在于 `templates/instructions-template.md` 并指向 owner，经既有生成器抵达实况与兼容副本；五个 owner 文档相对实现入口基线逐字节一致；复述扫描对校正/裁定判据、门控清单、上下文红线与遵从度契约零命中；`scan-confirmation-gates.py` 相对基线零新增 blocking 违规；`INSTRUCTIONS_BUDGET_BYTES` 按记录规则更新、Fact Impact Sweep 判为 `affected` 的既有钉值测试同趟重钉且传播守卫绿（判据：边界节读取 + 模板/实况断言 + 基线字节比较 + 复述扫描 + 扫描器差 + 预算与传播守卫；证据指针：守卫输出与 `test-evidence/`） **Path**: final
- **SC-008**: 报告面在人类面、机器面与运行披露间携带同一封闭字段集（含 `not_evaluated` 降级读数：`verdict` 与 `degree` 为 `null`；候选行值域闭合——`accepted` 行 `reason` 为 `null`、`rejected` 行 `bound_index` 为 `null`）；对相同输入的第二次调用逐字节一致；任何调用不持久化任何东西；封闭 schema 之外的读数被拒绝渲染、在 stderr 点名违规字段并以退出码 2 退出（判据：两面字段集扫描 + 字节比较 + 前后快照 + 缺陷读数调用读数；证据指针：守卫输出与 `test-evidence/`） **Path**: supporting
- **SC-009**: 确定性门禁为绿：`validate-requirements.py` 对本规格退出 0；`flow-class-check.py --action lookup --unit-id "spec:130-mieb-bounded-overdelivery"` 解析为 execution / -（source=declaration）；`pre-analyze-check.py --stage requirements` 返回 pass；全量/定向套件经 `scripts/bash/run-tests.sh` 相对实现入口基线零新增失败名（判据：各命令退出码与输出；证据指针：`test-evidence/requirements-validator.txt`、`flow-class-lookup.txt`、`pre-analyze.txt` 与运行记录） **Path**: supporting
- **SC-010**: 委托保真 + 移植纪律 + 范围闭合（closed-set-claims 五要件）：`**Input**` 载荷与派发简报 §1.1 逐字符一致（差为空，证据 `test-evidence/verbatim-check.txt`）；交付物对 `ah-` 前缀与 ai-harness 路径字面量零命中（`shared/definitions/decision-governance-definitions.md`、`.ah/` 等）；基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`（整特性层；实现阶段的 FR-029 范围闭合与 SC-007/FR-021 的 owner 字节不变另按实现入口基线独立判定；驱动侧本线产物如 observer 实例、checkpoints、记录不属于比较单元产物类）；比较单元 = plan 声明的 Expected Artifact Set 产物类 + 生成镜像 + 本 spec 证据类；允许差异集 = plan 具名成员（含生命周期载体 `.specify/features.md` 130 行与详情文件、重生成的实况 `.specify/instructions.md`）∪ 被编辑源经依赖映射派生的镜像（由漂移守卫钉住）；允许集之外逐字节一致 + 允许集之内结构不变量（可解析、无未展开占位、既有节序列与标题保持）；无未定义聚合词；违规计数 = 0（判据：逐字符比对 + 关键词扫描 + 变更集与允许集之差 + 结构不变量逐项；证据指针：`test-evidence/verbatim-check.txt`、测量/守卫输出） **Path**: supporting
- **SC-011**: 特性注册与绑定落地：`.specify/features.md` 的 `130` 行与 `.specify/features/130-mieb-bounded-overdelivery.md` 在位；建立时 Status 为 `Draft`，其后按 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status 与状态机 owner 的迁移表迁移（当前阶段读数 `Planned`；实现完成时按 owner 达到 `Implemented`）；`**Total Features**` 与数据行计数一致（当前 124 = 123 + 1）；`Spec Path` 指向本规格；`## Related Feature` 记录 reuse-first 扫描依据；其他 Feature 行与 129 及更早 spec 目录未被改写（判据：注册表读取与计数 + 变更集 diff；证据指针：变更集与测量输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: owner 文件单次读取 + 增量集/判决集声明的固定串扫描；运行时镜像与框架源的 `cmp` 与 `sync-mirrors.py --check` 输出。
- **SC-002 Source**: facts 条目读取；引擎源码 token 字面量扫描；改动条目声明值并观察声明的期望结局改变的变异演练——阈值腿改变判决（`small` → `bounded-max`），cap 腿改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（命令行与输出捕获）。
- **SC-003 Source**: 两次引擎调用 stdout 捕获与哈希；沙箱前后树快照；CLI 退出码与选项调用读数。
- **SC-004 Source**: 无证据场景读数与披露；零增量非证据腿断言固定句缺席；指针解析运行含不可解析指针种子腿。
- **SC-005 Source**: 一次唯一 runner 调用完整输出捕获并与基线逐名比对；每个种子红翻转腿的运行。
- **SC-006 Source**: 越权场景拒绝行；从 facts 条目读出的上限值；每场景应用计数断言。
- **SC-007 Source**: owner 边界节；instructions 模板与重生成副本；五 owner 相对实现入口基线的字节比较；复述扫描命中列表；`scan-confirmation-gates.py --json` 基线差；预算常数与传播守卫读数。
- **SC-008 Source**: 两次报告调用字节比较；两报告面与披露的 schema 字段扫描；前后树快照；缺陷读数调用输出。
- **SC-009 Source**: validator 退出码与输出；flow-class lookup 输出；pre-analyze 输出；runner 捕获输出相对基线失败名的 `comm -13`。
- **SC-010 Source**: `test-evidence/verbatim-check.txt` 的逐字符比对输出；`ah-` 前缀与 ai-harness 路径字面量的 grep 输出；变更集清单与逐文件归类；plan 的 Expected Artifact Set 与结构不变量读数。
- **SC-011 Source**: `.specify/features.md` 行读取与数据行计数；详情文件读取；`git diff --stat` 相对基线。

## Assumptions

- **A-01 — Flow class**：声明 `execution`（`Flow Type` 为 `-`），因为每个交付物都是可被机器执行/解析/消费的机制（声明 owner 文档、声明事实条目、确定性引擎、扫描与种子检查），不是交给人阅读的表达类制品；类别只读头部声明行，不按内容推断（owner `shared/definitions/flow-class-definitions.md`）。
- **A-02 — 固定身份**：Feature ID `130`、slug `mieb-bounded-overdelivery`、branch `130-mieb-bounded-overdelivery`、base commit `3ee961a171565325fbab611b25f612746aa9c0ed`；spec 目录与 `requirements.md` 由驱动手工 scaffold，本阶段不运行 `create-new-requirements.sh`（不另推编号、不切分支）。
- **A-03 — 新概念、新 owner**：MIEB 在本仓无既有 owner（实测 0 命中，EP-001）；名字采用用户原文 "MIEB / make it even better" 与兄弟 `<concept>-definitions.md` 约定（`shared/definitions/mieb-definitions.md`）；不重定义任何既有定义。
- **A-04 — 一份增量规格（承重）**：考虑过的选项——(a) 一份规格覆盖策略、门、评估与验收；(b) 拆两份（策略+门；评估引擎）；(c) 只改策略文本。选 (a)：三部分共享同一 owner、同一 facts 条目与同一读数，拆分会制造一个行为的两个引用点。反题：更大的评审面；因每部分保留独立故事、独立测试与守卫而接受（决策张力按 `.specify/shared/guidelines/decision-tension.md` 在 plan 记录）。
- **A-05 — 值域归 facts 条目**：小步界上限与 degree 到判决的阈值由单一声明事实条目拥有；本规格固定形状与不变量（显式、机器读取、强制、上限适用于每个判决、阈值 ≥2 使 small 可达）；数值标定在 plan 阶段按条目作者化定稿（任一满足不变量的取值合法；ai-harness 的 3/3 仅作只读外部参照，不作本仓预设事实），方向为条目 → 夹具，绝不夹具 → 条目（clarify 2026-12-18 裁定：本规格不固定数值，Q-01 关闭为已裁定边界）。反题：facts 条目作者化前上限尚非数字；接受，因为在 requirements 发明标定是把猜测夹带为需求。
- **A-06 — 校正-裁定按引用不复述**：分流判据属 `shared/guidelines/fast-fail.md` § 分流判据；MIEB 按路径引用。反题：判一个候选需打开该 owner；接受，因为第二份判据文本会漂移。
- **A-07 — `not_evaluated` 复用**：降级状态复用框架既有字面量 [[STR-005]] 而非新 token；它是读数状态，不是第四个判决，且总是 fail-closed。
- **A-08 — 五个 owner 是边界且路径以本仓为准**：本特性不改写五份 owner 文档，只在 MIEB owner 边界节与 ambient 节按指针点名。路径映射：ai-harness `shared/definitions/decision-governance-definitions.md` ↔ 本仓 `shared/definitions/decision-definitions.md`；其余四个同名（`shared/guidelines/confirmation-gates.md`、`shared/guidelines/fast-fail.md`、`shared/definitions/context-management-definitions.md`、`shared/definitions/prompt-adherence-definitions.md`）。ai-harness 路径字面量 MUST NOT 进入交付物。
- **A-09 — Feature 绑定在 requirements 建立**：按简报固定身份在本阶段建立 Feature 130 两载体（Status `Draft`）并在 `## Related Feature` 记录 reuse-first 扫描；`/speckit.clarify` 可按 owner 规则复扫并保留或改绑，结果记入 `## Clarifications`（clarify 2026-12-18 复扫完成：保留绑定 130，不改绑）。
- **A-10 — 环境前提 EP-001…EP-010**：见 § Execution Premises；本阶段实测支撑的条目已标 `verified`，交由 plan 实测的条目已标 `unverified`。
- **A-11 — 本阶段只跑 requirements 门禁**：确定性 validator、flow-class lookup、pre-analyze-check 与清单；不跑全量测试套件（引擎与种子场景是下游交付物）；本阶段为文档型阶段，测试预算 `status=not-run-docs-only`。
- **A-12 — instructions 守卫钉值**：新增一条 ambient 节会增长 `.specify/instructions.md`；生成器的大小预算常数 `INSTRUCTIONS_BUDGET_BYTES`（`scripts/bash/generate-instructions.sh`，实测 43008 B，实况 42942 B、余量 65 B）是数字的唯一定义点，按生成器记录的 Feature 113 raise rule（smallest-N*1024 headroom rule；Feature 107 的 +2,048 B 为 Decision Items 节一次性裁定，不适用）同趟提升并作为钉值更新（clarify 2026-12-18 裁定），不裁剪既有节；模板-实况传播守卫保持绿（`tests/contract/test_instructions_section_propagation.py`）。instructions 模板是 owner、facts 与引擎之外唯一被编辑的框架表面。
- **A-13 — 无存储，故无两写者夹具**：本特性不新增机器管理的存储；读数是瞬态的，证据位于批准的临时根或测试临时目录。并发开发安全的存储义务因此无主体，如实记录而非静默豁免。
- **A-14 — ai-harness 仅作只读外部参照**：其 `.ah/specs/098-mieb-bounded-overdelivery/`、`.ah/features/103-mieb-bounded-overdelivery.md` 与运行时载体是移植来源与证据，不是本仓运行时依赖；命名空间统一为 `.specify/`、`/speckit.*`、无 `ah-` 前缀。
- **A-15 — 引擎名与位置在 clarify 固定**：requirements 固定行为与 CLI 接口契约（FR-011、FR-013…FR-018）；clarify 2026-12-18 固定引擎为 `scripts/python/mieb-assessment.py`（框架源；镜像 `.specify/scripts/python/mieb-assessment.py` 由 `sync-mirrors.py` 生成，单脚本兼只读报告面）；测试模块名与拆分归 plan 固定，夹具根与五场景 id 已在 clarify 固定（FR-025）。
- **A-16 — 确定性门禁在位**：`validate-requirements.py`、`flow-class-check.py`、`pre-analyze-check.py` 与 `scripts/bash/run-tests.sh` 实测在位，按文档退出契约使用，不改其代码（EP-008）。

## Open Questions

- **Q-01** — 数值标定（`bounded_max_at` 阈值与 `per_run_cap` 上限的具体取值）不在 requirements 固定：`disposition: closed`（clarify 2026-12-18 裁定为已定边界，非开放项）。数值归单一 facts 条目（FR-011），requirements 只固定形状与不变量（A-05、FR-005、FR-011、FR-013）；该条目在 plan 阶段作者化，任一满足不变量的取值合法；无阻塞项，不配置 `[NEEDS CLARIFICATION:` 标记。

## Architecture

需求级架构（详细设计归 plan，本节不定义或重复 FR/SC 项）：

- **含义 owner 层**：`shared/definitions/mieb-definitions.md`（框架源；镜像 `.specify/shared/definitions/mieb-definitions.md`）拥有概念、封闭增量集、小步界、裁定上限、非目标、证据门、投影、读数 schema、判决、降级状态与五边界（FR-003…FR-009、FR-012、FR-013）。
- **声明层**：`shared/declarations/facts/mieb-activation.yaml`（框架源；镜像 `.specify/shared/declarations/facts/mieb-activation.yaml`）是判决/类别允许量/度量与阈值/per-run 上限/投影字段/类与 disposition 域/三组理由集的单一机器可读 owner；经 `scripts/python/declaration_reader.py` 读取（FR-011）。
- **引擎与报告面层**：`scripts/python/mieb-assessment.py`（clarify 固定；镜像 `.specify/scripts/python/mieb-assessment.py`；单脚本兼只读报告面）读取两投影、候选数组与 facts 条目，输出人类/机器两面同一封闭字段集与披露（FR-015…FR-018）；接口面遵循 `shared/definitions/script-interface-definitions.md` 与共享 helper。
- **集成层（按指针）**：五个既有 owner 保持权威且不改写——`shared/definitions/decision-definitions.md`、`shared/guidelines/confirmation-gates.md`、`shared/guidelines/fast-fail.md`、`shared/definitions/context-management-definitions.md`、`shared/definitions/prompt-adherence-definitions.md`（FR-019…FR-024）；instructions 模板新增一条 ambient 节并经既有生成器投影（FR-019）。
- **验收与守卫层**：`tests/contract/`（及按需 `tests/unit/`）守卫与 `tests/` 下的五种子场景/夹具，经 `scripts/bash/run-tests.sh` 运行（FR-025…FR-027）；源经 `scripts/python/sync-mirrors.py` 投影到 `.specify/`（FR-029）。
- **数据流**：user-submitted 与 agent-held 两个瞬态投影（只携带声明字段与来源指针，不持久化）→ 引擎读取 facts 条目值域 → 机械判定类别/范围/允许量/证据可解析性/重复/上限 → 输出判决、degree、理由、接地证据与逐候选 disposition；无证据情形触发 zero-delta 逐字回退与固定句 [[STR-001]]。
- **约束**：单点声明、指针非复制（OSOT）、bilingual 定义处双语、Grounded Naming（用户原文名 MIEB）、封闭集声明可判定、临时目录纪律、脚本接口契约、确认门控治理与两顶帽子（框架源先行、镜像生成）。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | "no over-delivery: no grounding evidence" | FR-009, FR-025, SC-004 |
| `STR-002` | "off" | FR-012 |
| `STR-003` | "small" | FR-012 |
| `STR-004` | "bounded-max" | FR-005, FR-012 |
| `STR-005` | "not_evaluated" | FR-014 |
| `STR-006` | "mieb-activation" | FR-011 |
| `STR-007` | "grounding-gap-keys" | FR-013 |

**Citation convention**: 当契约、任务或测试引用这些字符串之一时，写 `[[STR-NNN]]` 而不是手抄字面量，使轮换只编辑本表。

## Clarifications

### Session 2026-12-18（无人值守 requirements 阶段，自行裁决并记录）

- Q: 本规格是否固定数值标定（per-run 上限与 degree 阈值）？ → A: 否。数值归单一 facts 条目，requirements 只固定形状与不变量（A-05、FR-005、FR-011、FR-013）；标定在 plan 阶段定稿。
- Q: 是否编辑五个既有集成 owner？ → A: 否。五份文档字节不变，按指针引用；路径以本仓实测为准（`shared/definitions/decision-definitions.md` 等，A-08），不带入 ai-harness 路径字面量。
- Q: `not_evaluated` 是第四个判决还是独立状态？ → A: 独立状态（[[STR-005]]），fail-closed、退出码 2、零候选接受、读数不带判决与 degree，绝不报为 off（FR-014）。
- Q: 引擎文件名与位置由谁固定？ → A: requirements 固定行为与 CLI 契约（FR-011、FR-013…FR-018）；文件名/位置/夹具由 plan 固定（A-15）。
- Q: Feature 绑定如何在本阶段处理？ → A: 按固定身份新建 Feature 130 两载体（Draft），`## Related Feature` 记录 reuse-first 扫描；clarify 可按 owner 规则复扫并保留或改绑（A-09、FR-002）。
- Q: 本阶段测试预算读数？ → A: 文档型阶段，E3 记录 `status=not-run-docs-only`（§ 假设 A-11）。
- Q: instructions 新增常驻节与 43008 B 预算冲突如何处理？ → A: 按生成器记录的 raise rule 同趟提升 `INSTRUCTIONS_BUDGET_BYTES` 作为钉值、不裁剪既有节；模板-实况传播守卫保持绿（A-12、FR-019）。
- Q: 是否需要为 MIEB 新增第二套存储/注册表？ → A: 否。投影与读数瞬态、无 store/cache/index；并发开发安全义务无主体，如实记录（A-13、FR-028）。
- Q: 本线 flow-class 如何声明？ → A: 声明 `execution` / `-`；写声明前 scaffold 占位读作 `declaration-malformed`，声明写入后以 `flow-class-check.py --action lookup` 当场读数为准（A-01、SC-009）。

### Session 2026-12-18（无人值守 clarify 阶段，Mode A，自行裁决并记录）

- Q: Feature 绑定的 reuse-first 复扫（A-09）结果——保留绑定 130 还是改绑既有候选？ → A: **保留绑定 Feature 130（新建，Draft），不改绑**。2026-12-18 复扫实测：`.specify/features.md` 与 `.specify/features/*.md` 对关键词 `mieb` / `over-delivery` / `make it even better` 除本特性 130 行与详情外 0 命中；12 个候选行 Status 复核为 046 · 052 · 089 · 123 Implemented、084 Completed、077 · 107 · 109 · 110 · 113 · 128 · 129 Ready for Review，均为边界或引用关系，无候选拥有「封闭增量集 + 证据门 + 上下文评估引擎 + 五 owner 指针 + 常驻节 + 种子验收」范围；两载体在位（130 行 Draft + 详情；Total Features 124 = 124 数据行）（FR-002、§ Related Feature；A-09 关闭）。
- Q: 数值标定（`bounded_max_at`、`per_run_cap`）由 clarify 定稿还是留在单一 facts 条目（A-05 / Q-01）？ → A: 由单一 facts 条目拥有，clarify 不固定数值、不发明标定。requirements 固定形状与不变量（`per_run_cap` 整数 ≥1；`bounded_max_at` 整数 ≥2 使 `small` 可达；degree 度量 `grounding-gap-keys`；越域降级 `facts-invalid`）；facts 条目在 plan 阶段作者化，任一满足不变量的取值合法；标定方向为条目 → 夹具（夹具读条目）；移植源的 3/3 仅作只读外部参照，不作本仓预设事实。Q-01 关闭为已裁定边界（FR-005、FR-011、FR-013、FR-028；A-05）。
- Q: 五成员增量集与封闭词表的机器 token 落点与命名如何裁定；FR-018「封闭理由集…至少含」如何收敛？ → A: 机器可读值域（判决 token、逐判决类别允许量、class 域、disposition 域、reading / rejection / not-evaluated 理由集）的唯一声明点 = 单一 facts 条目（FR-011）；五成员类别的语义与谓词归 owner 文档（FR-003、FR-004）；requirements 不复述 token 集（FR-028）。合法类别全域 = `category_allowance` 三档允许量的并集；拒绝理由集封闭且**恰为八类**——`decision-not-eligible`、`outside-delta-set`、`not-in-user-scope`、`reverses-explicit-decision`、`duplicate-element`、`no-grounding-evidence`、`beyond-category-allowance`、`beyond-step-bound`（FR-018 已把「至少含」改为「恰为」）；token 命名按 Grounded Naming 取同种类别兄弟：移植源 facts 条目与 `shared/declarations/facts/*.yaml` 的 kebab-case 惯例（类别 `typo` / `omission` / `semantic-error` / `efficiency` / `safety`；class `correction` / `decision`；disposition `accepted` / `rejected`），plan 作者化时落定（FR-004、FR-011、FR-018）。
- Q: 引擎文件名/位置、三输入文件格式与候选输入字段集、报告面键名如何裁定（A-15）？ → A: 引擎 = `scripts/python/mieb-assessment.py`（框架源；运行时镜像 `.specify/scripts/python/mieb-assessment.py` 由 `sync-mirrors.py` 生成）；单脚本即评估引擎兼只读报告面（缺省人类可读面、`--json` 机器面；渲染前按封闭 schema 校验读数：键集、键序与判决/degree 配对一致性，违规在 stderr 点名字段并以退出码 2 退出）。三输入为 UTF-8 JSON：user projection = `{"items": [{"key","source","state"}], "explicit_decisions": [...]}`；agent projection = `{"items": [{"key","source","state"}]}`（item 字段集归 facts 条目的 `projection` 值域）；candidates = 候选对象 JSON 数组，字段恰为 `id`、`category`、`class`、`element`、`change`、`evidence`（仓库相对路径字符串数组，可为空）、`bearing`；不可解析/结构缺失按 `*-unreadable` / `*-incomplete` 降级、first defect wins。报告面读数键名：`evaluation_state`、`verdict`、`degree`、`reason`、`grounding_evidence`、`candidates`（行键 `candidate`、`disposition`、`reason`、`category`、`class`、`element`、`change`、`evidence`、`bound_index`、`bearing`）、`disclosure`（`applied_deltas` 行七键 `candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing`；`no_over_delivery`）。测试模块名与拆分归 plan（FR-011、FR-016、FR-017；A-15）。
- Q: instructions 常驻节的字节预算按哪条已记录规则提升（A-12 / FR-019）？ → A: 采用 `scripts/bash/generate-instructions.sh` 最近记录的 raise rule——Feature 113 raise record 的 smallest-N*1024 headroom rule：取最小 N*1024 使 `(N*1024 - 1) - 注入后实测大小 >= 1024`；Feature 107 的 +2,048 B 裁定是其 `## Decision Items（决策项）` 节针对 T-001 的一次性裁定，不是通用规则、不适用。实现时先注入常驻节并重生成实况与兼容副本，再按注入后实测大小提升 `INSTRUCTIONS_BUDGET_BYTES` 为钉值并写入脚本 Raise record；不裁剪既有节；传播守卫 `tests/contract/test_instructions_section_propagation.py` 与尺寸守卫 `tests/contract/test_instructions_size_budget.py` 同趟绿/重钉；测得当前基线 43008 B、实况 42942 B、余量 65 B（FR-019、FR-027；A-12）。
- Q: 五种子场景与守卫的落点与命名如何裁定（FR-025 / A-15）？ → A: 夹具根与场景 id 在 clarify 固定：`tests/fixtures/mieb/`，内含 `layer/`（声明层副本）、`scenarios/<case>/`（五 id：`typo`、`omitted-flag`、`semantic-error`、`no-evidence`、`over-reach`；每个持有 `user.json`、`agent.json`、`candidates.json`、`expected.json` 与 `evidence/`）、`degraded/<reason>/`、`mutations/`（移植源同型）；测试模块名与拆分归 plan 固定，但五类契约覆盖不可减少——owner 结构、declarations 单点与越域降级、engine 确定性与封闭 schema、readonly 零写入与重复一致性、五种子场景与准入腿（对应移植源五模块惯例）（FR-025、FR-026、FR-027；A-15）。
- Q: FR-008 的「声明测量记录」如何判定——引擎是否要求特定格式或注册表？ → A: 否。「声明测量记录」按 FR-008 的同一可解析谓词判定：它就是命中该谓词的常规文件（如测试证据或 dated record 文件），不引入新格式、注册表或目录要求；efficiency 候选的「引用测量记录」即候选 `evidence` 数组中可解析、被 `bearing` 指认的那条指针；引擎只判可解析性，是否构成为某成本轴（耗时 / token / 具名指标）上的测量记录是 agent 在 bearing 理由中披露的裁定，虚假声明是评审发现（FR-004(d)、FR-008）。
- Q: SC-010 的基线参照物（feature base）与 FR-029 / SC-007 的「实现入口基线」如何对齐；允许差异集是否覆盖驱动侧本线产物？ → A: 两个基线服务两个范围、并存不冲突：SC-010 判整特性相对 feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed` 的包含性；FR-029 实现阶段范围闭合与 SC-007/FR-021 的 owner 字节不变判相对**实现入口基线**（implement 开始时的提交）。SC-010 比较单元按产物类声明（plan 的 Expected Artifact Set 产物类 + 生成镜像 + 本 spec 证据类）；允许差异集 = plan 具名成员 ∪ 被编辑源经依赖映射派生的镜像（漂移守卫钉住）；驱动侧本线产物（observer 实例、checkpoints、`.specify/session` / `.specify/feedback` / `.specify/exec-quant` / `.specify/retention` 记录、`test-evidence` 记录）不属于比较单元产物类、不进入逐字节比较；比较单元内允许集之外逐字节一致 + 允许集之内结构不变量（可解析、无未展开占位、既有节序列与标题保持）+ 无未定义聚合词 + 违规计数 0（五要件齐备；SC-010、FR-029）。
