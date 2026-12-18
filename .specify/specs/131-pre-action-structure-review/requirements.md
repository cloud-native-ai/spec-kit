# Requirements Specification: Pre-Action Structure Review（行动前结构审视）

**Requirement Branch**: `131-pre-action-structure-review`
**Created**: 2026-12-18
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者、代理与下游特性线使用者——需要核对 Feature 131（Pre-Action Structure Review（行动前结构审视））的问题范围、移植裁决、需求契约与验收判据的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定行动前结构审视的能力范围、移植/适配/划界边界、结构分类/执行图/粒度界/不可分解路径与读区块契约，或核对 MIEB 指针、环境指令边界与双身份分发时打开本规格，据 FR-001…FR-025 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏." 用户确认选择："按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项"

## Related Feature *(mandatory)*

**Feature ID**: 131
**Feature Name**: Pre-Action Structure Review（行动前结构审视）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-09）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `093` Concurrency by Default（subagent 并发作为框架基本属性） | Blocked | 并发义务（`shared/definitions/subagent-definitions.md` § The Concurrency Obligation）、五份并发声明 fact、`concurrency-check.py` 判定引擎、并发读数记录模式 | 本特性是既有一次性前置评估的结构面（同一触发、同一 run 身份、同一读数记录；独立 owner 成文、纯指针挂接），只以指针引用 `093` 的 owner 与 fact，不编辑、不复述、不替换 | 不改绑 |
| `060` 「驱动子代理」机制的技能化分解与公用化 | Implemented | subagent 驱动的技能化分解与公用机制 | 正交：`060` 管驱动分解机制；本线管请求到达后的结构判定与粒度界，不新增派发机制 | 不改绑 |
| `064` Subagent 并发归属、CLI 能力档案与生命周期解耦 | Implemented | 线路归属、worktree 写隔离、CLI 能力档案、生命周期解耦 | 正交：`064` 管并发运行的归属与生命周期；本线不触及其机制 | 不改绑 |
| `070` 驱动子代理的任务拆解与配合机制 | Implemented | Work Package 拆解、DAG 门与团队配合 | 边界：`070` 管阶段/团队边界的工作包拆解；本线管任意请求到达时的统一结构判定，引用其载体与配对 owner 而不改写 | 不改绑 |
| `094` Goal/Team Parallel | Ready for Review | goal/team 并行绑定模型 | 正交：目标/团队并行模型与本线的请求级结构分类不同 | 不改绑 |
| `095` Super Agent Role | Ready for Review | super agent 逻辑角色、super↔sub 协议与派发注入 | 边界：本线在 superagent↔subagent 执行图上给出结构图义务，执行协议与注入仍归 `095` 与 `subagent-definitions.md`，只按指针引用 | 不改绑 |
| `122` Super↔Sub Communication Channel | Implemented | 通信通道分类与探测、stdio 回退 | 正交：本线不改通道选择与探测 | 不改绑 |

裁定理由：无候选 Feature 以「行动前结构审视——结构分类、显式执行图、粒度界、不可分解路径、结构读区块与只读判定引擎」为职责；本特性需新增 owner 定义（`shared/definitions/pre-action-structure-review-definitions.md`）、声明 fact（`shared/declarations/facts/pre-action-structure-review.yaml`）与只读判定引擎（`scripts/python/structure-review-check.py`），并只以指针集成既有 owner。注册义务：`.specify/features.md` 的 `131` 行与 `.specify/features/131-pre-action-structure-review.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫候选并裁定保留或改绑（A-09）。

## Overview

用户授权（本轮，逐字）：`和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.`。用户确认选择（逐字）：`按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项`。本线切片来自 2026-12-17 spec-kit ↔ ai-harness 全面对账的缺口 G2，主题为 **Pre-Action Structure Review（行动前结构审视）**。对账结论原文（逐字）：

> Pre-Action Structure Review（104 / 099）| `shared/definitions/pre-action-structure-review-definitions.md`（306）、`shared/declarations/facts/pre-action-structure-review.yaml`（105）、`scripts/python/structure-review-check.py`（921）| 无（`pre-action-structure` / `structure-review` 0 命中）

ai-harness 侧只读证据（外部，非运行时依赖）：`/storage/project/cloud-native-ai/ai-harness/.ah/specs/099-pre-action-structure-review/`、`/storage/project/cloud-native-ai/ai-harness/.ah/features/104-pre-action-structure-review.md` 与三份运行时载体（行数 306 / 105 / 921，2026-11-28 实测）；本仓现状以实测为准（`shared scripts skills templates tests src` 中 `pre-action-structure` / `structure-review` 文本命中 0，`mieb` / `MIEB` 命中 0；2026-12-18 实测，见 § 现状锚点）。

**能力摘要。** 既有框架已经要求每个执行体在动作前考虑并发（`shared/definitions/subagent-definitions.md` § The Concurrency Obligation 的一次性前置评估段），却缺少对「这个请求值得多少结构」的可判定、可记录回答。本特性把该结构面就地接入既有一次性前置评估：请求到达后、第一次真实动作之前做一个结构判定；可判定的四类结构分类（`trivial` / `standard` / `decomposable` / `must-not-decompose`，具名判据与证据，按指针引用 `shared/guidelines/task-complexity-rubric.md` 作规模层级来源）；允许分解时给出显式 superagent↔subagent 执行图（unit 的 scope / inputs / output_paths / write_domain / depends_on、carrier、join/merge 点与 per-unit 验证）；粒度界（粒度下限、可判定的反碎片化协调成本测试、单元数上限）；不可分解路径（既有封闭 `serial-reason` 词表具名串行理由直接执行）；只读读数面复用既有 concurrency reading record（结构读区块承载判定、执行图 hash、effective concurrency 与粒度理由，零第二存储）；只读、确定的判定引擎；四项 seeded 验收场景。

**移植裁决（逐项；全部移植 / 部分移植 / 划界）。**

| 项 | 裁决 | 具名依据与落点 |
|----|------|----------------|
| 概念 owner 定义 + 声明 fact + 只读确定性引擎 | 全部移植（本仓命名空间适配） | `shared/definitions/pre-action-structure-review-definitions.md`、`shared/declarations/facts/pre-action-structure-review.yaml`、`scripts/python/structure-review-check.py`（框架源；`.specify/...` 镜像经 `scripts/python/sync-mirrors.py` 生成）；无 `ah-` 前缀 |
| 结构分类 / 执行图 / 粒度界 / 不可分解映射 / 读区块 / 降级 / 回基线 | 全部移植（按本仓 owner 适配） | 语义与判据按 ai-harness 099/104 移植；单元字段词表与 shape→serial-code 映射的本仓 owner 差异见下两行 |
| 与既有 Concurrency Obligation 一次性评估 / reading record 的集成 | 部分移植（独立 owner 成文 + 指针挂接；集成 owner 字节未变） | 结构面由新 owner 文档独立定义并按指针挂接本仓 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation（含 Pre-action assessment 段，实测无独立小节标题；该文件不被本特性编辑，FR-006、FR-021）；读区块落在既有 reading record 的 `evidence.structure`；既有判定器 `scripts/python/concurrency-check.py` 的 `reading` 动作不改，附加块不影响其判定（探针实测 pass、rc 0） |
| 「Partition declaration」六字段既有 owner | 部分移植（本仓无该 owner 节） | 本仓 `shared/definitions/subagent-definitions.md` 实测无 Partition declaration 节；八字段（`unit_id` / `scope` / `inputs` / `output_paths` / `write_domain` / `depends_on` / `carrier` / `verifier`）的顺序归本特性声明 fact 的 `digest.unit_fields`、含义归本特性 owner 文档；既有 reading record 的单位字段仍归既有 fact，仅按指针引用 |
| 不可分解映射「共享行」既有 owner | 部分移植（本仓无 Condition-(iv) 表） | 本仓 `shared/declarations/facts/serial-reason.yaml` 拥有六码封闭词表及其证据形态（`evidence_form` / `evidence_requirement`）；shape→code 映射与总形态优先级归本特性声明 fact 的 `shape_serial_codes` 与本特性 owner 文档，代码词表 MUST NOT 扩展 |
| MIEB activation 指针 | 划界（本仓现状：MIEB 不存在） | 本仓 `shared scripts skills templates tests src` 中 `mieb` / `MIEB` 0 命中（2026-12-18 实测；另有并行线 130 未交付）；MUST NOT 虚构 MIEB owner 或路径；本特性零依赖 MIEB、结构审视自洽；若未来某线落地 MIEB，只允许按路径互引的独立读数，不作门禁或输入（FR-004、A-07） |
| 环境 instructions 新增小节 | 划界（不新增） | spec-kit 常驻指令层实测无 Concurrency Obligation 小节；`.specify/instructions.md` 42,942 B 对 `INSTRUCTIONS_BUDGET_BYTES=43008` 仅余 66 B；H2 节数 template 43 / live 44 被既有契约测试钉住；可达性沿用既有指针路径，不新增第二入口（FR-005、A-08） |
| 第二套机制 / 存储 / 注册表 / 度量 | 划界（禁止） | 同一触发、同一 run 身份、同一读数记录；零第二评估、零第二存储/索引/缓存/日志（FR-006、FR-017、A-05） |

**明确不做（详见 § 显式排除项）**：不新增第二评估/触发/记录/存储/索引/缓存/度量；不改写集成 owner（`subagent-definitions.md`、五份并发 fact、rubric、confirmation gates、flow-class owner）；不新增派发载体/调度器/队列；不扩展 serial-reason 词表；不把结构分类与 flow class 轴混同；不虚构 MIEB owner；不新增常驻指令层小节；不 push。

## 现状锚点（2026-12-18 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **缺口实测**：基线提交 `3ee961a171565325fbab611b25f612746aa9c0ed` 上，`shared scripts skills templates tests src` 中 `pre-action-structure` / `structure-review` 文本命中 0、`mieb` / `MIEB` 命中 0（`git grep` 实测）。
- **既有 Concurrency Obligation**：`shared/definitions/subagent-definitions.md`（224 行）§ The Concurrency Obligation 位于 line 23；其下 **Pre-action assessment (动作前评估 — the obligation's execution face)** 段位于 lines 33–40，定义一次性评估三要素（class / carrier / partition）与 reading 三元组产出；实测无独立 `Partition declaration` 节、无 `Condition-(iv)` 节。
- **并发声明 fact（五份）**：`shared/declarations/facts/concurrency-class.yaml`（58 行）、`shared/declarations/facts/serial-reason.yaml`（62 行）、`shared/declarations/facts/effective-concurrency.yaml`（35 行）、`shared/declarations/facts/concurrency-slot-and-reserve.yaml`（33 行）、`shared/declarations/facts/concurrency-contract.yaml`（71 行）。
- **serial-reason 封闭词表**：`shared/declarations/facts/serial-reason.yaml` 六码（condition-bound：`dependency-edge` / `write-conflict` / `host-no-parallel` / `budget-reserve`；factual：`single-unit` / `mechanism-not-yet-landed`），每码带 `evidence_form` 与 `evidence_requirement`；本特性 MUST NOT 扩展该词表。
- **reading record schema**：`shared/declarations/facts/effective-concurrency.yaml` 拥有 `requested` / `effective` / `effective_reason` 三字段、`not_evaluated` 字面量、`max-interval-overlap` 计算与 `triple_rule`；判定器 `scripts/python/concurrency-check.py`（1575 行）的 `reading` 动作读取记录顶层 `requested` / `effective` / `effective_reason` / `pattern` / `units` / `remaining_budget`，不检查额外顶层键；**探针**（受制裁临时根 `<worktree>/.specify/.tmp/`，已清理）：向 fixture reading record 添加 `evidence.structure` 块后运行 `concurrency-check.py reading --repo . --record <fixture> --json-out <out>` → decision=pass、findings=0、rc 0（集成依赖此容忍性，见 A-05）。
- **task-complexity rubric**：`shared/guidelines/task-complexity-rubric.md`（19 行），四层（Trivial / Standard / Complex / High-stakes / Ambiguous）与 tie-break / default 规则；`shared/guidelines/confirmation-gates.md`（149 行）两级判据、destructive 清单、governance-kept 清单与「存疑从严」规则。
- **声明读取层与脚本接口**：`scripts/python/declaration_reader.py`（496 行；`load_fact` 等；YAML 子集 block-subset/v1：块映射/块序列/标量/两空格缩进，不允许 flow collection、anchor/alias、显式 tag、块标量）；`scripts/python/script_interface_cli.py`（642 行；`configure_parser` / `guard_argv` / `VersionAction` 在位）与 `scripts/python/script-interface-check.py`（3053 行）；Script Interface Contract owner 将只读脚本列入 `optional-read-only`（`--help` / `--version` 推荐；本特性按派发简报明确要求遵循该契约与既有接口惯例）。
- **镜像是生成物**：`scripts/python/sync-mirrors.py`（861 行）在 `--check` 下 rc 0，`shared/ == .specify/shared/`（140 files，byte-identical）；framework source `shared/`、`scripts/` 与 runtime mirror `.specify/shared/`、`.specify/scripts/` 成对。
- **常驻指令层边界**：`templates/instructions-template.md` 39,104 B；`.specify/instructions.md` 42,942 B 对 `scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES=43008` 仅余 66 B；H2 节数 template 43 / live 44（既有契约测试钉住）；`templates/instructions-template.md` 中无 Concurrency Obligation 小节。
- **既有相关守卫**：`tests/contract/test_concurrency_units.py`（439 行）、`tests/unit/test_concurrency_check_engine.py`（310 行）、`tests/contract/test_concurrency_declarations.py`（413 行）以及 `test_concurrency_serial_reason.py` / `test_concurrency_class_table.py` / `test_concurrency_coverage.py` / `test_concurrency_dispatch_capability.py` / `test_script_interface_contract.py` 等同目录在位（2026-12-18 `ls` 实测）。
- **环境**：worktree 分支 `131-pre-action-structure-review`；feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；`.specify/specs/131-pre-action-structure-review/requirements.md` 由本阶段就地填写（模板占位；`flow-class-check.py --action lookup --unit-id "spec:131-pre-action-structure-review"` 落盘前返回 `declaration-malformed` rc 1，见 `test-evidence/flow-class-lookup-before.txt`）。

## 既有约束（按指针引用）

- **宪法**：XXV Commission Fidelity（委托原文逐字承载）、XIV One Source of Truth（owner / 指针纪律）、XXI Script Interface Contract（`-h`/`--help`/`--version`/未声明选项）、XVI Fast Fail、XVII Directory Governance、XXVI Gitignore Discipline、XI Dogfooding（两顶帽子）、IX Framework Scope Discipline（零过度工程）、VI Continuous Quality & Observability、IV Test-First & Contract-Driven——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`。
- **并发义务与声明层**：`.specify/shared/definitions/subagent-definitions.md`（§ The Concurrency Obligation 含 Pre-action assessment 段）；`.specify/shared/declarations/facts/` 五份并发 fact 与 `serial-reason.yaml`；`.specify/shared/declarations/facts/quant-record-schema.yaml`（执行量化记录 schema，非本特性编辑面）；`.specify/scripts/python/declaration_reader.py`。
- **脚本与分类契约**：`.specify/shared/definitions/script-interface-definitions.md`；`.specify/shared/definitions/flow-class-definitions.md`；`.specify/shared/declarations/facts/success-criterion-path-values.yaml`。
- **验收与门禁**：`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict / SC `Path`）；`.specify/shared/guidelines/confirmation-gates.md`；`.specify/shared/guidelines/task-complexity-rubric.md`。
- **双身份与分发**：`.specify/shared/definitions/dogfooding-definitions.md` § 2.1（framework source vs client runtime）；`scripts/python/sync-mirrors.py`（唯一镜像生成器，禁止手改镜像）。
- **测试与提交**：AGENTS.md § Testing（唯一入口 `scripts/bash/run-tests.sh`）；`.specify/shared/guidelines/test-execution-efficiency.md`；`.specify/shared/workflow/artifact-commit-step.md`；`.specify/shared/guidelines/gitignore-discipline.md`。
- **既有守卫不回退**：§ 现状锚点 列出的并发相关守卫并存；本线 MUST NOT 削弱既有断言。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Every request passes one structure decision before the first real action (Priority: P1)

A session-holding agent receives a request — from a human user or from an automated surface (dispatched message, scheduled job, webhook) — and, before its first state-changing step or dispatch, runs the one-shot structure review. It is not a new gate: it is the structure face of the pre-action assessment the Concurrency Obligation already requires, with the same trigger, the same run identity and the same reading record. The outcome is a class verdict, an execution shape and a recorded rationale; a trivial request stays a single unit and says why; an automated request gets no exemption; a re-entry without a material change writes no second record; a degraded assessment is recorded explicitly.

**Why this priority**: This is the behavior the feature exists to deliver; without the unified, one-shot trigger every other part is optional advice.

**Independent Test**: Run the seeded trivial-request (typo-fix) scenario through the canonical runner; assert exactly one unit, the class verdict in the same existing reading record, the factual serial reason, and that no second record file appeared in the store.

**Acceptance Scenarios**:

1. **Given** a typo-fix request, **When** the gate runs, **Then** the class is [[STR-001]], exactly one unit is declared, the reading records the existing factual `single-unit` code with the enumerated unit set, and the first state-changing action happens only after the reading exists (SC-003).
2. **Given** a request arriving from an automated surface, **When** it is received, **Then** the same gate runs with no exemption and produces the same record shape (SC-003).
3. **Given** the same request re-entered with no material change, **When** the gate runs again, **Then** no second assessment and no second record are produced; a material change re-baselines inside the same record, naming the superseded reading by its superseded graph digest and the declared change-reason token (SC-003).
4. **Given** an internal skill delegation inside a run that already assessed the request, **When** the delegated skill executes, **Then** it reuses the caller's assessment and reading and writes no second record (SC-003).
5. **Given** the structure facts entry is missing, unreadable or carries an out-of-domain value, **When** the assessment runs, **Then** the reading records `not_evaluated` with a declared degradation reason, the run proceeds as exactly one serial unit with the existing factual code, and no guessed class is recorded (SC-003, SC-007).

---

### User Story 2 - A decomposable request becomes an explicit superagent-subagent execution graph (Priority: P1)

A multi-artifact feature request carries two or more independently verifiable pieces of work. The gate classifies it as decomposable and produces an explicit graph: each unit names its scope, inputs, output paths, write domain, dependencies, one legal carrier and an independent verifier distinct from its executor; the graph declares its unit order (the merge order), its join points and its deterministic merge rule. Units run concurrently through the existing legal carriers when the existing conditions hold; dependent steps wait at their declared join points and merge deterministically in declared order. The reading carries the graph digest, the concurrency triple and the degree rationale.

**Why this priority**: Decomposition is the divide-and-conquer value; the graph is what makes it explicit, assignable and verifiable instead of improvised.

**Independent Test**: Run the seeded multi-artifact scenario; assert two or more admitted units, each declared field present, write domains disjoint, verifiers distinct, the record's graph digest equal to a canonical recomputation, and the merge order stable under replay.

**Acceptance Scenarios**:

1. **Given** a request spanning two disjoint artifacts with a legal carrier available, **When** the gate runs, **Then** the class is [[STR-003]] and the graph declares at least two units, each carrying its declared fields, a legal carrier and an independent verifier (SC-004).
2. **Given** the admitted graph, **When** units execute, **Then** every dependent step consumes no result before its join point, and the merge follows the declared unit order with a stable tie-break (SC-004).
3. **Given** a proposed unit with an intersecting write domain or no independent verifier, **When** it is assessed, **Then** it is not admitted as a concurrent unit; it is merged into its parent or recorded with a refusal reason (SC-004, SC-005).
4. **Given** a recorded graph digest, **When** it is recomputed from the canonical serialization of the declared unit entries in declared order, **Then** the digest equals the canonical recomputation and an unchanged replay is identical (SC-004).

---

### User Story 3 - The degree bound refuses over-splitting (Priority: P1)

An over-eager decomposition proposes to split one coherent edit into several micro-units. The granularity floor rejects units that cannot be independently verified; the coordination-cost test rejects units whose independent execution does not beat the merged path by the declared margin; the unit-count ceiling rejects the excess. Every refused candidate names its failed criterion with evidence and merges into its parent — nothing is silently dropped, and the admitted graph is the smallest shape that still passes.

**Why this priority**: Divide-and-conquer without a degree bound is fragmentation; the bound is what makes the decomposition decision safe and reviewable.

**Independent Test**: Run the seeded over-split scenario; assert each refused unit carries a declared reason from the closed refusal set with its evidence, the admitted count stays within the declared ceiling, and the merged unit is the executor of record.

**Acceptance Scenarios**:

1. **Given** a proposed unit that is not independently verifiable, **When** it is assessed, **Then** it is refused with the declared reason and merged into its parent (SC-005).
2. **Given** a proposed unit whose independent execution does not beat the merged path by the declared margin and no separation obligation applies, **When** it is assessed, **Then** it is refused with the declared reason and merged (SC-005).
3. **Given** a proposal whose admitted unit count exceeds the declared ceiling, **When** it is assessed, **Then** the excess is refused with the ceiling reason — never truncated or silently dropped — and the admitted count never exceeds the ceiling (SC-005).
4. **Given** a unit that passes both the floor and the cost test, **When** it is admitted, **Then** its named gain axis, comparison basis and margin (or the separation-obligation token and its evidence) appear in the recorded rationale (SC-005).

---

### User Story 4 - Requests that must not be decomposed proceed serially with a named code (Priority: P1)

An atomic-acceptance request can only be accepted as a whole; a single-writer request has intersecting write domains; an ordered request fixes a composition order; a request has no legal external carrier. These are not failures — they are the must-not-decompose path. The gate records the shape's serial reason from the existing closed vocabulary with that code's declared evidence form and proceeds as exactly one unit. No new reason code is invented, and a bare placeholder is never evidence.

**Why this priority**: The serializer path is the safe floor of the whole feature; a request that must stay whole needs a named answer, not a guessed split.

**Independent Test**: Run the seeded atomic-acceptance scenario and the three sibling shape scenarios; assert the mapped existing code, its declared evidence form, exactly one unit, and that the serial-reason vocabulary file is unchanged.

**Acceptance Scenarios**:

1. **Given** an atomic-acceptance request, **When** the gate runs, **Then** the class is [[STR-004]], exactly one unit proceeds, and the reading records the existing `single-unit` code with the enumerated representable unit set (SC-006).
2. **Given** a single-writer request, **When** the gate runs, **Then** the reading records the existing `write-conflict` code with the intersecting file-level path set (SC-006).
3. **Given** a request with a fixed composition order, **When** the gate runs, **Then** the reading records the existing `dependency-edge` code with the predecessor id and its completion verdict pointer (SC-006).
4. **Given** a request with no legal carrier, **When** the gate runs, **Then** the reading records `host-no-parallel` or `mechanism-not-yet-landed` by the capability probe's condition with that code's declared evidence form, no new code is coined, and the vocabulary file is unchanged (SC-006).

---

### User Story 5 - One read-only reading explains the structure decision (Priority: P2)

A maintainer inspects why a request was decomposed the way it was: the class and its evidence, the graph identity, the concurrency actually achieved and the degree rationale. All four live in the same concurrency reading record the run already writes; the judgement is read-only and byte-identical across repeated invocations; a missing or malformed block degrades explicitly instead of passing. No MIEB owner exists in this repository (measured 0 hits); the structure reading stands alone and cites no nonexistent MIEB path.

**Why this priority**: The reading is the audit surface and the seeded scenarios' observable outcome; it is P2 only because the behavior it explains must exist first.

**Independent Test**: Invoke the judgement twice on one record and compare outputs byte-for-byte; snapshot the tree before and after to prove zero writes; remove the structure block and assert the explicit degradation; scan for MIEB paths and assert none is named.

**Acceptance Scenarios**:

1. **Given** a completed gate, **When** the judgement runs, **Then** it renders the class verdict, the graph digest, the concurrency triple and the degree rationale from the same existing reading record (SC-007).
2. **Given** identical inputs, **When** the judgement runs again, **Then** the output is byte-identical and nothing is written; a before/after tree snapshot shows zero writes (SC-007).
3. **Given** a record missing or carrying an unreadable structure block, or a block carrying a field outside the declared set, **When** the judgement runs, **Then** it reports an explicit input-error status naming the reason or the offending field, never a pass (SC-007).
4. **Given** a repository with no MIEB owner (measured 0 hits), **When** the structure reading is produced, **Then** it names no nonexistent MIEB owner and stays self-contained; any future MIEB reading remains a separate reading cited by path only, never a gate or input (SC-008).

---

### User Story 6 - Local boundaries, dual-identity delivery and seeded acceptance (Priority: P2)

The port lands in framework sources and reaches this repository's runtime copies through the existing mirror generator; the integration owners stay byte-identical and are cited by pointer only; the engine's declared values are read from the single facts entry; and the four seeded acceptance scenarios run through the canonical test runner with seeded-red provability.

**Why this priority**: The brief requires explicit adjudication of local boundaries (owner differences, MIEB absence, ambient instructions), two-hats delivery, and seeded scenarios; without them the port would either drift or rely on owners that do not exist here.

**Independent Test**: Compare integration owners at source and mirror against the implement-entry baseline; run `sync-mirrors.py --check`; run the mutation drill on one declared fact value; scan the non-spec `shared/` tree for a second declaration; run the four seeded scenarios and their flipped-outcome legs through `scripts/bash/run-tests.sh`.

**Acceptance Scenarios**:

1. **Given** the integration owners named in FR-021, **When** they are compared at framework source and runtime mirror against the implement-entry baseline, **Then** they are byte-identical and the flow-class axis is untouched (SC-008).
2. **Given** the new owner document, facts entry and engine edited in framework sources, **When** `sync-mirrors.py --write` then `--check` runs, **Then** the mirror pairs show zero drift and the same fixture yields the same judgement in source and mirror forms (SC-009).
3. **Given** the engine CLI, **When** invoked with `-h` / `--help` / `--version` or an undeclared option, **Then** it answers per the Script Interface Contract conventions (zero side effect, single identity line, undeclared option non-zero), and the existing `concurrency-check.py reading` verdict on a record carrying the additive structure block is unchanged (SC-009).
4. **Given** one declared fact value mutated (mutation drill), **When** the assessment or judgement runs, **Then** the decision changes with no source edit; an out-of-domain value produces the declared degradation or input error, never a defaulted class (SC-002).
5. **Given** the owner document at framework source and runtime mirror, **When** a fixed-string scan over the non-spec `shared/` tree (this spec directory excluded) runs, **Then** zero second declaration of the class, refusal or boundary sets is found (SC-001).
6. **Given** the four seeded acceptance scenarios (FR-024) executable through `scripts/bash/run-tests.sh`, **When** they run, **Then** each passes and flipping any seeded expected outcome turns its check red (SC-010).
7. **Given** the `**Input**` field and the brief §1.1 originals, **When** a byte-substring comparison runs, **Then** both originals are present byte-for-byte and the deterministic stage gates exit green (SC-010).

---

### Edge Cases

- **不可判定的分类**：证据无法决定分类时，记录不可判定理由并保守回落 `standard`，按恰好一个单元执行——绝不猜测分解。
- **trivial 与可分解并存**：一个 trivial 级请求仍带有两个微小且不相交的改动时，`trivial` 压过分解：一个单元执行，记录既有 factual 串行码，每个候选拆分以 `trivial-tier-anti-fragmentation` 拒绝并以 trivial 层判据行为证据（反碎片化偏置是故意的）。
- **上限绑定**：提议通过粒度下限的候选数超过声明上限时，超出部分以 `beyond-unit-ceiling` 拒绝并合并；按声明提议顺序取前 `ceiling` 个准入，准入数永不超上限。
- **验证者即执行者**：unit 的 verifier 等于其 executor 时该 unit 不是可独立验证的——按既有验证规则（按指针）拒绝或合并。
- **carrier 在评估与派发之间消失**：适用既有失败处理规则（按指针）；unit 重新派发或运行报告 incomplete；已派发但无区间的 unit 令 `effective` 保持既有 `not_evaluated` 字面量。
- **事实条目缺失/不可读/越域**：评估降级为 `not_evaluated` 并记声明理由，运行按恰好一个串行单元与既有 factual 码继续，不记录猜测的分类（FR-018）。
- **运行中规模实质变化**：评估在同一记录内回基线，具名被取代的 graph digest 与 change-reason token（`scope-change` / `admitted-units-change`）；绝不新建第二条记录。
- **自动面请求无人值守**：同一门运行；不可判定分类走保守单单元路径，绝不弹出阻塞提问。
- **结构分类与 flow class 轴并存**：`execution` / `expression` 轴归 `shared/definitions/flow-class-definitions.md`，本特性不改写；结构类只描述分解形态，不重定义验收 oracle。
- **读区块出现未声明字段**：判定拒绝渲染、点名违规字段并以输入错误状态退出，绝不把它强塞进 schema。
- **既有 reading record 顶层 units 与读区块并存**：读区块是权威准入图；顶层单位 id 必须属于读区块声明的 unit 集，集外 id 是读数缺陷；读区块中的 unit 不在顶层列表时按既有失败规则处理（按指针），绝不推断。
- **既有 reading judge 收到附加读区块的记录**：`concurrency-check.py reading` 对携带 `evidence.structure` 的记录判定保持不变（探针实测 pass、rc 0）。
- **MIEB 缺失**：本仓无 MIEB owner/读取面；结构审视不得引用不存在的 MIEB 路径或伪造其读数；若未来某线落地 MIEB，只允许按路径互引的独立读数。
- **常驻指令层**：不新增 instructions 小节；可达性沿既有 Concurrency Obligation 指针路径。
- **读区块条件字段**：`deciding_shape` 恰在 class 为 `must-not-decompose` 时出现；`supersession` 恰在回基线时出现；`degradation_reason` 恰在降级时出现；缺席或多余出现均为读数缺陷。
- **结构面挂接与集成 owner 字节边界**：本特性以独立 owner 文档定义结构面并按指针引用 `shared/definitions/subagent-definitions.md`；该集成 owner 页内不新增反向指针，两树相对实现入口基线逐字节未变；任何未来反向指针是对集成 owner 的另一次显式修订，不属本特性（接受的代价见 § Clarifications 2026-12-18）。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与移植裁决

- **FR-001**: 本规格 `**Input**` 行 MUST 逐字承载派发简报 §1.1 的两段委托原文（「和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.」与用户确认选择「按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项」），含原语言与标点、不翻译、不改写、不概括；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：两段原文字符串作为 `**Input**` 行内容的逐字符子串命中（记录于 `test-evidence/verbatim-check.txt`；SC-010）。
- **FR-002**: `shared/definitions/pre-action-structure-review-definitions.md`（框架源；运行时镜像 `.specify/shared/definitions/pre-action-structure-review-definitions.md` 经 `scripts/python/sync-mirrors.py` 生成）MUST 作为本概念含义的唯一 owner 并被创建，且显式声明其所有权：前置门与一次性规则（含与既有前置评估共享的 run 身份、重入与回基线规则）；四类结构分类及每类的可判定判据与优先级语义（token 次序引用声明事实条目，绝不复述）；执行图义务（八个声明单元字段、声明顺序即合并顺序、join 规则与图良构不变量）；粒度界（粒度下限、可判定协调成本测试、单元数上限）；不可分解形态→串行码映射（总形态优先级与扩展语义；既有串行词表按指针引用）；记录义务（既有 concurrency reading record 内的结构读区块、四可观察量、supersession、一次记录规则）；降级规则；与集成 owner 的边界。它 MUST 对每个机器读值域引用 FR-003 的声明事实条目，并按路径引用 FR-021 的集成 owner；MUST NOT 复述其规则。任何其他文档不得定义这些含义。**可复算判据**：owner 文档在源与镜像同时存在；固定字符串扫描非 spec 的 `shared/` 树（排除本规格目录）找不到 classes / refusal / boundary 集合的第二处声明（SC-001）。
- **FR-003**: `shared/declarations/facts/pre-action-structure-review.yaml`（框架源；运行时镜像 `.specify/shared/declarations/facts/pre-action-structure-review.yaml`）MUST 是本特性全部机器读值域的唯一声明 owner：`structure_classes`（token 集、次序与总优先级）、`coordination_cost`（`axis_domain`、`margin`、`unit`、`obligations` 的 token 与必需证据形态）、`unit_count_ceiling`、`refusal_reasons`（封闭拒绝理由集）、`shape_serial_codes`（形态→串行码映射及优先级次序）、`structure_block`（位置 `evidence.structure`、封闭字段集、条件字段的必现条件、`supersession` 字段与 `change_reasons`）、`digest`（`algorithm`、`canonicalization`、`unit_fields` 八字段声明顺序）、`degradation_reasons`（封闭降级理由集）。该条目 MUST 可被既有 `scripts/python/declaration_reader.py`（YAML 子集 block-subset/v1：块映射/块序列/标量/两空格缩进；不得含 flow collection、anchor/alias、显式 tag 或块标量）加载；具体值域与声明顺序由 clarify 2026-12-18 固定于 § Clarified Declared Value Domains（全部为确定值，plan/implement 不得改标）；该条目 MUST 在 `shared/declarations/contract.yaml` 以追加式平铺注册行（`pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`）先登记、后消费（既有键零改动）；声明值越出所声明域时按 FR-018 降级、绝不回落缺省分类；改一个声明值即改变判定而零源码编辑；评估与判定 MUST 只读该条目，引擎/owner 文档不得复制其中字面值。**可复算判据**：变异演练改一声明值 → 判定改变、零源码编辑；越域值 → 声明降级（SC-002）。
- **FR-004**: MIEB activation 边界（本仓现状：MIEB 不存在）：本仓基线实测 `mieb` / `MIEB` 0 命中，本特性 MUST NOT 虚构或点名不存在的 MIEB owner 路径、声明事实或读取面；结构审视对 MIEB 零依赖、自洽成立——不门控、不消费、不合并任何 MIEB 读数的字段；若未来某线（例如并行线 130）落地 MIEB owner，两个读数 MUST 保持为相互独立的读数，只可互按路径引用，互不替代、互不作门禁或输入；本特性不新增 MIEB verdict、degree、category、candidate 或 trigger。**可复算判据**：全仓 MIEB 路径扫描零引用；无 MIEB owner 时结构审视照常判定（SC-008）。
- **FR-005**: 常驻指令层边界（划界，不新增）：本特性 MUST NOT 向 `templates/instructions-template.md` 或 `.specify/instructions.md` 新增小节，MUST NOT 改动 `scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES` 或既有 H2 节数钉值；可达性沿既有路径——每个执行体按路径抵达 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation 的一次性前置评估，结构面由本特性独立 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md` 承载并仅按指针与该评估挂接（不编辑既有 owner 文件，见 FR-006、FR-021）；具名理由与实测读数（42,942 B vs 43,008 B 预算余 66 B；节数 pin template 43 / live 44）记录于 A-08。**可复算判据**：指令模板与 live 指令文件相对实现入口基线逐字节未变；节数/预算钉值测试保持绿（SC-008）。

#### 统一前置门与一次性规则

- **FR-006**: 行动前结构审视 MUST 是既有一次性前置评估的结构面（同一触发、同一 run 身份、同一读数记录，概念上扩展为判定规模与分解）；该一次性前置评估由 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation（其 Pre-action assessment 段）拥有并按指针引用，结构面的含义、判据与规则由本特性 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md` 独立成文——`shared/definitions/subagent-definitions.md` 相对实现入口基线逐字节未变、不被本特性编辑（FR-021、FR-025、SC-008），两文档只按指针挂接、既有 owner 页内不加反向指针（该页属集成 owner；读法见 § Clarifications 2026-12-18）。它 MUST 在每个 session-holding agent 收到的请求（无论来自人类用户还是自动面）的第一次状态改变动作或派发之前运行；为分类请求所做的证据读取属于门内、不是真实动作。在这一次评估内：既有载体能力探针（按指针：`concurrency-check.py capability`）先作为门内证据被读取——它决定「无合法载体」信号且不是真实动作；随后结构面分类并准入单元；随后既有并发条件（独立性、文件级写域不相交、合法载体、预算）判定该准入单元表，从而一个请求只产生一个形态与一个读数（串行或并发）。本特性 MUST NOT 引入第二评估、第二触发、第二记录、第二存储、第二度量或第二门；内部技能委派经既有 delegation-reuse 载体复用调用方评估并零第二记录；无任何请求类被豁免。**可复算判据**：种子 trivial 请求在同一既有读数记录中恰得一个单元与既有 factual 串行码；store 中无第二条记录文件（SC-003）。
- **FR-007**: 评估 MUST 每请求一次性（one-shot）：无实质变化的重入不产生第二评估与第二记录；请求范围或准入单元的实质变化 MUST 在同一记录内回基线，具名被取代读数（`superseded_graph_digest`）加声明事实条目 `change_reasons` 中的一个 token（`scope-change` / `admitted-units-change`），绝不写第二记录文件；降级评估按 FR-018 显式记录，绝不省略。**可复算判据**：重入场景前后 store 记录集合与条数不变；回基线场景存在 supersession 引用且无新记录文件（SC-003）。
- **FR-008**: 评估 MUST 从封闭四成员域 [[STR-001]]（`trivial`）、[[STR-002]]（`standard`）、[[STR-003]]（`decomposable`）、[[STR-004]]（`must-not-decompose`）中恰指派一个结构分类，每类有可判定判据与记录的证据行；token 集、次序与总优先级 MUST 由 `shared/declarations/facts/pre-action-structure-review.yaml` 的 `structure_classes` 机器读取，owner 文档陈述各判据并按指针引用该次序而不复述：不可分解信号压过任何分解；规模命中任务复杂度 rubric 的 Trivial 层（`shared/guidelines/task-complexity-rubric.md`，按指针引用为规模层级来源、绝不复述其层名/信号/阈值）的请求分类为 `trivial` 且保持恰好一个单元——每个候选拆分在到达「二及以上」测试之前，即以声明事实条目的反碎片化拒绝理由加 trivial 层判据行为证据被拒绝（反碎片化偏置是故意的）；否则经粒度界准入两个及以上单元者分类为 `decomposable`；其余一律为 `standard`，它也是不可判定分类的保守回落（记录不可判定理由）。声明值越域时评估降级 `not_evaluated`（FR-018），绝不回落缺省分类。**可复算判据**：四类各有可判定的判定 fixture（含不可判定回落与越域降级），类域与次序来自事实条目而非源码常量（SC-002、SC-003）。
- **FR-009**: 分类 MUST 约束形态：`trivial` 与 `standard` 产生恰好一个单元并记录既有 factual `single-unit` 串行理由；`decomposable` 产生两个及以上准入单元且无串行码；`must-not-decompose` 产生恰好一个单元并记录 FR-016 映射的串行理由；其他分类不得产生两个及以上单元；记录形态与分类相矛盾时是读数缺陷，绝不是合法变体。**可复算判据**：越形态的 corrupt fixture 被判读数缺陷（SC-003、SC-007）。

#### 显式执行图

- **FR-010**: 在准入分解之处，评估 MUST 产出一张显式 superagent↔subagent 执行图：每个 unit MUST 携带八个声明字段——`unit_id`、`scope`、`inputs`、`output_paths`、`write_domain`、`depends_on`、`carrier`、`verifier`；字段表及其顺序归声明事实条目的 `digest.unit_fields`、字段含义归本特性 owner 文档（本仓无既有 Partition declaration 节，见 A-06）；`carrier` 从既有三种执行模式中择一（按指针引用 `shared/definitions/subagent-definitions.md` § Three Execution Modes；只有两个外部进程载体承载并发是既有 owner 的规则）；`verifier` 是区别于该 unit executor 的独立验证者身份（验证独立性与 objective-analysis 独立性规则按指针引用）；缺任一必需字段的 unit 不被准入。图 MUST 声明其 unit 顺序（即合并顺序）、每条依赖边一个 join 点（消费步骤等待全部前驱 settle 后继续）、确定性合并规则（按声明顺序拼接、回放一致）。图 MUST 满足三条可判定良构不变量（由判定面检查）：`unit_id` 在 run 内唯一；每个 `depends_on` id 解析到更早的声明位置（因此无环）；一条边存在当且仅当依赖 unit 的声明 `inputs` 具名前驱的声明 `output_paths`（边 ⇔ 消费；仅排序边与未声明消费都是缺陷）。**可复算判据**：多制品种子场景得 2+ 准入 unit 且字段齐全、写域不相交、验证者相异；digest 等于规范重算；合并在回放中稳定（SC-004）。
- **FR-011**: 执行该图 MUST 遵循既有并发义务的派发、join、merge 与失败规则（按指针：`shared/definitions/subagent-definitions.md` 与五份并发 fact，尤其 `shared/declarations/facts/concurrency-slot-and-reserve.yaml`、`shared/declarations/facts/concurrency-contract.yaml`）；载体、slot 与 reserve 预算、executor/verifier 分离与 objective-analysis 独立性是既有 owner 的事实，MUST NOT 被复述或替换；本特性不新增任何派发、join、merge、重试或失败规则。**可复算判据**：图上「依赖步骤在 join 点前不消费结果」与声明顺序合并由种子场景验证；既有 owner 字节一致（SC-004、SC-008）。

#### 粒度界

- **FR-012**: 候选 unit 欲被准入 MUST 通过粒度下限：它可被独立验证——携带自己的验收证据且验证者区别于执行者——并按 FR-013 值得其协调成本。任一测试失败的候选 MUST 合并回其父 unit；拒绝 MUST 以声明事实条目封闭拒绝理由集（FR-015）中的一个理由及其证据记录。**可复算判据**：不可独立验证的候选以声明理由拒绝并合并（SC-005）。
- **FR-013**: 协调成本测试 MUST 可判定：仅当该 unit 的独立执行预期在声明事实条目封闭 `axis_domain` 的某一具名轴上，以不低于声明 `margin` 的幅度胜过合并后的单单元路径，或某条封闭分离义务 token（取自事实条目封闭域，每个 token 带其声明证据形态）要求分离执行时，拆分才被准入。事实条目拥有轴域、margin 的值与单位、分离义务 token 集及各 token 的必需证据形态（clarify 固定值：`axis_domain` = `elapsed-time` / `token-consumption` / `named-metric`，`margin` = `0.25`，`unit` = `fraction`，分离义务 token = `write-isolation` / `permission-boundary` / `verification-independence`，见 § Clarified Declared Value Domains）；本规格拥有「margin 显式、机器读、为正且被强制」「分离义务域封闭且每个 token 带证据形态」「记录的理由具名轴、比较基准与 margin，或分离义务 token 及其证据形态」的要求。预期增益是否真实是 agent 的披露裁决，可像任何证据主张一样复核——机制绝不假装测量未来。判定面强制：声明 `margin` 必须可解析为正数（否则 `facts-out-of-domain` 退出 2）；粒度理由行按声明字段判定——出现 `axis` / `comparison_basis` / `margin` 任一键即按轴形态（`axis` ∈ 声明轴域、`comparison_basis` 非空、数值 `margin` 与声明值之差 `< 1e-9`），否则按分离义务形态（`obligation` ∈ 声明 token 集且 `evidence` 非空）；两形态皆不成立或非降级读数缺少准入 unit 的理由行 → finding `degree-rationale-incomplete` 退出 1。**可复算判据**：理由缺轴/margin 或分离义务缺证据形态的 fixture 被判不完整读数；通过测试的 unit 在理由中具名三者（或 token+证据）（SC-005）。
- **FR-014**: 准入 unit 数 MUST NOT 超过声明事实条目中的 `unit_count_ceiling`——一个不少于 2 的整数（clarify 固定为 `4`，见 § Clarified Declared Value Domains），在评估时读取，绝不冻结进源码字面量；小于 2、非整数或非数值与任何其他越域值同样越域；该上限是独立声明值：它约束准入 unit 数，绝不约束运行期派发宽度，且不从 `shared/declarations/facts/concurrency-slot-and-reserve.yaml` 或该 fact 具名的运行期 slot 上限推导（两者仍是其 owner 的值，按指针引用）；派发时两个界取较小者生效，本上限绝不抬高运行期界。超过上限的提议 MUST 将超出部分以 ceiling 理由拒绝并合并——绝不截断、丢弃或静默接受；上限绑定时按声明提议顺序取前 `ceiling` 个准入、其余拒绝。声明上限越域时评估降级 `not_evaluated`（FR-018）；判定面判据：被声明上限约束时 `len(units) > ceiling` → finding `unit-count-exceeds-ceiling` 退出 1。**可复算判据**：上限绑定 seeds（三候选对域内变异上限）练出 `beyond-unit-ceiling` 拒绝与合并；准入数永不超声明值（SC-005）。
- **FR-015**: 每个被拒候选拆分 MUST 携带恰一个来自声明事实条目封闭拒绝理由集的理由（每理由带其声明证据形态），并附上决定它的证据。该集合封闭，只经修订事实条目增长；它包含 FR-008 的 trivial 优先级所用的反碎片化理由，其证据形态是 trivial 层判据行。缺声明理由或缺证据的拒绝是不完整读数。**可复算判据**：over-split 种子场景每条拒绝记录有理由+证据；理由集与事实条目一致（SC-005）。

#### 不可分解路径

- **FR-016**: 携带非可分解信号的请求 MUST 在评估记录该信号的串行理由后作为恰好一个 unit 继续，串行理由取自既有封闭词表 `shared/declarations/facts/serial-reason.yaml` 并采用该码的声明证据形态：single-writer → `write-conflict`（相交的文件级路径集）；固定组合顺序 → `dependency-edge`（前驱 id 加其完成 verdict 指针）；atomic acceptance → `single-unit`（枚举的可表示单元集，规模 0 或 1）；无合法载体 → 当能力探针读出宿主不能运行并行载体时为 `host-no-parallel`（运行期能力探针读数及其落点），当所需载体机制在已交付框架中缺失时为 `mechanism-not-yet-landed`（枚举单元集加具名缺失机制）——由探针条件决定，每次读数恰好一个码。声明事实条目 MUST 声明机器读 `shape_serial_codes` 映射与其优先级次序（clarify 固定映射：`single-writer` → `write-conflict`；`fixed-order` → `dependency-edge`；`atomic-acceptance` → `single-unit`；`no-legal-carrier` → `host-no-parallel` / `mechanism-not-yet-landed`；键顺序即形态优先级，见 § Clarified Declared Value Domains）；本特性 owner 文档拥有总形态优先级与 `deciding_shape` 的写入：single-writer → fixed-order → atomic-acceptance → no-legal-carrier，首个成立的形态决定码；映射中每个码 MUST 是既有词表成员；词表 MUST NOT 被本特性扩展；裸占位符绝不是证据；`budget-reserve` 仍是派发预算条件，绝不是结构形态。**可复算判据**：四个形态种子各自得映射码与声明证据形态；词表文件相对基线逐字节未变（SC-006）。

#### 只读读数与降级

- **FR-017**: 评估结果 MUST 记录在同一 run 的既有 concurrency reading record（交给 `concurrency-check.py reading --record` 的同一记录，沿用既有 per-entry 命名约定），MUST NOT 创建第二记录、存储、索引、缓存或日志。记录 MUST 以既有 `evidence` 载荷下的 `evidence.structure` 块承载结构观测；该块字段集封闭且由声明事实条目声明：`class`、`class_evidence`、`units`、`graph_digest`、`degree_rationale`、`refusals`、`deciding_shape`、`supersession`、`degradation_reason`；条件字段：`deciding_shape` 恰在 class 为 `must-not-decompose` 时出现、`supersession`（`superseded_graph_digest` + `change_reason`）恰在回基线时出现、`degradation_reason` 恰在降级时出现（字段集、`supersession` 子字段与 `change_reasons` 的确定值见 § Clarified Declared Value Domains；判定面校验在场的 `supersession` 引用，不推断其缺席）。记录 MUST 承载四个可观察量：(a) 分类判定及其证据；(b) unit 图 digest——对声明顺序的声明 unit 条目的规范序列化计算的确定 digest（算法、规范化与 `unit_fields` 由同一事实条目机器读）；(c) `requested` / `effective` / `effective_reason` 并发读数，由其既有 fact（`shared/declarations/facts/effective-concurrency.yaml`）计算并拥有，绝不在本特性重定义或重算；(d) 粒度理由——逐 unit 的准入依据，加上每条拒绝的理由与证据。读区块是权威准入图；当记录顶层 unit 列表在场时，其每个 unit id MUST 属于读区块声明的 unit 集（集外 id 是读数缺陷）；读区块中的 unit 缺席顶层列表时按既有失败规则处理（按指针），绝不推断。记录文档 schema 与其判定器仍归既有 owner；附加读区块 MUST 不改变既有 `concurrency-check.py reading` 对该记录的判定（探针实测 pass、rc 0，A-05）。**可复算判据**：种子记录含四可观察量；对象存储目录前后无第二记录；既有 reading 判定在附加块前后一致（SC-003、SC-007、SC-009）。
- **FR-018**: 降级 MUST 显式：当事实条目或必需输入缺失、不可读、结构不完整或携带越域值时，评估 MUST 记录 `not_evaluated`（该字面量归 `shared/declarations/facts/effective-concurrency.yaml`，按指针引用）并附上声明事实条目封闭 `degradation_reasons` 集中的一个理由，作为恰好一个串行 unit 以既有 factual 码继续，绝不记录猜测的分类或猜测的分解。当已记录读区块缺失、不可读或携带声明字段集之外的字段时，只读判定 MUST 报告输入错误状态并具名理由或违规字段，绝不判通过。降级读数是已记录的读数，绝不省略。**可复算判据**：事实缺失/越域/区块缺失/区块含未知字段 fixture 分别产出声明的降级或输入错误（退出 2）；无通过（SC-007）。
- **FR-019**: 一个只读、确定的判定面 MUST 从同一记录判定结构读区块：零写入（无缓存、无网络），同输入产出逐字节相同的输出；渲染四可观察量；既有 reading 动作已拥有的命题（三元组、区间、串行码）按指针引用、不重判也不重算；形态检查将记录中已记录的 `effective_reason` 对照事实条目声明的映射按指针比较、绝不重新推导。读区块含声明字段集之外字段时判定拒绝渲染、具名违规字段并以输入错误状态退出，绝不强塞进 schema。退出码：0 通过（含忠实渲染的降级读数）；1 文档化检查失败（digest 不匹配、分类-形态矛盾、缺/空 class 证据行、图良构缺陷、顶层 unit id 在读区块集外、不完整拒绝、不完整粒度理由、准入数超声明上限、无效 supersession 引用）；2 输入错误（事实条目、记录或读区块缺失/不可读/结构不完整/越域/含未声明字段）。判定面 MUST 按脚本接口契约与既有接口惯例应答（复用 `scripts/python/script_interface_cli.py` 的 `configure_parser` / `guard_argv` / `VersionAction`）：`-h` / `--help` / `--version` 零副作用且 `--version` 输出单行机器可读身份，未声明选项非零退出且不触达主动作。判定面调用形态由 clarify 2026-12-18 固定：`python3 scripts/python/structure-review-check.py --record PATH [--repo PATH] [--json]`（单一动作、无位置参数；`--record` 必填；`--repo` 缺省 `declaration_reader.find_repo()`；`--json` 选择机器面、缺省人可读面；`-h` / `--help` 经 `configure_parser(effects=…, codes=…)`、`--version` 经 `VersionAction` 输出单行 `<script-name> <version>` 并退出 0、未声明选项经 `guard_argv(line, declared=("--record", "--repo", "--json"))` 在触达主动作前非零退出）。两面同源同一内存判定、无时间戳、对相同输入逐字节相同；`--json` 对象键为 `record` / `decision`（`pass` / `fail` / `input-error`） / `reason`（仅输入错误） / `findings`（`{code, detail}` 列表；finding 码 `digest-mismatch` / `class-shape` / `class-evidence-missing` / `graph-well-formedness` / `unit-set-divergence` / `refusal-incomplete` / `degree-rationale-incomplete` / `unit-count-exceeds-ceiling` / `supersession-invalid` / `input-error`） / `class` / `class_evidence` / `units`（计数） / `graph_digest` `{recorded, recomputed, match}` / `concurrency` `{requested, effective, effective_reason}`（逐字渲染记录既有顶层三元组） / `degree` `{rationale, refusals}`；人可读面逐行渲染同名字段。digest 规范重算：对块 `units` 依声明顺序，每个 unit 取八声明字段构造对象后 `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)`，各 unit 序列化以 `\n` 连接，UTF-8 编码取 sha256 小写十六进制（64 hex）。**可复算判据**：两次调用 stdout 哈希相同；前后树快照零写入；缺失/畸形区块退出 2；`-h`/`--help`/`--version`/未声明选项契约测试通过（SC-007）。
- **FR-020**: 只读判定引擎 MUST 位于 `scripts/python/structure-review-check.py`（运行时镜像 `.specify/scripts/python/structure-review-check.py` 经 `sync-mirrors.py` 生成）；其每个声明 token、域、margin 与 ceiling MUST 在运行时经既有 `scripts/python/declaration_reader.py` 从单一事实条目读取（`load_fact`），不得作为源码常量被复制；改一声明值即改变判定而零源码编辑；声明越域值按 FR-018 降级或成为输入错误；仅用标准库、零网络。引擎可携带的协议/位置 schema 常量由声明守卫钉住且不构成域副本：`FACT_SLUG = "pre-action-structure-review"`、`FACT_KIND = "mapping"`、`LITERAL_FACT_SLUG = "effective-concurrency"`（降级字面量 `not_evaluated` 按指针读自其 owner fact）、`DIGEST_ALGORITHM = "sha256"`、`DIGEST_CANONICALIZATION = "canonical-json-sorted-compact-per-unit-newline-joined"`、降级理由位置索引 0–9（`MIN_DEGRADATION_REASONS = 10`）、类域长 4 与位置角色（0 非可分解类 / 2 多单元类）、块角色字段名与必填集合（`class`, `units`, `graph_digest`, `degree_rationale`, `refusals`）、单元/粒度理由/拒绝行字段名、失败关闭回退理由组 `("facts-missing", "facts-unreadable", "facts-out-of-domain")`（仅事实条目不可读路径使用）。**可复算判据**：变异演练与越域 fixture；引擎源码无声明值字面量常量（协议/位置 schema 常量除外并由守卫钉住）；源与镜像一致（SC-002、SC-009）。

#### 边界、集成与验收

- **FR-021**: 本特性 MUST 只以指针集成、MUST NOT 复述下列 owner 的规则：`shared/definitions/subagent-definitions.md`（并发义务、Pre-action assessment、三种执行模式、派发/join/merge/失败规则）；`shared/declarations/facts/` 下五份并发声明 fact（`concurrency-class.yaml`、`serial-reason.yaml`、`effective-concurrency.yaml`、`concurrency-slot-and-reserve.yaml`、`concurrency-contract.yaml`）；`shared/guidelines/task-complexity-rubric.md`；`shared/guidelines/confirmation-gates.md`。这些集成 owner 在框架源与运行时镜像两棵树 MUST 相对实现入口基线逐字节一致（不被本特性编辑）。结构分类轴与 flow class（`execution` / `expression`）轴是不同轴：后者归 `shared/definitions/flow-class-definitions.md`，保持未改动、不被重定义。FR-006 的指针挂接不编辑 `shared/definitions/subagent-definitions.md`；其两树字节未变属本清单核验范围。**可复算判据**：集成 owner 两树字节比较等于基线；非 spec `shared/` 树固定字符串扫描零复述命中（SC-008）。
- **FR-022**: 确认门控 MUST 保持权威：结构审视不新增门、豁免、判据或扩宽 destructive 清单；到达破坏性动作或 governance-kept 面的 unit 在动作前 MUST 经该既有门控确认（按指针 `shared/guidelines/confirmation-gates.md`）；门控拒绝在该既有纪律下停止该 unit，绝不停止整个评估。**可复算判据**：门控扫描零新增 blocking 违规；确认门控 owner 字节一致（SC-008）。
- **FR-023**: 双身份分发：所有新增/改动的框架源（owner 文档、声明 fact 条目、判定引擎）MUST 投影到 `.specify/shared/`、`.specify/scripts/` 运行时镜像，经 `scripts/python/sync-mirrors.py --write` 生成、绝不手改；`--check` 零漂移；源与镜像逐字节一致；同一 fixture 在源形态与镜像形态判定一致。**可复算判据**：`sync-mirrors.py --check` rc 0；镜像对子 `cmp` 一致；双形态同结果（SC-009）。
- **FR-024**: 本特性 MUST 交付经项目唯一测试入口 `scripts/bash/run-tests.sh` 可执行的 seeded 验收场景，至少覆盖四个具名用例：(a) typo 修复请求保持单单元并以既有 `single-unit` 理由记录；(b) 多制品请求分解为两个及以上可独立验证的 unit 且 graph digest 与规范重算一致；(c) 原子验收请求以既有 `single-unit` 码拒绝分解；(d) 过度拆分提议被粒度界以声明理由拒绝且合并后的 unit 成立。每个场景 MUST 可证 seeded-red——若翻转其期望结果检查不变红，则它不算证据；其可观察结果是读数记录加判定输出；场景载体已由 clarify 2026-12-18 固定：`tests/contract/test_structure_review_scenarios.py` 与 `tests/fixtures/structure-review/scenarios/<case>/`（`<case>.reading.yaml` + `expected.json`），翻转腿形式见 § Clarifications。**可复算判据**：四场景及其翻转腿经唯一入口运行全绿（SC-010）。
- **FR-025**: implement 阶段 MUST 只编辑声明目标集：(a) 新 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md`；(b) 新声明 fact 条目 `shared/declarations/facts/pre-action-structure-review.yaml`；(c) `shared/declarations/contract.yaml` 末尾的追加式注册行（`pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`，既有键零改动）；(d) 新判定引擎 `scripts/python/structure-review-check.py`；(e) 测试守卫 `tests/contract/test_structure_review_owner.py` / `test_structure_review_declarations.py` / `test_structure_review_judgement.py` / `test_structure_review_readonly.py` / `test_structure_review_scenarios.py` 与夹具树 `tests/fixtures/structure-review/**`，以及既有 `tests/contract/test_declaration_facts.py` 的仅加性允许键扩展（`POST_131_FACT_KEYS = {"pre-action-structure-review"}`，不削弱任何既有断言）；(f) 本规格目录 `.specify/specs/131-pre-action-structure-review/**` 与 131 注册载体 `.specify/features/131-pre-action-structure-review.md`、`.specify/features.md`（仅 131 行）；(g) 被编辑框架源的生成镜像（`.specify/shared/definitions/pre-action-structure-review-definitions.md`、`.specify/shared/declarations/facts/pre-action-structure-review.yaml`、`.specify/shared/declarations/contract.yaml`、`.specify/scripts/python/structure-review-check.py`，由 `scripts/python/sync-mirrors.py --write` 生成、绝不手改）。FR-021 具名的集成 owner 相对实现入口基线逐字节一致（源与 `.specify/` 两树；核验：`git diff --exit-code <implement-entry-baseline> -- <owner 路径…>` 为空，或与 `git cat-file blob <baseline>:<path>` 字节比较相等）；每个被编辑的 Markdown 或 YAML 制品可解析且无未展开占位符；变更文件集 MUST 不含该集合之外的路径；必须改动集外路径是报告的 scope defect，绝不静默扩围。阶段 wrap-up 记录（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/`、`.specify/retention/`）由记账引擎拥有、按阶段单列提交，不属特性产物变更集。**可复算判据**：变更集与声明目标集之差为空；字节比较与解析检查通过（SC-010）。

### Clarified Declared Value Domains

*clarify 2026-12-18 固定；机器读值域的唯一声明 owner 仍是 `shared/declarations/facts/pre-action-structure-review.yaml`（FR-003），本表固定其裁定值、键序与形状以防止 plan/implement 改标或猜测。*

| Statement key | Clarified value（精确值；列表顺序有意义） |
|---|---|
| Fact identity | `fact: pre-action-structure-review`、`kind: mapping`；可经 `declaration_reader.load_fact` 在 block-subset/v1 下加载；在 `shared/declarations/contract.yaml` 以追加式平铺行 `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml` 登记 |
| `structure_classes` | `must-not-decompose` → `trivial` → `decomposable` → `standard`（声明顺序即总优先级；位置 0 = 非可分解类、位置 2 = 多单元类、其余为单单元类；域长 4） |
| `coordination_cost` | `axis_domain`: `elapsed-time`, `token-consumption`, `named-metric`；`margin`: `0.25`；`unit`: `fraction`；`obligations`: `write-isolation` → `the declared isolation form and the separated file-level write paths`；`permission-boundary` → `the declared permission boundary and the operation that crosses it`；`verification-independence` → `the independent verifier identity and its separate-context basis` |
| `unit_count_ceiling` | `4`（整数 ≥ 2） |
| `refusal_reasons` | `not-independently-verifiable`, `coordination-cost-not-met`, `beyond-unit-ceiling`, `write-domain-intersects`, `trivial-tier-anti-fragmentation` |
| `shape_serial_codes` | `single-writer` → `write-conflict`；`fixed-order` → `dependency-edge`；`atomic-acceptance` → `single-unit`；`no-legal-carrier` → `host-no-parallel`, `mechanism-not-yet-landed`（键顺序即形态优先级；每个码 MUST 是 `shared/declarations/facts/serial-reason.yaml` 的既有成员） |
| `structure_block` | `location: evidence.structure`；`fields`: `class`, `class_evidence`, `units`, `graph_digest`, `degree_rationale`, `refusals`, `deciding_shape`, `supersession`, `degradation_reason`；`deciding_shape_present_when: must-not-decompose`；`supersession.fields`: `superseded_graph_digest`, `change_reason`；`supersession.change_reasons`: `scope-change`, `admitted-units-change` |
| `digest` | `algorithm: sha256`；`canonicalization: canonical-json-sorted-compact-per-unit-newline-joined`；`unit_fields`（八字段声明顺序）: `unit_id`, `scope`, `inputs`, `output_paths`, `write_domain`, `depends_on`, `carrier`, `verifier` |
| `degradation_reasons` | `facts-missing`, `facts-unreadable`, `facts-out-of-domain`, `input-missing`, `input-out-of-domain`, `record-missing`, `record-unreadable`, `block-missing`, `block-unreadable`, `block-field-unexpected`（位置 0–9 固定，最小长度 10） |

补充裁定：

- 降级类字面量 `not_evaluated` 不在本条目重声明，按指针读自 `shared/declarations/facts/effective-concurrency.yaml` 的 `not_evaluated_literal`（`LITERAL_FACT_SLUG = "effective-concurrency"`）。
- `digest` 规范序列化：对块 `units` 依声明顺序，每个 unit 取上述八字段构造对象后 `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)`；各 unit 序列化以单个 `\n` 连接；UTF-8 字节取 `hashlib.sha256(...).hexdigest()` 小写十六进制（64 hex）。
- 校准依据：`margin` `0.25`（fraction）与 `unit_count_ceiling` `4` 采用 ai-harness 099/104 既有校准作移植对照（dated input）；plan 按 A-03 记录标定依据与重开条件，但不得改标。

### 显式排除项（Out of Scope）

- **不新增第二套机制/存储/度量**：不新增第二评估、第二触发、第二记录、第二存储、索引、缓存、日志、指标或注册表；同一触发、同一 run 身份、同一既有 concurrency reading record（FR-006、FR-017）。
- **不改写集成 owner**：不改写或替换 `shared/definitions/subagent-definitions.md`、五份并发 fact、`shared/guidelines/task-complexity-rubric.md`、`shared/guidelines/confirmation-gates.md` 与 `shared/definitions/flow-class-definitions.md`；只按指针引用（FR-021、FR-022）。
- **不新增派发机制**：不新增派发载体、并发机制、验证机制、调度器、队列或传输（FR-011）。
- **不扩展 serial-reason 词表**：词表封闭，MUST NOT 新增码；`budget-reserve` 不作结构形态（FR-016）。
- **不虚构 MIEB**：不改写或创建 MIEB owner/fact；不把不存在的 MIEB 读数接入（FR-004）。
- **不新增常驻指令层小节**：不改 `templates/instructions-template.md`、`.specify/instructions.md` 与生成器的预算/节数钉值（FR-005）。
- **不交互、不阻塞**：分类含糊时不等待人；走保守单单元路径（FR-008）。
- **不持久化结构历史**：不做结构历史、看板或纵向比较；降级时不猜测（FR-018）。
- **不做远程操作**：本线不 push、不 merge、不做任何远程操作。

### Key Entities

- **Structure class（结构分类）**：`trivial` / `standard` / `decomposable` / `must-not-decompose` 之一，由前置门指派并带可判定判据与证据行（FR-008）。
- **Execution graph（执行图）**：声明的 unit 表及其图级顺序、join 点与合并规则；其身份是 unit 图 digest（FR-010、FR-017）。
- **Execution unit（执行单元）**：请求的一个有界片段，带稳定 id、scope、inputs、output_paths、write_domain、dependencies、一个合法载体与独立验证者（FR-010）。
- **Degree bound（粒度界）**：粒度下限与协调成本测试这一对，加上声明的单元数上限，共同决定哪些候选拆分被准入（FR-012、FR-013、FR-014）。
- **Refused split（拒绝拆分）**：被某项界测试拒绝的候选 unit，携带一个封闭集理由及其证据，合并回其父（FR-015）。
- **Structure reading block（结构读区块）**：既有 concurrency reading record 内 `evidence.structure` 的四可观察量块——class 判定、graph digest、并发三元组、粒度理由——带封闭声明字段集（FR-017）。
- **Serial reason（串行理由）**：既有封闭词表中的一个码，具名说明为何某请求作为一个 unit 串行执行（FR-016）。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 结构审视 owner 文档与声明 fact 条目（`shared/definitions/pre-action-structure-review-definitions.md`、`shared/declarations/facts/pre-action-structure-review.yaml`） | in-scope | 本特性 | 不适用（仓内文档/声明交付） | — | owner 与条目落盘、可经 `declaration_reader.py` 读取、每个值域单一声明（SC-001、SC-002） | FR-002, FR-003, FR-008, FR-009, FR-010, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018 | EP-001, EP-002 |
| RS-002 | 只读确定判定引擎 `scripts/python/structure-review-check.py`（及镜像） | in-scope | 本特性 | 不适用（仓内脚本交付） | — | 四可观察量渲染、只读零写、逐字节确定、降级显式、seeded 场景经唯一入口绿（SC-002、SC-007、SC-010） | FR-019, FR-020, FR-024 | EP-002, EP-003, EP-006 |
| RS-003 | 确定性守卫与 seeded 场景（既有测试树内：五守卫模块 `tests/contract/test_structure_review_{owner,declarations,judgement,readonly,scenarios}.py` + `tests/fixtures/structure-review/`，clarify 2026-12-18 固定） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 红/绿用例与翻转腿逐项成立、确定性、零网络、经唯一入口运行（SC-005、SC-006、SC-010） | FR-024, FR-025 | EP-005 |
| RS-004 | 并发义务 / Pre-action assessment / 三种执行模式 owner | signed-contract | 本仓既有（Feature `093`） | `shared/definitions/subagent-definitions.md` 224 行；§ The Concurrency Obligation line 23；Pre-action assessment lines 33–40（2026-12-18 实测） | `shared/definitions/subagent-definitions.md` | 源与镜像相对基线逐字节一致；结构 owner 仅按路径引用、零复述（SC-008） | FR-006, FR-011, FR-021 | EP-001 |
| RS-005 | 并发声明事实（class / serial-reason / effective-concurrency / slot-and-reserve / contract） | signed-contract | 本仓既有（Feature `093`） | 五份 fact 行数 58 / 62 / 35 / 33 / 71；serial-reason 六码封闭词表在位（2026-12-18 实测） | `shared/declarations/facts/serial-reason.yaml` | 五份 fact 源与镜像逐字节一致；词表不扩展；reading schema 归其 owner（SC-006、SC-008、SC-009） | FR-008, FR-014, FR-016, FR-017, FR-018, FR-021 | EP-001 |
| RS-006 | Task Complexity Rubric | signed-contract | 本仓既有 | `shared/guidelines/task-complexity-rubric.md` 19 行四层表在位（2026-12-18 实测） | `shared/guidelines/task-complexity-rubric.md` | 源与镜像逐字节一致；仅按指针引用、零复述（SC-008） | FR-008, FR-021 | EP-001 |
| RS-007 | 确认门控 owner | signed-contract | 本仓既有 | `shared/guidelines/confirmation-gates.md` 149 行两级判据在位（2026-12-18 实测） | `shared/guidelines/confirmation-gates.md` | 源与镜像逐字节一致；零新增门禁/豁免/判据（SC-008） | FR-021, FR-022 | EP-001 |
| RS-008 | 声明读取层与脚本接口 helpers | signed-contract | 本仓既有 | `scripts/python/declaration_reader.py` 496 行、`scripts/python/script_interface_cli.py` 642 行（2026-12-18 实测） | `scripts/python/declaration_reader.py` | 引擎经唯一读取入口读 fact；CLI 契约由既有 helpers 应答（SC-002、SC-007、SC-009） | FR-003, FR-019, FR-020 | EP-002, EP-006 |
| RS-009 | 镜像生成器 | signed-contract | 本仓既有 | `scripts/python/sync-mirrors.py` 861 行；`--check` rc 0（140 files byte-identical；2026-12-18 实测） | `scripts/python/sync-mirrors.py` | `--write` 生成镜像、`--check` 零漂移、双形态同结果（SC-009） | FR-023 | EP-004 |
| RS-010 | 唯一测试入口与确定性门引擎 | signed-contract | 本仓既有 | `scripts/bash/run-tests.sh`、`scripts/python/validate-requirements.py`、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 在位（2026-12-18 实测） | `scripts/bash/run-tests.sh` | validator 退出 0、pre-analyze pass、全量套件相对冻结失败名基线（`<spec-dir>/baseline-failed.txt`，定义见 SC-010）零新增失败名（SC-010） | FR-024, FR-025 | EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（`**Input**` 逐字文本义务）、FR-004（MIEB 边界声明，零运行时能力消费）、FR-005（常驻指令层不新增的边界声明）、FR-007 的 one-shot 纪律表述、FR-022 的确认门控纪律表述不消费新的运行时能力（其验收由 SC-008、SC-010 承载）；FR-019/FR-020 的 CLI 与读取行为已由 RS-002、RS-008 承载。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本仓 Concurrency Obligation / Pre-action assessment / 五份并发 fact / rubric / confirmation gates 在位且按文档行为 | § 现状锚点（行数与 grep 实测；2026-12-18） | verified | — |
| EP-002 | 声明读取层 `declaration_reader.py`（block-subset/v1）可加载新事实条目，引擎可按 `load_fact` 读取 | § 现状锚点（读取层 496 行、子集语法实测；新条目由 plan/implement 落盘） | verified | — |
| EP-003 | 既有 `concurrency-check.py reading` 对携带附加 `evidence.structure` 块的记录判定不变 | § 现状锚点探针（decision=pass、findings=0、rc 0；2026-12-18） | verified | — |
| EP-004 | `sync-mirrors.py` 覆盖 `shared` 与 `scripts` 镜像对子，`--check` 当前零漂移 | § 现状锚点（`--check` rc 0、140 files byte-identical；2026-12-18） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 可收集新增守卫并冻结名字级失败名基线（SC-010 定义：implement 入口 `baseline` 槽位全量运行经 `--names-out` 落 `<spec-dir>/baseline-failed.txt`） | 待 implement 起点（首个任务前）按 SC-010 绑定的参照物实测收集与基线冻结（槽位/全量口径/路径拼写/比较形态 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2；`--names-out` 运行形态 owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs） | unverified | — |
| EP-006 | `script_interface_cli.py`（`configure_parser` / `guard_argv` / `VersionAction`）可被新引擎复用，接口契约可判定 | § 现状锚点（helpers 642 行、defs 在位；2026-12-18） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `093` / `060` / `064` / `070` / `094` / `095` / `122`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The owner document exists at the framework source and the runtime mirror, declares each meaning once — the gate and one-shot rule, the four classes with criteria and precedence, the graph obligations, the degree bound, the mapping and the recording rules — and a fixed-string scan over the non-spec `shared/` tree (this spec directory excluded) finds no second declaration of the class, refusal or boundary sets. **Path**: final
- **SC-002**: The single facts entry exists, is registered in `shared/declarations/contract.yaml` by an append-only line, and owns every machine-read domain named by this specification (values fixed by clarify 2026-12-18); the engine and judgement read it through the existing declaration reader, and changing one declared value changes the decision with no source edit (mutation drill); a declared out-of-domain value produces the declared `not_evaluated` degradation or input error rather than a defaulted class. **Path**: final
- **SC-003**: The gate is unified and one-shot: a seeded trivial (typo-fix) request yields exactly one unit and the existing factual `single-unit` serial reason in the same existing reading record; an unchanged re-entry adds no record; a scan finds no second assessment record or reading store; an automated-surface request gets the same gate with no exemption. **Path**: final
- **SC-004**: A seeded multi-artifact request yields two or more admitted units, each carrying its declared fields, a legal carrier and an independent verifier, with disjoint write domains; the recorded graph digest equals a canonical recomputation; the merge order is stable under replay; the graph well-formedness invariants are judged. **Path**: final
- **SC-005**: The degree bound holds: every refused candidate carries one declared reason and its evidence; the admitted count never exceeds the declared ceiling; a seeded ceiling-binding case exercises the `beyond-unit-ceiling` refusal and its merge; flipping any seeded expected outcome turns its check red. **Path**: final
- **SC-006**: The four non-decomposable shapes yield their mapped existing codes with the declared evidence forms, the serial-reason vocabulary file is byte-identical to the baseline, and the atomic-acceptance seed yields `single-unit` with its enumerated unit set. **Path**: final
- **SC-007**: The judgement is read-only and deterministic: two invocations over one record are byte-identical, a before/after tree snapshot shows zero writes, all four observables render from the same record, a missing or malformed block (or an out-of-set field) degrades explicitly with the input-error status (exit 2), and the engine answers `-h` / `--help` / `--version` with zero side effect and rejects undeclared options non-zero. **Path**: final
- **SC-008**: Integration holds: the owners named in FR-021 are byte-identical to the implement-entry baseline at both trees; the ambient instructions templates/pins are untouched; a scan finds zero restated rule text for the cited owners; the flow-class axis is untouched; confirmation gates stay authoritative; no nonexistent MIEB owner is named. **Path**: supporting
- **SC-009**: Dual identity and interface hold: `sync-mirrors.py --write` projects every new/changed framework source and `--check` reports zero drift; the same fixture yields the same verdict in source and mirror forms; the existing `concurrency-check.py reading` verdict on a record carrying the additive structure block is unchanged. **Path**: supporting
- **SC-010**: The deterministic gates are green and delegation fidelity is verifiable: `validate-requirements.py` exits 0 on this specification, `pre-analyze-check.py --stage requirements` returns pass, the `**Input**` field carries both brief §1.1 originals byte-for-byte, and the full suite through `scripts/bash/run-tests.sh` reports zero new failed test names against the frozen failure-name baseline: the `baseline`-slot full-suite capture taken on the unedited implement-entry tree before the first task via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`, frozen as the sorted failed-test-id name list at `<spec-dir>/baseline-failed.txt`; comparison unit = the failed-test-id name set, allowed delta = empty, judged by the name-level difference `comm -13 <spec-dir>/baseline-failed.txt <closure-slot --names-out capture>` — slot timing/order, full-suite scope, path spelling and comparison form owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2, the `--names-out` capture run form owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs, and the four-anchor / no-recapture rule owned by `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点 / § 测量的取舍：一次执行，一份证据. **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: the owner file read in one pass plus a fixed-string scan over the non-spec `shared/` tree for the class, refusal and boundary declarations; the runtime mirror compared with its framework source.
- **SC-002 Source**: the facts entry read; a mutation drill that changes one declared value and observes the decision change (command line and output captured); the out-of-domain runs.
- **SC-003 Source**: the trivial and automated-surface seeded scenarios' reading records; the store listing before and after re-entry; a fixed-string scan for a second reading path.
- **SC-004 Source**: the multi-artifact scenario's graph, its record and the canonical digest recomputation; the replay's merged artifact comparison; graph well-formedness fixture output.
- **SC-005 Source**: the over-split scenario's refusal lines and their evidence; the ceiling value read from the facts entry; each seeded-red leg's run.
- **SC-006 Source**: the four shape scenarios' readings; the byte comparison of the serial-reason fact against the baseline.
- **SC-007 Source**: two judgement invocations with stdout hashed; a before/after sandbox tree snapshot; the missing/malformed-block runs' exit status and reason; engine CLI contract tests.
- **SC-008 Source**: the owner's boundaries section; byte comparison of the integration owners against the baseline; the restatement scan's hit list; the MIEB-path scan; the instructions templates/pins diff.
- **SC-009 Source**: `sync-mirrors.py --check` output; mirror `cmp`; source-vs-mirror fixture runs; the probe record for the additive `evidence.structure` block through `concurrency-check.py reading`.
- **SC-010 Source**: the validator's exit code and output; the pre-analyzer's output; the verbatim comparison record; the canonical runner's closure-slot captured full output and its `--names-out` failed-test-id list compared against the frozen failure-name baseline `<spec-dir>/baseline-failed.txt` (name-level `comm -13` difference, empty).

## Assumptions

*本阶段无向用户提问；以下缺省裁决与开放点的处置均由 requirements 阶段自行裁定并记录；`/speckit.clarify` 可追加 Q→A 并按裁决回写。*

- **A-01 委托原文与语言**：派发简报 §1.1 的用户授权原文与确认选择行即 canonical，逐字进入 `**Input**`（FR-001）；原文及其语言保持不变，任何转述遵守 Commission Fidelity（宪法 XXV）；FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 移植裁决（全部移植 / 部分移植 / 划界）**：按 § Overview 的裁决表执行；核心能力（owner 定义、声明 fact、只读确定性引擎、结构分类/执行图/粒度界/不可分解映射、读区块、降级、回基线、seeded 场景）全部移植并按本仓命名空间适配（无 `ah-` 前缀）；集成 owner 仅按指针引用且两树字节一致；三项划界（MIEB 缺失、常驻指令层不新增、禁止第二套机制/存储/注册表）具名记录于 FR-004、FR-005 与本表。
- **A-03 值域值由事实条目承载、标定值由 clarify 固定**：类 token 次序、协调成本轴域/margin/单位、分离义务 token 与证据形态、单元数上限、拒绝理由集、shape→code 映射与优先级、读区块字段集、digest 规范化与算法、降级理由集归单一声明事实条目（FR-003）；具体值域与声明顺序已由 clarify 2026-12-18 固定于 § Clarified Declared Value Domains（含 `margin` 0.25 / `unit` fraction、`unit_count_ceiling` 4 等；采用 ai-harness 099/104 既有校准作 dated 对照输入），plan/implement 不得改标；plan 仍按本假设记录标定依据与重开条件。
- **A-04 集成 owner 是边界**：FR-021 具名的 owner 只引用、绝不编辑；结构 owner 与常驻层只按路径点名它们。FR-006 的结构面挂接因此裁定为独立 owner 文档成文 + 纯指针引用（`shared/definitions/subagent-definitions.md` 两树字节未变、页内无反向指针；FR-006、FR-021、Clarifications 2026-12-18）。anti-metric：改边界需多开一份文档、既有页无反向指针；接受，因为编辑它们会造出第二权威。
- **A-05 一条记录、零第二存储**：结构读区块骑在既有 concurrency reading record 的 `evidence` 载荷下 `evidence.structure`；块字段集归本特性事实条目，记录文档 schema 与判定器仍归 `shared/declarations/facts/effective-concurrency.yaml` 与 `scripts/python/concurrency-check.py`。现有 reading 判定对附加顶层键的容忍度已实测（探针 decision=pass、findings=0、rc 0，见 § 现状锚点）；本特性不新增存储，故不新增两写者 fixture。并发开发安全由记录既有 per-entry 命名约定满足——明确记录而非默许豁免。
- **A-06 本仓 owner 差异（适配而非照搬）**：本仓 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation 内以 Pre-action assessment 段落承载前置评估（实测无独立小节标题）；本仓无 `Partition declaration` 节、无 `Condition-(iv)` 表——因此八个 unit 字段的次序归本特性事实条目 `digest.unit_fields`、含义归本特性 owner 文档，shape→code 映射与总形态优先级归本特性 owner 文档与事实条目 `shape_serial_codes`，既有 `serial-reason.yaml` 六码词表按指针引用且不扩展、既有 reading record 单位字段仍归既有 owner。
- **A-07 MIEB 边界**：MIEB 在本仓不存在（`mieb` / `MIEB` 0 命中，2026-12-18 实测；并行线 130 未交付）。本线 MUST NOT 虚构 MIEB owner 或路径；结构审视零依赖 MIEB、自洽判定；若未来落地 MIEB，只允许按路径互引的独立读数，绝不门控、消费或合并字段（FR-004）。
- **A-08 常驻指令层划界**：不向 `templates/instructions-template.md` / `.specify/instructions.md` 新增小节，不改 `generate-instructions.sh` 预算与节数钉值。实测依据：live `.specify/instructions.md` 42,942 B 对 `INSTRUCTIONS_BUDGET_BYTES=43008` 仅余 66 B；H2 节数 template 43 / live 44 被既有契约测试钉住；模板无 Concurrency Obligation 小节，执行体义务按 skill 正文路径抵达，本特性沿同一路径可达（FR-005）。
- **A-09 特性绑定**：按派发简报 §0 固定身份 131 建立；Feature 131 注册为 `Draft`；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫候选并裁定保留或改绑（§ Related Feature）。
- **A-10 注册同趟**：`.specify/features.md` 的 `131` 行（`**Total Features**` 123 → 124）、表头 `Last Updated` 与 `.specify/features/131-pre-action-structure-review.md` 在本阶段同趟建立。
- **A-11 测试与证据**：seeded 场景与守卫在后续阶段（实现/评审）采集；requirements 阶段为文档型阶段，测试预算 E3 记 `status=not-run-docs-only`（六字段行见 `test-evidence/requirements.jsonl`，stage_base=`3ee961a17`）；守卫与场景经唯一入口 `scripts/bash/run-tests.sh` 运行。
- **A-12 结构分类与 flow class 正交**：`execution` / `expression` 归 `shared/definitions/flow-class-definitions.md`，结构类描述分解形态而非验收 oracle；两条轴不互相重定义（FR-021）。
- **A-13 命名遵循 Grounded Naming**：`pre-action-structure-review` / `structure-review-check.py` 等名称来自用户委托切片与 ai-harness 同族兄弟；本仓命名空间 `.specify/`、无 `ah-` 前缀；路径沿用兄弟约定（`shared/definitions/<concept>-definitions.md`、`shared/declarations/facts/<slug>.yaml`、`scripts/python/<name>.py`）。
- **A-14 确认门控权威**：结构审视不新增门、豁免、判据或扩宽 destructive 清单；既有 `shared/guidelines/confirmation-gates.md` 保持权威（FR-022）。
- **A-15 无新增外部依赖**：引擎与守卫只用 CPython 标准库并复用既有 `declaration_reader.py` / `script_interface_cli.py`；零新增第三方依赖（RS 表）。
- **A-16 外部证据非运行时依赖**：ai-harness 099/104 与三份载体仅作只读设计输入（行数 306 / 105 / 921，2026-11-28）；本仓现状以基线 `3ee961a17` 上实测为准；漂移在 plan/implement 报告而不吸收。
- **A-17 开放点已关闭**：标定数值（`margin` 0.25 / `unit` fraction、`unit_count_ceiling` 4）与判定面调用形态（`--record` / `--repo` / `--json`、退出码 0/1/2、输出 schema）已由 clarify 2026-12-18 固定（§ Clarified Declared Value Domains、FR-019、Clarifications）；Q-01 关闭，plan 不再改标。

## Open Questions

- **Q-01**: 声明事实条目的具体标定值（`coordination_cost.margin` / `unit`、`unit_count_ceiling`）与判定面的调用形态（精确旗标拼写）— **disposition: resolved by clarify 2026-12-18**（值域固定于 § Clarified Declared Value Domains；调用形态固定于 FR-019 与 § Clarifications；plan 仅记录标定依据与重开条件，不再改值）。

## Architecture

需求级架构语境（详细设计归 plan；本节不定义 FR/SC）：

- **参与者与触发**：session-holding agent（super agent）在收到请求后、第一次真实状态改变动作或派发前运行既有一次性前置评估；内部技能委派复用调用方评估；自动面请求（派发消息、定时任务、webhook）走同一门无豁免（FR-006、FR-007）。
- **组件与边界**：新增三件——owner 定义（含义）、声明 fact 条目（机器读值域）、只读判定引擎（确定性判定）；其余全部是既有 owner 的边界——Concurrency Obligation 与三执行模式、五份并发 fact、task-complexity rubric、confirmation gates、flow-class 轴、既有 reading record 及其判定器（FR-002、FR-003、FR-019…FR-022）。
- **接口与数据流**：请求 → 既有前置评估（先读载体能力探针，再结构面分类/准入，再由既有并发条件判定）→ 同一 reading record 的 `evidence.structure` 块（class 与证据、units、graph_digest、粒度理由与拒绝、条件字段）→ 只读判定引擎读该块并渲染四可观察量；声明值经 `declaration_reader.py` 读取；引擎按脚本接口契约应答（FR-017、FR-019、FR-020）。
- **约束**：零第二机制/存储/指标；集成 owner 两树字节一致；框架源经 `sync-mirrors.py` 投影为 `.specify/` 镜像；MIEB 缺失边界；常驻指令层不新增小节；既有守卫不回退（FR-004、FR-005、FR-021、FR-023）。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `trivial` | FR-008; facts entry `structure_classes` domain and the seeded trivial scenario |
| `STR-002` | `standard` | FR-008; facts entry `structure_classes` domain and the conservative-fallback assertions |
| `STR-003` | `decomposable` | FR-008; facts entry `structure_classes` domain and the seeded multi-artifact scenario |
| `STR-004` | `must-not-decompose` | FR-008; facts entry `structure_classes` domain and the seeded atomic-acceptance scenario |

**Citation convention**: FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析。

## Clarifications

### Session 2026-12-18（无人值守 clarify 阶段，Mode A，自行裁决并记录）

- Q: FR-006（结构面挂接）与 FR-021（集成 owner 字节一致）的冲突读法如何裁定？ → A: 唯一读法 = **独立 owner 文档成文 + 纯指针挂接**：`shared/definitions/subagent-definitions.md` 在两棵树（`shared/` 与 `.specify/shared/`）相对实现入口基线逐字节一致、不被本特性编辑（FR-021、FR-025、SC-008 不缩窄）；结构面的含义、判据与规则由新 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md` 独立拥有，它按指针引用 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation · Pre-action assessment 段为同一一次性前置评估（同触发、同 run 身份、同读数记录，概念上扩展为判定规模与分解）。代价：既有 owner 页内无反向指针（该页属集成 owner）；接受，可达性经新 owner 文档与既有 § The Concurrency Obligation 入口保持，常驻指令层不新增小节（FR-005）；未来反向指针属另一次显式修订、不属本特性。FR-006 / FR-005 / Overview 裁决表 / A-04 同步改写；FR-021 集成 owner 清单与字节一致判据维持不变。
- Q: 声明事实条目 `shared/declarations/facts/pre-action-structure-review.yaml` 的具体机器读值域如何定？ → A: 固定为 § Clarified Declared Value Domains 的确定值：`structure_classes` = `[must-not-decompose, trivial, decomposable, standard]`（顺序即总优先级与位置角色）；`coordination_cost` = 轴域 `[elapsed-time, token-consumption, named-metric]`、`margin` `0.25`、`unit` `fraction`、分离义务 `write-isolation` / `permission-boundary` / `verification-independence` 各带声明 `evidence_form`；`unit_count_ceiling` = `4`；`refusal_reasons` = 五成员封闭集（`not-independently-verifiable` / `coordination-cost-not-met` / `beyond-unit-ceiling` / `write-domain-intersects` / `trivial-tier-anti-fragmentation`）；`shape_serial_codes` = 四行映射（`single-writer`→`write-conflict`、`fixed-order`→`dependency-edge`、`atomic-acceptance`→`single-unit`、`no-legal-carrier`→[`host-no-parallel`, `mechanism-not-yet-landed`]，键序即形态优先级，码必须是 `shared/declarations/facts/serial-reason.yaml` 既有成员）；`structure_block` = 位置 `evidence.structure`、九封闭字段、`deciding_shape_present_when: must-not-decompose`、`supersession` 两字段与 `change_reasons: [scope-change, admitted-units-change]`；`digest` = `sha256` + `canonical-json-sorted-compact-per-unit-newline-joined` + 八字段顺序 `[unit_id, scope, inputs, output_paths, write_domain, depends_on, carrier, verifier]`；`degradation_reasons` = 十成员封闭集（`facts-missing`, `facts-unreadable`, `facts-out-of-domain`, `input-missing`, `input-out-of-domain`, `record-missing`, `record-unreadable`, `block-missing`, `block-unreadable`, `block-field-unexpected`）。条目 `kind: mapping`、block-subset/v1 可加载，并在 `shared/declarations/contract.yaml` 追加注册行先登记、后消费；`not_evaluated` 字面量按指针读自 `effective-concurrency.yaml`。Q-01 关闭（plan 只记标定依据与重开条件，不改标）。
- Q: 只读判定引擎 `scripts/python/structure-review-check.py` 的 CLI 面、退出码与输出 schema 如何定？ → A: 单一默认动作（无子命令、无位置参数）：`python3 scripts/python/structure-review-check.py --record PATH [--repo PATH] [--json]`；`--record` 必填，`--repo` 缺省 `declaration_reader.find_repo()`，`--json` 选择机器面（缺省人可读面）；`-h`/`--help` 经 `script_interface_cli.configure_parser(effects=…, codes=…)`，`--version` 经 `VersionAction`（单行 `<script-name> <version>`，退出 0），未声明选项经 `guard_argv(line, declared=("--record","--repo","--json"))` 在主动作前非零退出。退出码：0 = 判定通过（含忠实渲染的 `not_evaluated` 降级读数）；1 = 文档化检查失败（finding 码 `digest-mismatch` / `class-shape` / `class-evidence-missing` / `graph-well-formedness` / `unit-set-divergence` / `refusal-incomplete` / `degree-rationale-incomplete` / `unit-count-exceeds-ceiling` / `supersession-invalid`）；2 = 输入错误（`input-error`：事实条目/记录/结构块缺失、不可读、结构不完整、越域或含未声明字段）。两面同源同一内存判定、无时间戳、逐字节确定；`--json` 对象（`sort_keys=True, indent=2, ensure_ascii=False`）键为 `record` / `decision`（`pass`/`fail`/`input-error`） / `reason` / `findings`（`{code, detail}`） / `class` / `class_evidence` / `units`（计数） / `graph_digest{recorded,recomputed,match}` / `concurrency{requested,effective,effective_reason}` / `degree{rationale,refusals}`；人可读面逐行渲染同名字段。协议/位置常量（非域副本、守卫钉住）：`FACT_SLUG` / `FACT_KIND` / `LITERAL_FACT_SLUG` / `DIGEST_ALGORITHM="sha256"` / `DIGEST_CANONICALIZATION="canonical-json-sorted-compact-per-unit-newline-joined"` / 降级理由位置 0–9（最小 10） / 类域长 4 与位置角色（0 非可分解 / 2 多单元） / 块九角色与五必填 / 单元、粒度理由、拒绝行字段名 / 失败关闭回退组 `("facts-missing","facts-unreadable","facts-out-of-domain")`（仅事实条目不可读路径）。digest 规范序列化：每 unit 取八声明字段做 `json.dumps(sort_keys=True, separators=(",",":"), ensure_ascii=False)`，各 unit 串以 `\n` 连接，UTF-8 取 sha256 小写 hex（64）。引擎仅标准库、零网络、零写入。FR-019 / FR-020 同步改写。
- Q: 与既有 concurrency reading record 及 `concurrency-check.py reading --record` 的接缝如何定？ → A: **写者** = 运行中的 session-holding agent 的一次性前置评估（与既有 reading triple 同一写者、同一既有 per-entry 命名约定 `*.reading.yaml` 与既有记录目录）；结构读区块写在**同一记录**的 `evidence.structure`；判定引擎只读、零写入、不建记录/缓存/日志。**顶层 `units`** 为既有可选形态（list；条目 mapping，既有字段 `unit_id` / `dispatched_at` / `settled_at` / `executor_id` / `verifier_id`）；块 `units` 是权威准入图：顶层在场时每个 `unit_id` 必须属于块声明单元集（集外 → finding `unit-set-divergence` 退出 1），条目缺 `unit_id` 或顶层非 list → 输入错误退出 2；块中 unit 缺席顶层列表按既有失败规则处理（按指针），判定面不推断、不补写。**既有 reading 零感知守卫**：`concurrency-check.py reading` 只读其具名顶层键（`requested`/`effective`/`effective_reason`/`pattern`/`units`/`remaining_budget`），不检查额外顶层键；探针实测附加 `evidence.structure` 后 decision=pass、findings=0、rc 0（EP-003）；守卫断言带/不带附加块的既有判定结果一致，且 `concurrency-check.py` 的 actions 集保持五动作（不新增第六动作）。**不重算口径**：结构判定面只逐字渲染记录顶层三元组（缺任一 → `input-missing` 退出 2），`effective` 的区间重叠计算归 `concurrency-check.py reading` 与 `effective-concurrency.yaml`；`must-not-decompose` 形态检查只把已记录的 `effective_reason` 与 `shape_serial_codes` 对应行做成员比较，绝不重新推导或重算。
- Q: 粒度界（margin 比较式、ceiling 绑定）与不完整读数判 1 的精确判据？ → A: **margin**：事实 `margin` 必须可解析为 >0 的数（非数值或 ≤0 → `facts-out-of-domain` 退出 2）；粒度理由行出现 `axis`/`comparison_basis`/`margin` 任一键即按轴形态校验（`axis` ∈ `axis_domain`、`comparison_basis` 非空、数值 `margin` 满足 `|margin − 声明 margin| < 1e-9`），否则按分离义务形态校验（`obligation` ∈ 声明 token 集、`evidence` 非空）；行含未声明字段 → `block-field-unexpected` 退出 2、缺 `unit_id` → `input-missing` 退出 2；两形态皆不成立或（非降级时）准入 unit 缺理由行 → finding `degree-rationale-incomplete` 退出 1。**ceiling**：`unit_count_ceiling` 必须为 ≥2 的整数（否则 `facts-out-of-domain` 退出 2）；判定面 `len(units) > ceiling` → finding `unit-count-exceeds-ceiling` 退出 1；评估侧按声明提议顺序取前 `ceiling` 个准入、其余以 `beyond-unit-ceiling` 拒绝并合并。**拒绝行**：字段封闭为 `candidate_id` / `reason` / `evidence`；`reason` 必须 ∈ `refusal_reasons`、`evidence` 非空字符串或非空字符串列表，违者 finding `refusal-incomplete` 退出 1；额外字段 → `block-field-unexpected` 退出 2。**类-形态**：降级类须恰 1 unit；`must-not-decompose` 须 1 unit + `deciding_shape` 在场（缺 → `input-missing`；不在映射键集 → `input-out-of-domain`）+ 记录 `effective_reason` ∈ 该形态码行 + 非空 `class_evidence` 具名该形态；`decomposable` 须 ≥2 units；`trivial`/`standard` 须 1 unit；非降级 `class_evidence` 缺失/空白 → `class-evidence-missing` 退出 1。**图良构**：`unit_id` 唯一；`depends_on` 只解析到更早声明位置；一条边存在 ⇔ 依赖 unit 的声明 `inputs` 与该前驱的 `output_paths` 有交集，违者 `graph-well-formedness` 退出 1。**降级/条件字段**：`deciding_shape` 仅 `must-not-decompose` 可现（否则 `input-out-of-domain`），`degradation_reason` 仅降级类必现且 ∈ `degradation_reasons`（否则 `input-out-of-domain`）；`supersession` 在场须恰两字段（额外 → `block-field-unexpected`，缺失 → `input-missing`），digest 须 64 位小写 sha256 hex、`change_reason` ∈ `change_reasons`（否则 `supersession-invalid` 退出 1）。
- Q: seeded 验收场景与守卫的落点、声明值域/镜像一致守卫、「可证 seeded-red」翻转腿形式？ → A: 守卫与场景落点（既有测试树，全部经唯一入口 `scripts/bash/run-tests.sh`）：`tests/contract/test_structure_review_owner.py`（owner 源/镜像、所有权、边界指针、非 spec `shared/` 零复述扫描、MIEB 零引用、集成 owner 与常驻指令层字节未变）、`tests/contract/test_structure_review_declarations.py`（fact 源/镜像、block-subset/v1 加载、逐项钉死 § Clarified Declared Value Domains 的值与顺序、`shape_serial_codes` 码均为 `serial-reason.yaml` 成员且词表字节未变、`contract.yaml` 注册行、源/镜像 `read_bytes()` 相等、引擎无域字面量(协议常量除外)、变异演练）、`tests/contract/test_structure_review_judgement.py`（CLI 契约、退出码 0/1/2、四可观察量、digest 重算、形态/拒绝/粒度/图检查、缺失与未声明块字段）、`tests/contract/test_structure_review_readonly.py`（树快照零写入、两次调用 stdout 字节相同、零网络、`concurrency-check.py reading` 加块前后一致、五动作面未变）、`tests/contract/test_structure_review_scenarios.py`（四必名场景 + 形态腿 + 支撑腿 + 翻转腿 + 事实变异演练 + 单记录断言）。夹具树 `tests/fixtures/structure-review/`：`records/`（判定面正/反 readings，含 `conforming-decomposable`、`digest-mismatch`、`class-shape-contradiction`、`class-evidence-missing`、`duplicate-unit-id`、`forward-edge`、`edge-consumption-mismatch`、`top-level-unit-divergence`、`refusal-missing-evidence`、`rebaseline-supersession`、`missing-block`、`block-unreadable`、`unexpected-field`、`zero-unit-trivial`、`must-not-decompose-single-unit`、`must-not-decompose-wrong-code`、`degraded-not-evaluated`）、`mutations/`（`facts-margin-half.yaml`、`facts-margin-out-of-domain.yaml`、`facts-ceiling-two.yaml`、`facts-ceiling-below-two.yaml`、`facts-ceiling-non-integer.yaml`）、`scenarios/`（`typo-fix`、`multi-artifact`、`atomic-acceptance`、`over-split` 四必名 + 形态腿 `single-writer` / `fixed-order` / `no-carrier` + 支撑腿 `bot-request` / `reentry` / `degraded-facts` / `missing-block`；每案 `<case>.reading.yaml` + `expected.json`，`expected.json` 载明 class token、units 计数、digest、refusal 行、mapped serial code/deciding_shape、exit status，无占位符；`over-split` 另含 `ceiling-two` 变异腿与 `reordered` 腿）。**seeded-red 翻转腿形式**：场景测试以同一断言辅助函数 `assert_judgement(case, expected)` 比对引擎读数与 `expected.json`；翻转腿在测试内载入 `expected.json` 后翻转一个期望结果字段（class / units 计数 / digest / refusal reason / serial code / exit status 之一），对同一 helper 以 `pytest.raises(AssertionError)` 断言其变红（仍绿则该场景不算证据）；事实变异演练另证声明值路径：改 margin/ceiling 的副本改变判定而零源码编辑，越域值产出声明降级或输入错误，改 `concurrency-slot-and-reserve.yaml` 的 `slot_cap_default`/`verifier_reserve` 不改变结构 ceiling 与准入决策。
- Q: 提交边界与声明目标集（FR-025）、集成 owner 字节一致核验方式与 `sync-mirrors.py --write` mirror 边界？ → A: 声明的 implement 目标集（FR-025 同步改写）= (a) `shared/definitions/pre-action-structure-review-definitions.md`；(b) `shared/declarations/facts/pre-action-structure-review.yaml`；(c) `shared/declarations/contract.yaml` 末尾追加注册行（`pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`，既有键零改动）；(d) `scripts/python/structure-review-check.py`；(e) 五守卫模块 `tests/contract/test_structure_review_owner.py` / `test_structure_review_declarations.py` / `test_structure_review_judgement.py` / `test_structure_review_readonly.py` / `test_structure_review_scenarios.py` + `tests/fixtures/structure-review/**` + 既有 `tests/contract/test_declaration_facts.py` 的仅加性允许键扩展（`POST_131_FACT_KEYS = {"pre-action-structure-review"}`——现有守卫断言 contract.yaml 键集精确相等，不加则该测试变红）；(f) `.specify/specs/131-pre-action-structure-review/**` 与 131 注册载体 `.specify/features/131-pre-action-structure-review.md`、`.specify/features.md`（仅 131 行）；(g) 生成镜像 `.specify/shared/definitions/pre-action-structure-review-definitions.md`、`.specify/shared/declarations/facts/pre-action-structure-review.yaml`、`.specify/shared/declarations/contract.yaml`、`.specify/scripts/python/structure-review-check.py`。**FR-021 字节一致核验**：基线 = implement 入口提交（`git rev-parse HEAD`，plan 记录）；对集成 owner（`shared/definitions/subagent-definitions.md`、五份并发 fact `concurrency-class.yaml` / `serial-reason.yaml` / `effective-concurrency.yaml` / `concurrency-slot-and-reserve.yaml` / `concurrency-contract.yaml`、`shared/guidelines/task-complexity-rubric.md`、`shared/guidelines/confirmation-gates.md`、`shared/definitions/flow-class-definitions.md`）及其 `.specify/` 镜像副本执行 `git diff --exit-code <baseline> -- <paths>`（或与 `git cat-file blob <baseline>:<path>` 字节比较）应为空；另复核 `concurrency-check.py`、常驻指令层 `templates/instructions-template.md` / `.specify/instructions.md` / `scripts/bash/generate-instructions.sh` 与 `serial-reason.yaml` 字节未变。**mirror 边界**：`sync-mirrors.py` 的 `MIRROR_PAIRS` 把 `shared/` → `.specify/shared/`、`scripts/` → `.specify/scripts/`（scripts 对 STRICT：镜像多余文件报错）、`templates/`、`skills/external|internal`、`agents/` 投影；本特性只在 `shared/` 与 `scripts/` 新增/改动框架源，故 `sync-mirrors.py --write` 只应投影上述四个镜像文件（`--only shared/... --only scripts/...` 可限域），`--check` rc 0；其余 pair 无源改动、不得漂移；镜像绝不手改。阶段 wrap-up 记录（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/`、`.specify/retention/`）由引擎拥有、按阶段单列提交，不属特性产物变更集。
- Q: 特性绑定 reuse-first 复扫（A-09）结论——保留绑定 131 还是改绑候选 093/060/064/070/094/095/122？ → A: **保留新建 Feature 131（Draft），不改绑**。2026-12-18 复扫读数（`.specify/features.md`）：`093` Concurrency by Default = Blocked（并发义务/五份并发 fact/`concurrency-check.py`；本特性只按指针引用，其阻塞不转移）；`060` = Implemented（驱动子代理技能化分解与公用，正交）；`064` = Implemented（并发归属/CLI 档案/生命周期解耦，正交）；`070` = Implemented（阶段/团队边界工作包拆解，边界正交）；`094` = Ready for Review（goal/team 并行绑定模型，正交）；`095` = Ready for Review（super agent 逻辑角色与派发注入，本特性只按指针引用执行图协议）；`122` = Implemented（通信通道，正交）。无候选以「行动前结构审视（四类分类/执行图/粒度界/不可分解映射/结构读区块/只读判定引擎）」为职责；131 索引行与详情文件在位（Draft），`Related Feature` 表维持不变、无改绑义务。
- Q: MIEB 边界（FR-004）与常驻指令层边界（FR-005）复核读数是否仍成立？ → A: **仍成立，FR-004 / FR-005 维持不变**。2026-12-18 在本工作树（feature base `3ee961a17`）实测：`git grep -i -l mieb -- shared scripts skills templates tests src .specify/shared .specify/scripts .specify/instructions.md .specify/constitution.md` 零命中（rc=1）；`pre-action-structure` / `structure-review` 同范围零命中；MIEB 零引用/零依赖、不虚构 owner，未来落地只按路径互引独立读数。常驻指令层：`.specify/instructions.md` 42,942 B、`templates/instructions-template.md` 39,104 B、`scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES=43008`（余 66 B）；H2 节数 live 44 / template 43；模板无 Concurrency Obligation 小节；本阶段零改动 instructions/template/generator，FR-005 的字节未变判据沿实现入口基线核验。
