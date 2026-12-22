# Requirements Specification: SDD Loop Efficiency（SDD 循环效率）

**Requirement Branch**: `136-sdd-loop-efficiency`
**Created**: 2026-12-22
**Status**: Draft
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
<!-- 这两行是特性线类别的唯一声明处，由 /speckit.requirements 语义判定后自动写入，作者可改：
     Flow Class = execution | expression；Flow Type 仅 expression 线有效（owner 的封闭集：
     technique-document / user-manual / reference / runbook / design-note），execution 线写 `-`。
     特性索引与详情至多留指向本行的指针，不复制取值。 -->
**Readers**: spec-kit 维护者、SDD 驱动代理、阶段子代理与测试运行器维护者——需要核对 SDD 循环效率优化（子代理工具批处理与阅读最小化、驱动上下文预算与防延迟交付、写包并行准入与 verifier 成本收敛、定向测试调用开销）的行为契约、owner 落点、保留边界与验收判据的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「阶段子代理默认应怎样批处理工具与最小化阅读、驱动会话上下文如何受控并在阈值前交接续跑、写包何时并行/何时串行以及小包如何合并校验、定向守卫测试如何调用 runner 且不破坏 086/098 契约」时打开本规格，据 FR-001…FR-023 与 SC-001…SC-008 决定 clarify 与后续阶段是否放行
**Input**: User description: "/sdd-loop-driver 在 spec-kit 仓库（/storage/project/cloud-native-ai/spec-kit）完成 SDD 无人值守全流程开发：降低 SDD 驱动与子代理工具往返开销、消除驱动会话上下文过载与监听阻塞，并降低定向守卫测试的进程启动开销（基于 Feature 135 运行实测诊断）。feature_number=136；line_id=136-sdd-loop-efficiency；run_id=r20261222T154500Z-136a；push 未授权（MUST NOT push）；observer=on"

## Related Feature *(mandatory)*

**Feature ID**: 136
**Feature Name**: SDD Loop Efficiency（SDD 循环效率）

**Binding basis（requirements 阶段按派发简报固定身份登记；clarify 阶段按 reuse-first 门复扫确认）**：本线 Feature 编号由委托固定为 `136`、slug `sdd-loop-efficiency`、spec 目录 `.specify/specs/136-sdd-loop-efficiency`、特性详情 `.specify/features/136-sdd-loop-efficiency.md`；master 的 `.specify/features.md` 实测 127 个数据行、无 136 行（也无 135 行；135 是另一条并行活跃线，不在 master 注册表中，不占号不顺延）。按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 复扫相关既有 Feature 与演化规格（2026-12-22 实测，见 `test-evidence/candidate-binding.txt`）：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `058` 无人值守 SDD 循环驱动机制 | Implemented | U0–U6 驱动手册、阶段派发、独立校验与 Wrap-up 记账；其演化规格 `063` / `067` / `075` 承载既有 loop-efficiency 加固切片 | 引用 owner：本特性只在 058 的 owner 文件上做最小增量（明文纪律/守卫/准入规则），不改驱动拓扑、阶段链与哨兵 | 不改绑（固定身份 136） |
| `064` Subagent 并发归属、CLI 能力档案与生命周期解耦 | Implemented | Line Registry、worktree-per-write-line、Ownership Manifest、确定性集成队列、CLI 能力档案 | 引用 owner：写包并行准入复用其 worktree-per-write-line 与集成队列，不新增第二 registry/队列 | 不改绑 |
| `070` 驱动子代理的任务拆解与配合机制 | Implemented | Work Package 模型、wp-gate、SD/VI/WG 契约束、独立校验与确定性集成 | 引用 owner：在 §13/§15、`wp-gate.py` 与契约/钉住测试上扩展并行准入与合并粒度，不改 WP 模型与阶段哨兵 | 不改绑 |
| `069` 执行/表达二元分类、`075` SDD Loop Efficiency（演化切片） | Implemented | flow class 类别轴；快车道、两槽位测试预算、plan 只小修、stream-json 进度与脱离 | 引用 owner：预算与类别契约保持不变；本特性只扩展定向测试调用形态与效率守卫 | 不改绑 |
| `086` Efficient Test Execution、`098` Suite Speed Optimizations（切片） | Ready for Review | 测试默认并发执行契约（`runner-contract-086` C-001…C-016）、fast/full 分档、slow 成员、并行一致性 | 引用 owner：只消费 runner 既有参数面；不改默认并行/marker/分档/退出码/`--names-out` 语义与钉住测试 | 不改绑 |
| `093` Concurrency by Default | Blocked | 并发类别、串行理由闭集、槽位/reserve、有效并发三元组与高序执行体契约 | 引用 owner：直接复用既有闭集与读数三元组（C-069/C-070/C-071/C-073/C-074），不新增码值或第二套并发机制 | 不改绑 |
| `119` Driver Gate Batch | Ready for Review | TDD 重段切包、验证器派发判死、预算授权序列、检查点复发等驱动门级义务 | 正交：引用其切包边界与验证器守卫，不改变其规则 | 不改绑 |
| `134` Skill Delegation | Ready for Review | 技能间委派语义、形态、载荷与后处理记账 | 正交：本特性不新增技能或命令，也不改变技能委派边界 | 不改绑 |

裁定理由：无单一既有 Feature 以「跨阶段提示词骨架 / 驱动上下文预算 / 写包并行准入与 verifier 成本收敛 / 定向测试调用约定」四方向组合为职责；既有 `063`/`067`/`075` 是 058 的演化切片且各自主题较窄，本特性跨四个 owner 面并带独立委托身份，按固定编号新建独立 Feature `136`（`Draft`）。注册义务：`.specify/features.md` 的 `136` 行与 `.specify/features/136-sdd-loop-efficiency.md` 已在 requirements 阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

## Overview

用户委托（逐字承载于 `**Input**`）要求降低 SDD 驱动与子代理工具往返开销、消除驱动会话上下文过载与监听阻塞，并降低定向守卫测试的进程启动开销；委托给出四个期望方向与硬边界（不放宽 U4 / analyze / review 质量门、不放宽 completion sentinel / watcher verdict 语义、不建第二套机制/存储/注册表/运行时、不动 086/098 测试契约红线、不 push）。本规格把这四个方向收敛为可判定、可守卫、可度量的一组行为要求，并明确每个方向的唯一 owner 与保留边界。

本特性不引入新命令、新技能、新守护进程、第二状态存储或第二调度器；全部改动落在框架源既有 owner 文件（`skills/external/sdd-loop-driver/` 的 `SKILL.md` 与 `references/`、`agents/sdd-*.agent.md` 角色族、`skills/internal/implement-feature` / `create-tasks` 提示面、`scripts/bash/run-tests.sh` 仅消费而不改行为、既有声明/契约与守卫测试），并按 `sync-mirrors.py` 投影到 `.specify/` 运行时镜像。四个方向分别由四个既有 owner 面承载：

1. **子代理工具批处理与阅读最小化**：唯一运行时 owner 是 `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段「执行要求（默认纪律，每次派发原样携带）」——提示词是阶段子代理的全部输入，该段的纪律行到达每个阶段子代理；`dispatch-recipes.md`、角色 agent 模板与共享指引只以指针或受守卫的短投影引用，不形成第二定义点。
2. **Driver 上下文预算与防延迟交付护栏**：详细规则 owner 是 `skills/external/sdd-loop-driver/references/state-awareness.md`（驱动者生命周期与重入），`SKILL.md` Hard Requirements 按既有模式携带运行期指针/规则行；复用既有状态脊机读 fence、`loop-state.py snapshot/check-spine/recover` 与既有 `reentry-required` 重入通道，不新建第二状态存储；保持 HR4 / HR5 / HR9 不被削弱。
3. **写包并行准入与 verifier 成本收敛**：运行期 owner 是 `skills/external/sdd-loop-driver/references/decomposition-model.md` §13（调度）与 §15（独立校验），确定性校验面是 `skills/external/sdd-loop-driver/scripts/wp-gate.py`（WG-xx 契约 owner：`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`）；串行理由/槽位/读数闭集 owner 是 `.specify/shared/declarations/facts/{serial-reason,concurrency-slot-and-reserve,effective-concurrency}.yaml`。纯证据/文档型小包按封闭合并判据在切包阶段合并，保持每包独立 fresh-context 校验与 E6 verdict 不破，并如实报告执行形态（C-074）。
4. **定向测试调用开销**：调用约定 owner 是 `skills/external/sdd-loop-driver/references/efficiency-model.md` §2（两槽位测试预算与 `targeted-set-v1` 的唯一 owner 区）；`stage-prompts.md` 第②段测试行、测试预算块、`implement-feature` / `create-tasks` 提示面与 `agents/sdd-*.agent.md` 携带受守卫的投影；`scripts/bash/run-tests.sh` 既有参数面（`--workers` / `--serial` / `--full` / `--names-out`）与 086/098 契约默认行为零改动。定向小集显式 `--workers 4`（或极小/单测选择 `--serial`），全量槽位保持既有默认并行模式。

明确不做（详见 § 显式排除项）：不放宽 U4 / analyze / review 质量门、不放宽 completion sentinel / watcher verdict / 退出码语义、不改阶段链/快车道/两槽位测试预算/plan 只小修约束、不改 086/098 默认并行与 marker 契约、不新增第二状态存储/注册表/ledger/调度器/daemon/运行时依赖、不 push、不触碰 135 线产物与主仓既有脏文件。

## 现状锚点（2026-12-22 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **驱动 owner 文件在位**：`skills/external/sdd-loop-driver/SKILL.md`（297 行；16 条 Hard Requirements）：HR4 状态脊先写后动、HR5 同回合派发+监听与结束会话前写脊、HR8 snapshot 只读、HR9 监听字面量递增 `--iter`、HR16 校验与恢复纪律；`references/stage-prompts.md`（494 行；§ Stage Prompt Skeleton 第②段行 35–45 为默认纪律，测试唯一入口行 44 已声明 runner 但未给定向小集 worker 数约定）；`references/dispatch-recipes.md`（423 行；§ 阶段子代理预算与分段行 53–61、Recipe 7 行 304–358）；`references/decomposition-model.md`（369 行；§13 行 158–196、§15 行 212–228）；`references/state-awareness.md`（212 行；生命周期/watchbeat 行 191–198、`check-spine` 与 `recover` 规则）；`references/watch-model.md`（296 行；§0 不变量、§3.2 `--iter`、§6 宿主适配）；`references/efficiency-model.md`（411 行；§2 测试预算、§2.3 `targeted-set-v1`、§2.7 钉住清单、§4 进度可见与驱动解耦）。
- **既有状态与调度引擎**：`skills/external/sdd-loop-driver/scripts/loop-state.py`（382 行；`--action snapshot|recover|check-spine`，`snapshot`/`check-spine` 只读、`recover` 默认 dry-run；`SPINE_STATE_VALUES` 含 `reentry-required`）；`skills/external/sdd-loop-driver/scripts/wp-gate.py`（`--check plan|preflight|retry`，确定性、stdlib-only、不派发、不写脊；现有 WG-01…WG-18，脚本内实检 WG-04/06/07/08/09/11/13/14/15/16）；`.specify/shared/declarations/facts/serial-reason.yaml`（6 个闭集码：`dependency-edge` / `write-conflict` / `host-no-parallel` / `budget-reserve` / `single-unit` / `mechanism-not-yet-landed`）、`concurrency-slot-and-reserve.yaml`（`slot_cap_default: 6` / `verifier_reserve: 1` / `bound_formula`）、`effective-concurrency.yaml`（`requested` / `effective` / `effective_reason` + `not_evaluated`）。
- **测试 runner 参数面与契约**：`scripts/bash/run-tests.sh`（463 行）支持 `--serial` / `--full` / `--workers` / `--names-out`，默认并行形态 `-n <effective> --dist load`，fast 分档排除 `slow` 并披露 `excluded_slow=`，嵌套运行（`PYTEST_XDIST_WORKER` 已置）自动串行；契约 owner 为 `.specify/specs/086-efficient-test-execution/contracts/runner-contract-086.contract.md`（C-001…C-016）与 `.specify/specs/098-suite-speed-optimizations/contracts/{tier-selection,parallel-consistency}.contract.md`；钉住测试 `tests/contract/test_run_tests_runner_contract.py`（885 行 / 31 测试）、`test_suite_tier_contract.py`（710 行 / 17 测试）、`test_parallel_consistency_contract.py`（504 行）、`test_test_entry_guard.py`（149 行；禁止 raw pytest）。`run-tests.sh` 自身通过 `script_interface_guard` 声明 `--names-out` / `--full` 为自有旗标并 `--pass-through` 转发其余参数。
- **写包/调度/校验钉住测试**：`tests/contract/test_sdd_loop_driver_wp_coordination.py`（1724 行 / 51 测试；SD-01…SD-16 与 VI 契约面）、`test_sdd_loop_driver_wp_gate.py`（348 行 / 11 测试 WG-01…WG-05 与门不写脊）、`test_sdd_loop_driver_wp_model.py`（909 行 / 25 测试）、`test_sdd_loop_driver_efficiency.py`（717 行 / 51 测试 TB-01…TB-10 等）、`test_sdd_loop_driver_skill.py`（664 行 / 26 测试；`G5_DISCIPLINE_LINES` 与三段骨架章节/无残留占位符钉住）、`test_concurrency_*.py`（10 文件；闭集/理由/槽位/读数契约）、`tests/contract/test_test_entry_guard.py`（唯一入口守卫）。
- **135 实测证据（只读复核）**：`.specify/state/135-path-time-positioning.md:468` 的 implement WP plan fence 实测 `"decision":"decomposed"`, `"write_isolation":"shared-tree"`, `"pattern":"serial"`, `"serial_reason_code":"write-conflict"`（10 包串行，未按写面不相交启用 worktree 并发）；`:699` 框架观察记录 driver 主会话上下文约 925k（1M 阈值 92%）时 watcher tool_result 延迟交付 35m40s + 20m06s（约 56 分钟空转）。本阶段以只读脚本扫描 135 运行目录（只读、零写入）实测 707 个文件中 98 个 `raw-*.jsonl` 合计 82.5 MB、最大单文件 12.3 MB（`raw-...-plan.jsonl`）、49 个 `log-*.log`。入口简报转述的 135 细项读数（3172 tool_use / 1607 轮模型调用 / 357.6M input tokens / 3.19M output tokens / plan 2019.6s 中 1891.5s 等待 / driver 148.4M input / 6.27s → 2.33s/1.44s 等）未在本阶段按同一口径逐项独立复核，仅作背景转述，不作为本规格的验收数值。
- **镜像与身份环境**：worktree 分支 `136-sdd-loop-efficiency`；feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；上一阶段完成提交 `3116e2d28`（observer instance）；`.specify/specs/136-sdd-loop-efficiency/requirements.md` 由驱动从模板手工 scaffold（`create-new-requirements.sh` 有意不运行）；写声明前 `flow-class-check.py --action lookup --unit-id "spec:136-sdd-loop-efficiency"` 读得 `declaration-malformed` rc 1（模板占位行，见 `test-evidence/flow-class-lookup-before.txt`）；`sync-mirrors.py --check` 基线 rc 0（`shared/ == .specify/shared/` 150 files byte-identical）。

## 既有约束（按指针引用）

- **宪法**：I Specification-Driven Development、IV Test-First & Contract-Driven、VI Continuous Quality & Observability（根因修复 / 症状抑制不是修复 / 版本控制是备份）、VII Specification-Plan-Task-Implementation Workflow、IX Framework Scope Discipline（零过度工程；框架是提示/文档/脚本框架而非多代理运行时）、XI Dogfooding（两顶帽子：框架源 vs 客户运行时；镜像由生成器产出）、XIV One Source of Truth（owner 与指针纪律）、XVI Fast Fail（修正 vs 决策二元分诊、子代理派发注入）、XVII Directory Governance、XX Efficient Test Execution（测试成本即质量属性；runner 默认与参数归 runner）、XXI Script Interface Contract、XXII Re-Anchoring、XXIV Surface Interface Classification、XXV Commission Fidelity、XXVI Gitignore Discipline——`.specify/constitution.md` § Core Principles。
- **OSOT 与写作/声明纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/token-efficiency.md`（Program-First / Summary-First / 升级阶梯 / 小文件阈值 ≤100 行且 ≤10 KB）；`.specify/shared/definitions/context-management-definitions.md`；`.specify/shared/guidelines/user-facing-comprehension.md`；`.specify/shared/guidelines/fast-fail.md`；`.specify/shared/guidelines/confirmation-gates.md`；`.specify/shared/guidelines/gitignore-discipline.md`；`.specify/shared/guidelines/directory-governance.md`；`.specify/shared/guidelines/temp-directory-discipline.md`。
- **既有机制 owner（只读或最小增量）**：驱动手册与阶段提示/派发/任务拆解/状态感知/监听/效率模型归 `skills/external/sdd-loop-driver/`（`SKILL.md` + `references/`）；superagent-subagent 角色与并发义务归 `shared/definitions/superagent-definitions.md` / `shared/definitions/subagent-definitions.md`；worktree/Registry/集成队列归 064（`references/dispatch-recipes.md` Recipe 7 + `scripts/line-registry.py` + `scripts/integrate-lines.py`）；WP 模型/门/调度/校验契约归 070（`contracts/work-package-model.md`、`wp-gate.md`、`scheduler-and-dispatch.md`、`verification-and-integration.md`）与 093（`contracts/high-order-executors.contract.md`）；并发闭集归 `shared/declarations/facts/{concurrency-class,serial-reason,concurrency-slot-and-reserve,effective-concurrency}.yaml`；测试预算归 075 `contracts/test-budget.md` 与 `efficiency-model.md` §2；测试 runner 契约归 086/098；状态感知与恢复归 `references/state-awareness.md` + `scripts/loop-state.py`（065/133 契约）。
- **验收与测试**：`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict、SC `Path`）；`.specify/shared/guidelines/test-execution-efficiency.md`；AGENTS.md § Testing（唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`；定向小集 `--workers 4` / 极小 `--serial`；全量两槽位既定并行）；`.specify/shared/workflow/artifact-commit-step.md`；`.specify/workflow/git.md`（不 push）。
- **既有守卫不回退**：§ 现状锚点 列出的驱动/runner/WP/并发/测试入口守卫并存；本线 MUST NOT 削弱既有断言，允许同步重钉但断言强度不得降低。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 阶段子代理默认遵守工具批处理与阅读最小化，且有确定性守卫 (Priority: P1)

框架维护者、驱动代理与阶段子代理需要一条唯一、运行时可携带的默认纪律：禁止用 `sed`/`cat`/`grep`/`echo` 对文件做碎片式逐条读取（优先 `Read`/`Grep`/`Glob` 或单次脚本批量提取）、把同批只读检查合并为一次工具调用、只读任务所需行段/条款而非整文件反复注入、批量落笔后一次跑门。该纪律由 `stage-prompts.md` 第②段的默认纪律定义并被确定性守卫固定，所有派发提示词原样携带它；其他 owner 文件只以指针或受守卫的短投影引用，不形成第二定义点。

**Why this priority**: 工具往返与重复整读是子代理侧最大的可避免开销；如果没有单一运行时 owner 与可确定性验证的守卫，纪律会停留在建议文字里并在提示词组装/角色模板间漂移。

**Independent Test**: 读取 `stage-prompts.md` 第②段断言四类条款逐项存在；运行守卫测试确认任一条款被移除即转红（红跑后恢复）；检查 `dispatch-recipes.md`、角色 agent 模板与 `efficiency-model.md` 等相邻面不存在第二定义点或冲突复述；确认既有 G5 纪律行、三段骨架章节与镜像 parity 守卫保持绿。

**Acceptance Scenarios**:

1. **Given** `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段（每次派发原样携带的默认纪律），**When** 查看其纪律行，**Then** 它明确禁止 `sed`/`cat`/`grep`/`echo` 碎片逐文件读取并优先 `Read`/`Grep`/`Glob` 或单次脚本批量提取、要求同批只读检查合并为一次调用、要求只读所需行段/条款而非整文件重复注入、要求批量落笔后一次跑校验门，并指向 `.specify/shared/guidelines/token-efficiency.md` 的摘要优先/升级阶梯作为纪律来源（FR-002；SC-001）。
2. **Given** 一个从第②段移除任一必需条款的变异副本，**When** 运行确定性守卫测试，**Then** 至少一条具名守卫转红并指出缺失条款，恢复后转绿且记录红跑/恢复证据（FR-004；SC-001）。
3. **Given** `dispatch-recipes.md` § 阶段子代理预算与分段、`agents/sdd-*.agent.md` 角色族与 `decomposition-model.md` 等可能描述执行纪律的相邻 surface，**When** 全仓检索该纪律的规则文本，**Then** 规则全文只定义在 `stage-prompts.md` 第②段一处；相邻 surface 仅为指针或受 drift 守卫约束的短运行期投影，既有 G5 默认纪律行与三段骨架章节钉住测试保持绿（FR-003；SC-001、SC-006）。

---

### User Story 2 - Driver 会话上下文有预算与阈值前受控交接，watcher 结果不会因上下文膨胀而延迟阻塞 (Priority: P1)

加载驱动手册的根代理（driver）必须在长跑循环中保持上下文卫生：不回读大 raw stream 日志或整份 evidence，只消费脚本摘要、verdict 计数与 `loop-state.py snapshot` 投影；接近上下文阈值或观测到压缩事件前，把交接写入既有状态脊机读 fence 并进入既有 `reentry-required` 重入通道，而不是等到宿主延迟交付 tool_result 造成数十分钟空转；同时 HR4 / HR5 / HR9 与 watcher 判定/退出码语义不得被削弱。

**Why this priority**: 135 实测中 driver 上下文达到 1M 阈值的 91%–92% 时 watcher tool_result 被宿主延迟约 56 分钟交付；这是整条 SDD 循环最大的单点空转来源，且直接威胁"驱动者存活"不变量。

**Independent Test**: 守卫断言 `state-awareness.md` 与 `SKILL.md` 含上下文预算/禁止 raw 回读/阈值交接/重入字段条款；构造接近阈值与 compaction 两个夹具场景，验证交接写入状态脊机读 fence 后 `loop-state.py check-spine` pass 并可经既有重入/恢复通道续跑；构造 watcher 延迟交付场景，验证通过 `--once`/snapshot 重导权威状态而不误判 TIMEOUT/DONE；检查 HR4/HR5/HR9 原文与既有 watcher 测试保持绿。

**Acceptance Scenarios**:

1. **Given** driver 需要消费 watcher 状态、verdict、evidence 或日志，**When** 它读取这些数据，**Then** 它 MUST NOT 把 `raw-*.jsonl`、大 `log-*.log` 或整份 evidence 原文读入自身上下文；只消费脚本摘要、verdict 计数/失败名、`git diff --stat` 或 `loop-state.py --action snapshot` 的字段投影，每个 driver 工具输出的摘要规模不超过 `token-efficiency.md` 的小文件阈值（≤100 行且 ≤10 KB），超限读取仅在编辑目标或记录理由的升级例外下允许（FR-005；SC-002）。
2. **Given** driver 观测到上下文使用达到配置窗口的 80%，或宿主已触发一次压缩事件（二者先到为准），**When** 它准备继续下一阶段/下一监听窗口，**Then** 它 MUST 先把交接写入既有状态脊机读 fence（当前阶段、attempt、最近判定、证据指针、`next_action`），把 `spine_state` 置为 [[STR-003]] 并按 HR5 显式上报，随后只经既有重入/恢复通道续跑，不丢失运行中的子进程身份、不重派已完成阶段、不建第二状态存储（FR-006；SC-002）。
3. **Given** 一个 watcher tool_result 在窗口/期限之后才交付或被宿主移入后台，**When** driver 处理它，**Then** 它 MUST 用 `watch-target.sh --once` 与 `loop-state.py snapshot` 重导权威状态，按既有 U4/U5 规则路由，不把晚到的 `DONE`/`FAILED`/`ANOMALY` 误判为超时，也不因窗口到期伪判完成；HR4（先写脊后动）、HR5（同回合派发+监听、结束会话前写 `stalled`/`reentry-required`）、HR9（字面量递增 `--iter`）与 watcher 判定/退出码保持原文有效（FR-007；SC-002）。
4. **Given** `state-awareness.md` / `SKILL.md` 的上下文预算与交接条款被变异删除一条，**When** 运行守卫测试，**Then** 至少一条具名守卫转红，恢复后转绿；既有 `loop-state.py` 契约测试与 watcher 守卫不被削弱（FR-008；SC-002、SC-007）。

---

### User Story 3 - 互不重叠写包在依赖就绪时按 worktree 隔离并行调度，串行须具名理由并如实报告形态 (Priority: P1)

driver 在 implement 等阶段拆出多个写包时，只要写包依赖已就绪、`owned_paths` 文件级两两不相交且存在合法进程承载，就必须选择 worktree-per-write-line 隔离并并发调度（受既有 slot 上限与 verifier reserve 约束），而不是一律落入 `shared-tree` 串行；只有写域相交、依赖未满足、宿主不能并行、预算 reserve 不足或单单元等封闭情形才允许串行，并必须记录闭集 `serial_reason_code` 与其证据形态及 `requested`/`effective`/`effective_reason` 读数；实际执行形态按 C-074 如实披露，绝不把串行呈现为并发。

**Why this priority**: 135 implement 的 10 个写包以 `write_isolation: shared-tree` 串行（effective=1）跑完，说明已有 worktree 并发条款缺少可判定的准入与拒绝判据；并行准入是把串行 implement 墙钟压缩到可控范围的核心。

**Independent Test**: 构造调度夹具（两个就绪且写域不相交的写包、一个写域相交或依赖未就绪的写包集）运行调度模拟与 `wp-gate.py` 校验，断言前者按 `write_isolation=worktree` 并发（effective≥2）而后者串行且必须带闭集理由码+证据；确认 plan 声明串行却无有效理由时门禁拒绝；确认 C-074 报告与实际形态一致且既有 SD/WG/VI 钉住测试保持绿。

**Acceptance Scenarios**:

1. **Given** 阶段存在 ≥2 个就绪写包（其 `depends_on` 均已有 ledger `verdict=pass` 与证据指针）、`owned_paths` 文件级两两不相交且存在合法进程承载，**When** driver 调度，**Then** 它 MUST 选择 [[STR-001]]（经既有 worktree-per-write-line / child line + 集成队列），在既有 slot 上限内并行派发并记录实际 `requested`/`effective`/`effective_reason` 读数（`effective` > 1）；不新增调度器、队列或 registry（FR-009；SC-003）。
2. **Given** 写包 `owned_paths` 相交、依赖未就绪、宿主无合法进程承载、预算扣除 reserve 后不足或可表示单元 ≤1，**When** 不启用并行，**Then** driver MUST 记录 `serial-reason.yaml` 闭集内的理由码及其声明证据形态（如 `write-conflict` / `dependency-edge` / `host-no-parallel` / `budget-reserve` / `single-unit`）与三元组读数；[[STR-002]] 下写包独占（write-alone）规则保持；不得沉默串行或编造理由（FR-009、FR-011；SC-003）。
3. **Given** 一个 `decision=decomposed` 计划声明多个就绪且写域不相交的写包却以 [[STR-002]] 串行且没有有效闭集理由码/证据，**When** 运行 `wp-gate.py` 的 plan/preflight 校验，**Then** 门禁给出可区分 finding 并拒绝/要求一次修复；合法的 [[STR-001]] 并发计划被接受；正反夹具与变异红跑均有守卫覆盖（FR-010；SC-003）。
4. **Given** 一次已发生的执行，**When** driver 写入状态脊/ledger/checkpoint 与收尾报告，**Then** 它 MUST 按 C-074 报告真实执行形态（含串行时的理由码与证据），不得把串行运行呈现为并发；C-069 逐阶段自声明覆盖、C-070 逐阶段读数、C-071 每次派发携带能力裁决与槽位上限、C-073 先划分后派发的既有钉住测试保持绿（FR-011；SC-003、SC-007）。

---

### User Story 4 - 纯证据/文档型小包按封闭判据合并，verifier 次数收敛但每包独立校验原则不破 (Priority: P2)

阶段内若存在多个只产出证据或文档（不触碰源码/测试/模板/代理/技能/脚本）的小写包，切包阶段必须按封闭判据把它们合并为更少的有界包，从而减少低价值串行 verifier 次数；合并后的每个包仍由恰好一个全新上下文的独立 verifier 校验，覆盖其全部枚举输出与验收准则，缺失/不可读/歧义 verdict 仍判 fail，不引入第二套校验机制。

**Why this priority**: 135 implement 每包固定接一次 fresh-context verifier，串行 verifier 累计约 21.7 分钟；纯证据/文档小包的逐包校验价值低于其串行成本，但必须在不削弱独立校验原则的前提下收敛。

**Independent Test**: 构造 3 个纯证据/文档小包夹具，断言按规则合并为 1 个有界包且 `required_outputs` 枚举全部原输出、仅发生 1 次独立 verifier 派发并产生覆盖全部准则的 E6 verdict；构造含代码/测试写路径或超出既有有界上限的夹具，断言合并不适用；确认 VI-01…VI-06 / SD-09…SD-12 与既有模拟器测试保持绿。

**Acceptance Scenarios**:

1. **Given** 同一阶段存在 ≥2 个只写文档/证据文件的小写包，**When** 切包器决定包集，**Then** 在合并后仍满足既有单包有界上限（`bounded_by` / 现有阶段子代理预算 owner）且不引入依赖环/不破坏输出覆盖时，MUST 合并为更少有界包，其 `required_outputs` 逐一枚举原包输出；若任一原包含源码/测试/模板/代理/技能/脚本写路径或合并越界，则 MUST NOT 合并（FR-012；SC-004）。
2. **Given** 一个合并后的有界包落地完成，**When** driver 校验，**Then** 它仍由恰好一个与执行者隔离的全新上下文 verifier 校验并写出既有 E6 verdict，覆盖该包全部验收准则与枚举输出；verdict 缺失/不可读/畸形/歧义仍判 fail，包自报/哨兵不得推断成功；不新增批量 verifier 载体或第二个 verdict 位置；夹具断言合并夹具的 verifier 派发数严格小于原包数且覆盖完整（FR-013；SC-004）。

---

### User Story 5 - 定向守卫测试的调用约定统一指向单一 owner，小集显式 `--workers 4` / `--serial` 且全量槽位保持默认并行 (Priority: P1)

阶段子代理、实现子代理与命令提示面在运行定向小集守卫时必须遵守同一调用约定：经唯一入口 `run-tests.sh`，极小/单测选择显式 `--serial`，一般定向小集显式 `--workers 4`；全量槽位（implement 起点 baseline 与 review 后 closure）保持既定 `--full --names-out` 默认并行形态（不显式加 worker 标志）。约定正文只在一个 owner 定义，提示词骨架、测试预算块、`implement-feature` / `create-tasks` 提示面与角色 agent 模板只做受守卫的投影/指针；`run-tests.sh` 的默认并行、marker 语义、分档、退出码与 `--names-out` 语义不改。

**Why this priority**: 高频定向守卫调用在默认 `-n auto` 下每次起满机器核数 worker 并做 slow/serial 预枚举，进程启动开销直接落在每个阶段的墙钟上；调用层修正成本最低且不动受契约保护的 runner 行为。

**Independent Test**: 守卫读取归属 owner 与各调用面文本，断言定向调用 tokens、分档规则、全量槽位例外与指针存在且任意一处漂移即红；检查 086/098 契约测试未被修改/削弱且全绿；对代表性子集分别以默认与约定显式参数经 runner 运行，记录结果集/退出码相同、mode 显示 worker 数受控，并记录耗时对比。

**Acceptance Scenarios**:

1. **Given** 任一阶段需要运行定向守卫小集，**When** 构造 runner 命令，**Then** 选择为单个测试节点或单测文件时 MUST 经唯一入口 [[STR-007]] 携带 [[STR-005]]；一般小集 MUST 携带 [[STR-004]]；全量槽位命令保持 [[STR-006]]（不显式加 worker 标志）；`run-tests.sh` 的 exit code 与 `--names-out` 语义不变（FR-015；SC-005）。
2. **Given** `efficiency-model.md` §2（两槽位测试预算与 `targeted-set-v1` owner）与调用面（`stage-prompts.md` 第②段与测试预算块、`skills/internal/implement-feature/SKILL.md` 测试段、`skills/internal/create-tasks/SKILL.md` 测试任务指引、`agents/sdd-implement-coordinator.agent.md` / `agents/sdd-implement-executor.agent.md`），**When** 运行守卫审查，**Then** 规则正文只在 owner 定义，各调用面携带受 drift 守卫约束的 operative tokens 或指针，且全仓无 raw pytest 调用（`test_test_entry_guard.py` 保持绿）（FR-016；SC-005、SC-006）。
3. **Given** 086/098 runner 契约测试与 runner 脚本，**When** 本特性完成改动后对照，**Then** 默认并行 `-n <effective> --dist load`、`--serial` 一等地位、嵌套运行串行、无 xdist 回退、fast/full 分档、`slow` 排除计数行、`--workers` 参数校验、退出码 0/1/2、`--names-out` 单一排序失败名清单语义均未被修改，钉住测试未被削弱且全绿；代表性子集记录显示显式约定与默认调用的结果集/退出码一致且 worker 数受控（FR-017、FR-018；SC-005、SC-007）。

---

### User Story 6 - 四方向 owner 单一、复用-first、镜像一致、委托保真与范围闭合 (Priority: P2)

每个方向有且仅有一个规则 owner，其他位置只以指针或受守卫投影引用；不新增第二套机制/存储/注册表/运行时/依赖；框架源改动经既有 mirror 生成器投影且零漂移；既有守卫生效且未削弱；委托原文 `**Input**` 逐字保留；U4/analyze/review 质量门、哨兵/watcher 语义、阶段链、两槽位预算与 086/098 契约红线不变。

**Why this priority**: 这是所有方向的横切保障与验收底线，确保效率优化不以质量/契约/双身份漂移为代价。

**Independent Test**: 结构化扫描每个方向只有一个定义点且投影有 drift 守卫；检索无新增 daemon/scheduler/registry/ledger/store/运行时/依赖；`sync-mirrors.py --check` 零漂移且客户端中性；对委托原文与 feature base 变更集做包含性判定；校验被改既有钉住测试不削弱且至少一次变异演练转红。

**Acceptance Scenarios**:

1. **Given** 四个方向的最终改动，**When** 执行结构化检索与守卫检查，**Then** 每个方向的规则正文只在其声明 owner 出现（方向 1 `stage-prompts.md` 第②段；方向 2 `state-awareness.md` + `SKILL.md` 运行期指针；方向 3 `decomposition-model.md` §13/§15 + `wp-gate.py`；方向 4 `efficiency-model.md` §2），其他位置为指针/受守卫投影；不存在第二套存储/注册表/ledger/调度器/daemon 或新依赖；镜像由 `sync-mirrors.py` 生成且 `--check` 零漂移；客户端中性（FR-019、FR-020；SC-006）。
2. **Given** 本线相对 feature base 的完整变更集与委托原文，**When** 执行验收核验，**Then** `**Input**` 行在比较窗口（`User description: "` 前缀与行末闭引号之间）与委托原文逐字节一致（283 字符 / 453 字节 / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`）；四方向均有 FR 与 final-path SC 承载；未放宽 U4/analyze/review 质量门、完成哨兵、watcher verdict/退出码、阶段链、快车道、两槽位预算或计划小修约束；未触碰 135 线产物与主仓既有脏文件；未 push（FR-001、FR-021、FR-022；SC-007、SC-008）。

---

### Edge Cases

- **写包写域相交**：两个就绪写包的 `owned_paths` 有任意文件级交集或包含关系 → 不得并行，记录 `write-conflict` 与相交路径集合证据；`shared-tree` 下仍执行 write-alone。
- **依赖边未满足**：写包 `depends_on` 的任一前置尚未取得带证据指针的 `verdict=pass` → 保持 `blocked`，串行理由只能取 `dependency-edge` 并附前置 id 与完成证据指针。
- **无合法进程承载**：宿主无法起 fork/subprocess 进程承载 → 记录 `host-no-parallel` 与该次能力探针读数；不得把宿主 in-process subagent 计作并行承载。
- **预算 reserve 不足**：扣除 `verifier_reserve` 后可用槽位 <2 → `budget-reserve`，附扣减前后读数。
- **单单元/不可拆**：可表示单元集大小 ≤1 → `single-unit`；这是 factual 理由，不计为并发失败或违规。
- **worktree 隔离不可用或路径冲突**：目标 worktree 已存在/跨文件系统/另一活动写线占用 → 显式失败或按既有机制排队/串行，不得复用或删除他线 worktree，也不得静默退回 shared-tree 而不记理由码。
- **合并边界越界**：纯文档/证据小包合并后超过既有单包有界上限、或合并会引入依赖环、或其中任一包含代码/测试/模板/代理/技能/脚本写路径 → 不合并，保持原包与逐包独立校验。
- **合并包校验失败**：合并后的有界包 verdict 缺失、不可读、畸形或歧义 → 判 fail，依赖保持 blocked，不推断成功，不拆分或另起第二 verdict 载体。
- **driver 命中上下文阈值时仍有 detached runner 存活**：driver 写状态脊交接并置 [[STR-003]]，不得 kill 子进程、不得删除证据、不得丢失 runner 身份；接管方或续跑方先用一次 `--once` 快照与 `loop-state.py --action snapshot` 重导状态，已终止的直接进 U4/U5，未终止的继续监听。
- **driver 无上下文计量读数**：宿主未暴露 token 使用量时，以宿主压缩事件作为触发，并在下一安全边界（窗口返回或包结算）执行同一交接/重入规则；不得凭猜测声明未达阈值。
- **Watcher tool_result 晚到或超时**：窗口到期与 tool_result 延迟交付不是阶段超时；收到 `TIMEOUT` 后先跑 `--once` 最终快照，若 status/sentinel 已到按 U4/U5 路由；`pid=alive` 且 `heartbeat=fresh` 时不得仅凭 TIMEOUT 停线或杀进程。
- **Driver 试图整读大文件**：机器管理数据文件（raw stream、live log、整份 evidence）禁止整读入 driver；编辑目标或未超小文件阈值（≤100 行且 ≤10 KB）除外；其他情形按 `token-efficiency.md` 升级阶梯并记录理由。
- **阶段提示词缺条款/漂移**：`stage-prompts.md` 第②段与相邻投影中任一处缺少或改坏必需条款 → 确定性守卫转红并阻断该改动；派发提示词不得绕过骨架另行删改纪律行。
- **定向小集选择形态变化**：单测试节点/单测文件使用 [[STR-005]]；多个文件的定向小集使用 [[STR-004]]；超过定向小集范围须按两槽位预算 owner 处理，不得借定向之名跑全量或反过来把全量槽位降级。
- **定向调用参数畸形**：`--workers 0`、非整数或空值 → runner 维持既有命名错误并退出 2，不得静默回退单 worker；`--serial` 与 `--workers` 同时出现时按 runner 既有规则处理，本特性不改写。
- **嵌套运行/环境差异**：在已有 `PYTEST_XDIST_WORKER` 的并行 worker 内再次调用 runner 时维持既有 nested 串行语义；核心数少于 4 或缺少 xdist 时维持既有 runner 行为（缺引擎回退完整串行），调用约定不得假设额外能力。
- **全量槽位命令**：implement 起点 baseline 与 review 后 closure 只按 [[STR-006]] 运行默认并行；不得为"统一"而强制加 [[STR-004]]；`--full` 与 `--names-out` 语义、fast/full 分档与 `slow` 排除计数保持。
- **既有钉住测试冲突**：若某条新条款触碰既有钉住字面量（如 `host-no-parallel-native` 的 dated record、G5 纪律行、`efficiency-model` 两槽位行），同趟更新钉住测试并保持断言强度，删除/跳过/弱化断言一律禁止。
- **镜像与双身份**：只改框架源（`skills/`、`shared/`、`templates/`、`agents/`、`scripts/`），镜像由 `sync-mirrors.py` 生成；MUST NOT 手改 `.specify/` 镜像或只改运行时副本。
- **隔离边界**：135 线 worktree/状态脊/临时目录只读（证据复核不写入、不 kill 其进程）；主仓 `.specify/trigger/index.json` 等既有脏文件不提交不还原；不 push。
- **委托原文窗口**：`**Input**` 行 MUST 在 `User description: "` 前缀与行末闭引号之间与原文逐字节一致（含中文标点、全角分号、原语言），不翻译、不改写、不概括。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `requirements.md` 的 `**Input**` 行 MUST 在比较窗口（`User description: "` 前缀与行末闭引号之间）逐字保留派发简报 §1.1 的用户委托原文（283 字符 / 453 字节 / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`），四个期望方向与全部硬边界（不放宽质量门/哨兵、不动 135、不改主仓脏文件、不破坏 086/098 契约、不 push）MUST 在 FR/SC/Assumptions 中逐项承载或以显式 non-goal 处置，不得静默丢弃或改写成更窄范围。
- **FR-002**: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段「执行要求（默认纪律，每次派发原样携带）」MUST 是阶段子代理工具批处理与阅读最小化纪律的唯一运行时定义 owner；该段 MUST 新增并原样携带可核验纪律行：(a) 禁止用 `sed`/`cat`/`grep`/`echo` 做碎片式逐文件读取，优先 `Read`/`Grep`/`Glob` 或单次脚本批量提取；(b) 同批只读检查合并为一次工具调用；(c) 只读任务所需行段/条款而非整文件反复注入；(d) 批量落笔后一次跑校验门；纪律行 MUST 以 `.specify/shared/guidelines/token-efficiency.md` 的摘要优先/升级阶梯为来源指针，不复制其阈值表。
- **FR-003**: 方向 1 的相邻 surface（`references/dispatch-recipes.md` § 阶段子代理预算与分段、`references/decomposition-model.md` 的任务分解提示面、`agents/sdd-*.agent.md` 角色族与任何共享 workflow 指引）MUST 仅为指向 `stage-prompts.md` 第②段的指针或受守卫的短运行期投影，MUST NOT 复述或改写该纪律形成第二定义点；派发提示词组装 MUST 原样携带第②段纪律行，不得绕过或删改。
- **FR-004**: 方向 1 MUST 有确定性守卫（contract 测试或等价守卫）逐项断言 `stage-prompts.md` 第②段含 FR-002 的每类条款，并对移除/篡改任一条款的红跑敏感（记录变异演练红跑后恢复）；既有 G5 纪律行钉住、三段骨架章节/无残留占位符钉住与镜像 parity 守卫 MUST 同趟更新为覆盖新增内容且断言强度不得降低。
- **FR-005**: `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期（必要时同步 `SKILL.md` Hard Requirements 运行期指针）MUST 是 driver 上下文预算纪律的详细 owner：driver MUST NOT 把 `raw-*.jsonl`、大 `log-*.log` 或整份 evidence 原文读入自身会话；只消费脚本摘要、verdict 计数/失败名、`git diff --stat` 或 `loop-state.py --action snapshot` 的字段投影；每个 driver 工具输出摘要 MUST 不超过 `.specify/shared/guidelines/token-efficiency.md` 的小文件阈值（≤100 行且 ≤10 KB），超限读取仅限编辑目标或按升级阶梯记录理由的例外；driver MUST 在窗口返回/阶段边界用摘要或快照而非重读日志恢复上下文。
- **FR-006**: driver 在观测到上下文使用达到配置窗口的 80% 或宿主触发一次压缩事件（二者先到为准）时，MUST 在继续下一阶段/下一监听窗口之前把交接写入既有状态脊机读 fence（当前阶段、attempt、最近 verdict、证据指针、`next_action`）并将 `spine_state` 置为 [[STR-003]]，按 HR5 显式上报；续跑 MUST 复用既有 `loop-state.py` snapshot/check-spine/recover 与重入通道，保留运行中子进程身份、不重派已完成阶段、MUST NOT 新建第二状态存储、第二台账或守护进程；宿主无上下文计量读数时以压缩事件为触发并在下一安全边界执行同一规则。
- **FR-007**: 当 watcher tool_result 晚于窗口/期限交付或被宿主移入后台时，driver MUST 用 `watch-target.sh --once` 与 `loop-state.py --action snapshot` 重新导出权威状态并按既有 U4/U5 规则路由，不得把晚到 `DONE`/`FAILED`/`ANOMALY` 误判为超时或因窗口到期伪判完成；本特性 MUST NOT 削弱 HR4（状态脊先写后动）、HR5（U2 派发与首个 U3 监听同回合、结束会话前写 `stalled`/`reentry-required` 并显式上报）、HR9（监听命令携带字面量递增 `--iter`）与 watcher 判定状态机/退出码（10–16）。
- **FR-008**: 方向 2 MUST 有确定性守卫断言 `state-awareness.md` / `SKILL.md` 含 FR-005…FR-007 的预算、禁止回读、阈值交接与重入条款，并以夹具验证交接记录可被 `loop-state.py --action check-spine` 判定且不破坏既有 snapshot/recover 只读/dry-run 语义；移除任一关键条款的变异 MUST 转红；既有 `loop-state.py` 与 watcher 守卫 MUST 保持绿且不得削弱。
- **FR-009**: `skills/external/sdd-loop-driver/references/decomposition-model.md` §13（调度）MUST 定义可判定的写包并行准入判据：当 ≥2 个写包的 `depends_on` 均已有带证据指针的 `verdict=pass`、`owned_paths` 文件级两两不相交、存在合法 fork/subprocess 进程承载且预算允许时，driver MUST 选择 [[STR-001]]（既有 worktree-per-write-line / child line + 集成队列）并在既有 slot 上限内并发调度，记录 `requested`/`effective`/`effective_reason` 实际读数；[[STR-002]] 串行/write-alone 仅限写域相交、依赖未满足、宿主不能并行、预算 reserve 不足或单单元等封闭情形，且 MUST 记录 `shared/declarations/facts/serial-reason.yaml` 闭集理由码、其声明证据形态与读数三元组；不新增调度器、队列、registry 或第二所有权模型。
- **FR-010**: `skills/external/sdd-loop-driver/scripts/wp-gate.py`（及其契约 owner `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 的 WG 检查族）MUST 为写包并行准入提供确定性校验：对声明多个就绪且写域不相交写包却以 [[STR-002]] 串行且无有效闭集理由码/证据的 decomposed 计划拒绝或报告可区分 finding，并接受合法 [[STR-001]] 并发计划；门禁仍保持 stdlib-only、零派发、不写脊/计划、退出码 0/1/2，现有 WG-xx 行为与钉住测试不削弱并同步更新。
- **FR-011**: 实际执行形态 MUST 按 C-074 如实报告：driver 在状态脊/ledger/checkpoint/收尾报告记录真实 `requested`/`effective`/`effective_reason` 与串行理由码（若串行），不得把串行呈现为并发；C-069（逐阶段自声明拆解覆盖不继承）、C-070（逐阶段读数）、C-071（每次派发携带能力裁决与槽位上限）、C-073（先划分后派发）、C-074（真实执行形态）的既有钉住测试 MUST 保持绿且不得削弱。
- **FR-012**: `decomposition-model.md` §13（切包规则）MUST 定义纯证据/文档型小包的封闭合并判据：同阶段 ≥2 个只写文档/证据文件（不含源码/测试/模板/代理/技能/脚本写路径）、合并后仍满足既有单包有界上限（`bounded_by` / `dispatch-recipes.md` § 阶段子代理预算与分段 owner）且不引入依赖环或破坏输出覆盖时，MUST 合并为更少有界包并在 `required_outputs` 逐一枚举原包输出；任一原包含代码/测试等写路径或合并越界时 MUST NOT 合并；合并只减少包数与 verifier 次数，不得取消或放宽每包独立校验原则。
- **FR-013**: `decomposition-model.md` §15 与 `.specify/specs/070-subagent-task-teams/contracts/verification-and-integration.md` 的独立校验语义 MUST 保持不变：每个（含合并后的）包仍由恰好一个与执行者隔离的全新上下文 verifier 校验，按既有 E6 schema 写出 attempt-scoped verdict（含覆盖全部验收准则的 `checks[]` 与 `evidence_refs[]`）；verdict 缺失/不可读/畸形/歧义仍判 fail；不得以包自报或哨兵推断成功，不引入第二 verdict 位置、批量 verifier 载体或第二校验机制；VI-01…VI-06 与 SD-09…SD-12 既有测试保持绿。
- **FR-014**: 方向 3 的 owner 接线 MUST 同步完成：`decomposition-model.md` §13/§15、`dispatch-recipes.md` § 阶段子代理预算与分段（引用 owner，不复制闭集）、`wp-gate.py` 与 070/093 契约、以及既有钉住测试（SD-xx、VI-xx、WG-xx、C-069/C-070/C-071/C-073/C-074 与模拟器/并发契约测试）同趟更新为覆盖新判据且断言强度不削弱；说明性指针对齐 `docs/reference/skills/sdd-loop-driver.md` 与 `SKILL.md` 摘要面。
- **FR-015**: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 MUST 是定向测试调用约定（invocation shape）的唯一 owner：定向小集中单测试节点或单测文件选择 MUST 经唯一入口 [[STR-007]] 携带 [[STR-005]]，一般小集 MUST 携带 [[STR-004]]，全量槽位（implement 起点 baseline 与 review 后 closure）MUST 保持 [[STR-006]] 且不显式加 worker 标志；`run-tests.sh` 的 exit code 与 `--names-out` 语义保持一致，调用形态基于既有 `--workers` / `--serial` 参数面，不新增 runner 参数或配置项。
- **FR-016**: 所有测试调用约定调用面（`stage-prompts.md` 第②段测试纪律行与测试预算块、`skills/internal/implement-feature/SKILL.md` 测试运行段、`skills/internal/create-tasks/SKILL.md` 测试任务指引、`agents/sdd-implement-coordinator.agent.md` 与 `agents/sdd-implement-executor.agent.md` 相关行）MUST 携带 [[STR-004]] / [[STR-005]] 的 operative tokens 或指向 owner 的明确指针，且不得包含裸解释器级测试命令（`test_test_entry_guard.py` 保持绿）；owner 与各投影之间 MUST 有确定性 drift 守卫，任何一处与 owner 不一致或缺失即转红。
- **FR-017**: `scripts/bash/run-tests.sh` 与 086（`runner-contract-086.contract.md` C-001…C-016）/098（tier-selection、parallel-consistency）契约 MUST NOT 改变行为：默认并行 `-n <effective> --dist load`、`--serial` 一等串行、嵌套运行串行、无 xdist 完整串行回退、fast/full 分档与 `excluded_slow=` 计数、`slow` marker 语义、`--workers` 合法/畸形值（exit 2）处理、调用方 worker 开关不加重复 `--dist`、退出码 0/1/2、`--names-out` 单一排序去重失败名清单语义与 [[STR-007]] 唯一入口均保持；本特性不改变 runner 默认行为，任何 runner 侧改动（如必要）只允许不改变上述语义的文档/帮助文字并须钉住测试证明契约未变。
- **FR-018**: 方向 4 MUST 有确定性守卫与证据：守卫断言 owner 与各调用面按 FR-015/FR-016 携带约定且 drift/变异删除条款即转红（记录红跑后恢复）；对代表性子集记录默认调用与显式约定调用的命令、结果集/退出码一致性、runner mode 行显示的 worker 数（≤4 或串行 1）及耗时对比读数；不把耗时读数写成绝对阈值，只以可比读数与一致退出码为判据。
- **FR-019**: 每个方向 MUST 遵守 one-source-of-truth 与 reuse-first：规则正文只在各自声明的唯一 owner 定义，其余位置仅为指针或受守卫投影；不新增第二套存储、注册表、ledger、调度器、队列、守护进程、运行时或第三方依赖；并发/串行闭集（`serial-reason.yaml`）、槽位/reserve 与读数事实（`concurrency-slot-and-reserve.yaml` / `effective-concurrency.yaml`）、类别轴与两槽位预算 owner 仅被引用与消费，MUST NOT 复制其值域或新增第二份声明。
- **FR-020**: 框架源与客户运行时双身份（宪法 XI）MUST 保持：机制修改落框架源（`skills/`、`shared/`、`templates/`、`agents/`、`scripts/`，按需），镜像由既有 `scripts/python/sync-mirrors.py` 生成且 `--check` 零漂移，MUST NOT 手改 `.specify/` 镜像或只改运行时副本；改动保持客户端中性（无项目专属路径/名称），临时文件只走受制裁临时根（`<worktree>/.specify/.tmp/`）并按目录/临时目录纪律清理。
- **FR-021**: 既有钉住测试与守卫 MUST 同步更新而非削弱：被触及的 G5/三段骨架/`efficiency-model`/`wp-gate`/SD/VI/WG/C-069…C-074/086/098/测试入口守卫同趟更新为新钉值，删除、跳过、放宽断言或 `--no-verify` 一律禁止；至少为方向 1、方向 2、方向 4 各记录一次变异演练（移除关键条款使具名守卫转红后恢复）；实现与收口阶段经唯一入口跑全量套件并以名称级 `comm -13` 证明相对冻结基线无新增失败（本阶段 requirements 不改可执行面，按文档型 E3 记账）。
- **FR-022**: 硬边界 MUST 保持不变：不放宽 U4 独立校验、analyze / review 质量门或完成哨兵 / watcher verdict / 退出码语义；不改阶段链、快车道判据、两槽位测试预算、plan 只小修约束、阶段子代理 turn budget 语义与 WP 模型；不新增技能或 `/speckit.*` 命令；MUST NOT push；MUST NOT 修改/清理/提交 135 线 worktree、状态脊、journal 或临时日志（135 证据只读复核）；MUST NOT 触碰或还原主仓既有脏文件（尤其 `.specify/trigger/index.json`）。
- **FR-023**: 文档同步与可发现性 MUST 保持：`docs/reference/skills/sdd-loop-driver.md` 与受影响 owner 的摘要/指针面按实际行为更新且不复制规则正文；必要时更新既有文档一致性检查可识别的指针；不新增常驻 instructions 顶级节（除非有证据并同步既有字节/H2 守卫）；`.specify/glossary.md` 非必需变更，若登记新术语须以指针行并按 glossary 协议执行。

### 显式排除项（Out of Scope）

- 不放宽 U4 / analyze / review 质量门、完成哨兵、watcher verdict/退出码或确认门控。
- 不改 `scripts/bash/run-tests.sh` 的默认并行契约、`serial`/`slow` marker 语义、fast/full 分档、排除计数行、`SPECKIT_PYTHON` 唯一入口、exit code 或 `--names-out` 语义。
- 不改阶段链、快车道、两槽位测试预算、plan 只小修、WP 模型/ledger/plan fence 形状、`decomposition-coverage.yaml` 默认覆盖、subagent 反嵌套边界。
- 不新增第二套状态存储、注册表、ledger、调度器、队列、daemon、运行时或第三方依赖；不复用/删除他线 worktree。
- 不新增技能、`/speckit.*` 命令或新概念 owner 文档。
- 不修改 086/098 契约测试的断言语义；不修改 135 线产物或主仓既有脏文件；不 push。

### Key Entities *(include if requirement involves data)*

- **Tool-Batching / Read-Minimization Discipline（工具批处理与阅读最小化纪律）**：`stage-prompts.md` 第②段定义的默认纪律行集，到达每个阶段子代理；含禁用碎片命令、批量提取、合并只读调用、按需行段读取、批量落笔后一次跑门五类要求（FR-002…FR-004）。
- **Driver Context Budget & Handoff Record（驱动上下文预算与交接记录）**：driver 工具输出摘要上限、禁止 raw 回读规则、80%/压缩触发阈值与写入既有状态脊机读 fence 的交接字段（阶段、attempt、最近 verdict、证据指针、`next_action`、`spine_state: reentry-required`）（FR-005…FR-008）。
- **Write-Package Admission Decision（写包并行准入裁决）**：以就绪依赖、`owned_paths` 文件级不相交、合法进程承载与预算为输入，输出 `write_isolation=worktree` 并发或 `shared-tree` 串行；串行须带闭集 `serial_reason_code`、证据形态与 `requested`/`effective`/`effective_reason` 读数（FR-009…FR-011）。
- **Evidence/Doc Package Merge Set（证据/文档小包合并集）**：同阶段多个纯文档/证据写包按有界上限与无环条件合并成的单包，`required_outputs` 枚举全部原输出，每包仍对应一个 E6 独立 verifier verdict（FR-012、FR-013）。
- **Targeted-Test Invocation Convention（定向测试调用约定）**：目标测试选择到 runner 参数的映射——单测/极小选择 `--serial`，定向小集 `--workers 4`，全量槽位 `--full --names-out` 默认并行；owner 为 `efficiency-model.md` §2（FR-015…FR-018）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1.1 的委托原文及其语言为 canonical；`**Input**` 逐字承载（FR-001），FR/SC 是可判定解读而非替代；四个方向全做、质量门/哨兵不放宽、不 push、不动 135 与主仓脏文件、不破坏 086/098 契约作为质量约束逐项保留。
- **A-02 类别判定（execution）**：主交付物是机制/提示词/脚本契约与守卫的可执行行为，验收靠确定性与守卫输出/夹具判定（非人读文档），按 `shared/definitions/flow-class-definitions.md` § 判据判为 `execution`；`**Flow Type**` 写 `-`。
- **A-03 固定身份与候选绑定**：Feature ID `136`、slug `sdd-loop-efficiency`、spec 目录 `.specify/specs/136-sdd-loop-efficiency` 为委托固定身份；requirements 阶段建立独立 Feature 136 行与详情（`Draft`），候选 058/064/070/069/075/086/098/093/119/134 均不拥有本跨面组合，135 属另一并行活跃线、不占号不顺延；clarify 阶段按 reuse-first 门复扫确认。
- **A-04 方向 1 唯一 owner**：阶段提示词是子代理全部输入（`stage-prompts.md:9` 既有事实），故默认执行纪律的唯一运行时 owner 是 `stage-prompts.md` 第②段；`dispatch-recipes.md` / `decomposition-model.md` / `agents/sdd-*.agent.md` 只做指针或短投影，避免在角色模板与提示词间出现第二规则正文。
- **A-05 方向 2 阈值与复用**：上下文预算阈值取配置 `context_window` 的 80% 与宿主压缩事件二者先到为准（80% 为 requirement-level 默认值，owner 可单一位置调优并同步守卫）；交接/续跑完全复用既有状态脊机读 fence、`reentry-required`、`loop-state.py snapshot/check-spine/recover` 与重入通道，不新增状态字段存储或第二台账；`loop-state.py recover` 对 `reentry-required` 的既有动作语义不变，driver 在安全边界写脊交接并按 HR5 上报。
- **A-06 方向 3 并行判定与合并粒度**：写包并行的唯一先决是依赖就绪 + 写域文件级不相交 + 合法进程承载 + 预算允许；`write_isolation=worktree` 使用既有 Recipe 7 worktree-per-write-line 与集成队列。verifier 成本收敛采用"切包阶段合并纯证据/文档小包"方案（不引入跨包批量 verifier 新机制），因此 VI-01 每包一个独立 verifier 的字面语义与既有模拟器测试保持原样；具体 merged whitelist 与门禁 finding 码由 plan 在既有 owner 上定界。
- **A-07 方向 4 仅调用约定层**：不修改 `run-tests.sh` 的默认行为与 086/098 契约；只在调用方约定定向小集 `--workers 4`（单测/极小选择 `--serial`）且全量槽位保持默认并行。单测耗时对照（入口简报转述 6.27s → 2.33s / 1.44s）只作背景，验收以一致结果集/退出码、worker 数受控与守卫漂移检测为准。
- **A-08 既有闭集不扩张**：`serial-reason.yaml`、`concurrency-slot-and-reserve.yaml`、`effective-concurrency.yaml` 与类别轴事实保持闭集；若 plan 发现确需新码值，必须修订 owner 声明与全部守卫并在 plan 披露，不得在消费侧发明码值。
- **A-09 守卫与变异纪律**：断言放宽/删除/跳过禁止；允许同趟更新既有钉值测试以钉新条款（G5、三段骨架、`efficiency-model` 两槽位行、wp-gate/SD/VI/WG/C-069…C-074 等），并以红跑变异证明守卫非橡皮图章；全量套件按两槽位在 implement/closure 测量。
- **A-10 范围与隔离**：本特性不新增概念 owner 文档；改动面限定于既有框架源 owner 文件、相关守卫测试、特性注册/详情、spec 目录证据与文档指针；不触碰 135 线、主仓脏文件与其他线 worktree/状态脊；不 push。
- **A-11 135 证据口径**：135 现状数字中可由只读载体直接定位的（plan fence 行 468、框架观察行 699、运行目录 98 raw / 82.5 MB 等）已在 § 现状锚点 记录；其余入口简报转述数字未逐项同口径复核，只作背景，不作为 SC 数值基准。
- **A-12 文档同步边界**：`docs/reference/skills/sdd-loop-driver.md` 只更新摘要与指针，不复制规则正文；不新增常驻 instructions 顶级节（除非 plan 证据证明必要并同步守卫）；`.specify/glossary.md` 非必需变更。
- **A-13 测试预算**：requirements 阶段为文档型阶段（无可执行/测试路径变更），按 `targeted-set-v1` 记 E3 `not-run-docs-only`（`stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`，六项缩减字段完整）；后续阶段的实现改动按 `--workers 4` / `--serial` 约定运行定向守卫，全量仅 implement baseline 与 closure 两槽位。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 方向 1 阶段提示词骨架默认纪律 owner、相邻投影与确定性守卫 | in-scope | 本特性 | 不适用（仓内提示词/文档与守卫交付） | — | 第②段五类条款齐备、唯一 owner 无第二定义点、移除任一条款守卫转红且既有骨架/G5/镜像守卫保持绿（SC-001、SC-006） | FR-002, FR-003, FR-004, FR-019, FR-021 | EP-001, EP-004 |
| RS-002 | 方向 2 driver 上下文预算、阈值交接与 watcher 延迟交付护栏 | in-scope | 本特性 | 不适用（仓内规则文档与守卫交付） | — | 禁止 raw 回读/摘要上限/80% 与压缩触发/状态脊交接置 reentry-required/经既有重入通道续跑；HR4/HR5/HR9 与 watcher 判定保持；交接记录通过 check-spine（SC-002、SC-007） | FR-005, FR-006, FR-007, FR-008 | EP-001, EP-002, EP-004 |
| RS-003 | 方向 3 写包并行准入判据、纯证据/文档小包合并规则、wp-gate 确定性与形态披露 | in-scope | 本特性 | 不适用（仓内调度规则/门禁与契约守卫交付） | — | 写域不相交且依赖就绪的写包按 worktree 隔离并发（effective>1），串行具名理由+证据；小包合并减少包数/校验次数且每包独立 E6 verdict 覆盖完整；C-074 如实报告（SC-003、SC-004） | FR-009, FR-010, FR-011, FR-012, FR-013, FR-014 | EP-001, EP-003, EP-006 |
| RS-004 | 方向 4 定向测试调用约定 owner、调用面投影与 drift 守卫 | in-scope | 本特性 | 不适用（仓内规则文档/提示面与守卫交付） | — | 单测/极小选择 --serial、定向小集 --workers 4、全量槽位默认并行；owner 与全部调用面受 drift 守卫；结果集/退出码一致读数与变异红跑（SC-005、SC-006） | FR-015, FR-016, FR-018 | EP-001, EP-004, EP-005 |
| RS-005 | 规范测试运行器 `scripts/bash/run-tests.sh` 与 086/098 契约（只消费，默认行为零改动） | signed-contract | 本仓既有 runner / 086/098 owner（只消费） | `scripts/bash/run-tests.sh` 在位且 `--workers`/`--serial`/`--full`/`--names-out` 参数面与钉住测试在位（2026-12-22 实测） | `scripts/bash/run-tests.sh` | 默认并行/marker 语义/fast-full 分档/退出码/--names-out 语义不变，086/098 钉住测试未削弱且全绿；显式调用结果集与退出码一致（SC-005、SC-007） | FR-017, FR-018 | EP-005 |
| RS-006 | 既有状态感知/恢复引擎、WP 门禁、并发闭集与工作区隔离机制（复用，不新增第二机制） | signed-contract | 既有 owner（065 / 133 / 070 / 064 / 093） | `loop-state.py` 提供 snapshot/check-spine/recover 且状态集含 `reentry-required`；`wp-gate.py` WG 契约与并发 facts 在位（2026-12-22 实测） | `skills/external/sdd-loop-driver/scripts/loop-state.py` | 既有 snapshot/check-spine/recover 与 WP/并发/工作区隔离语义保持；交接与准入扩展只在既有 owner/契约上增量且不建第二存储/调度器（SC-002、SC-003、SC-006） | FR-006, FR-007, FR-010, FR-013, FR-019 | EP-002, EP-003 |
| RS-007 | 镜像同步生成器（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `sync-mirrors.py --check` 基线 rc 0（`shared/ == .specify/shared/` 150 files byte-identical，2026-12-22 实测） | `scripts/python/sync-mirrors.py` | 触达镜像由生成器产出且 `--check` 零漂移，不手改镜像（SC-006） | FR-020 | EP-004 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（`**Input**` 逐字文本义务）不消费运行时能力，由 SC-008 承载；FR-022（硬边界与非目标保留）是约束而非新能力，由 SC-007、SC-008 承载；FR-023（文档指针同步）为文档交付，由 SC-006 承载。任何后续把其中之一接到新运行时能力上的变更，MUST 同时补一行 RS 并补该行 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 驱动 owner 文件（`SKILL.md`、`stage-prompts.md`、`dispatch-recipes.md`、`decomposition-model.md`、`state-awareness.md`、`watch-model.md`、`efficiency-model.md`）与角色 agent 模板、`implement-feature`/`create-tasks` 提示面在位且可扩展 | § 现状锚点（行数与章节位置 2026-12-22 实测） | verified | — |
| EP-002 | `loop-state.py` 提供只读 `snapshot`/`check-spine` 与默认 dry-run 的 `recover`，状态集含 `reentry-required`，watcher 判定/退出码契约在位 | § 现状锚点（`--help` 与源码常量实测；`state-awareness.md` / `watch-model.md` 在位） | verified | — |
| EP-003 | `decomposition-model.md` §13/§15、`wp-gate.py` WG 检查、070/093 契约与并发 facts 及模拟器测试在位，可在不削弱既有断言前提下扩展 | § 现状锚点（行数、WG 检查、facts 内容、相关测试文件列表 2026-12-22 实测） | verified | — |
| EP-004 | `sync-mirrors.py --check` 基线 rc 0 且 `.specify/shared/` 与框架源 150 文件逐字节一致，可据以投影新改动并检查漂移 | § 现状锚点（`--check` 实测 rc 0） | verified | — |
| EP-005 | `scripts/bash/run-tests.sh` 参数面（`--workers`/`--serial`/`--full`/`--names-out`）与 086/098 钉住测试在位，可在不改默认行为前提下消费 | § 现状锚点（脚本 463 行、契约文件与钉住测试文件实测） | verified | — |
| EP-006 | 135 只读载体含 implement plan fence（行 468）与框架观察（行 699）可定位共享树串行与上下文/延迟事实；本特性不写入/清理/干扰 135 | § 现状锚点（只读定位实测） | verified | — |
| EP-007 | 实现阶段可在既有测试套件上冻结失败名基线并在 closure 槽位做名称级比较；当前 requirements 阶段未执行测试 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-008 | 代表性子集的默认调用与显式约定调用可经 `scripts/bash/run-tests.sh` 记录结果集/退出码/worker 数/耗时读数；入口简报耗时仅作背景不作阈值 | 待 implement 实测记录 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的既有特性 058/064/069/070/075/086/093/098/119/134 及其既有演化规格 063/067），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 方向 1 可判定：`stage-prompts.md` § 第②段含 FR-002 的五类纪律条款（禁碎片命令、偏好 `Read`/`Grep`/`Glob` 或脚本批量提取、合并同批只读、按需行段、批量落笔后一次跑门）并以 `token-efficiency.md` 为来源指针；规则全文在全仓只定义于该唯一 owner，相邻 surface 仅指针/受守卫投影；确定性守卫逐项断言且移除任一条款的变异转红后恢复；既有 G5 纪律行、三段骨架章节与镜像 parity 守卫保持绿（承载：FR-002、FR-003、FR-004；证据指针：守卫测试输出、变异演练记录与 owner/投影检索） **Path**: final
- **SC-002**: 方向 2 可判定：owner 文本含禁止 raw/log/整份 evidence 回读、driver 工具输出摘要不超过小文件阈值、按 `loop-state.py snapshot`/摘要恢复上下文、80% 配置窗口或压缩事件触发交接、交接写入状态脊机读 fence 并置 [[STR-003]]、复用既有重入/恢复通道且不建第二存储；夹具证明交接记录通过 `loop-state.py check-spine` 且续跑不重派已完成阶段；watcher 延迟交付场景经 `--once`/snapshot 重导权威状态而不误判 TIMEOUT/DONE；HR4/HR5/HR9 原文有效、watcher 判定/退出码与既有 `loop-state` 守卫保持绿；变异转红后恢复（承载：FR-005、FR-006、FR-007、FR-008；证据指针：守卫输出、交接夹具与 check-spine 读数、既有 watcher/loop-state 测试） **Path**: final
- **SC-003**: 方向 3 并行准入可判定：夹具中 ≥2 个依赖就绪且 `owned_paths` 文件级不相交的写包按 [[STR-001]] 并发调度（`effective` > 1 且在 slot 上限与 reserve 约束内），写域相交/依赖未就绪/无承载/预算不足/单单元情形保持 [[STR-002]] 串行并记录闭集理由码+证据形态+`requested`/`effective`/`effective_reason`；`wp-gate.py` 对无有效理由的串行声明给出可区分 finding 并拒绝，对合法并发接受；C-074 报告与实际形态一致；C-069/C-070/C-071/C-073/C-074 与 SD/WG/VI 既有钉住测试保持绿且不削弱；正反夹具与变异红跑记录在案（承载：FR-009、FR-010、FR-011；证据指针：调度/门禁夹具输出、C-074 记录与既有契约测试） **Path**: final
- **SC-004**: 方向 3 验证成本收敛可判定：K≥2 个纯文档/证据小包夹具按封闭判据合并为更少有界包，`required_outputs` 枚举全部原输出，`required_outputs` 覆盖检查通过，verifier 派发次数严格小于原包数且每个结果包恰有 1 次全新上下文独立 verifier 写出覆盖其全部验收准则/输出的 E6 verdict；含源码/测试等写路径或越界夹具不合并；verdict 缺失/畸形/歧义仍判 fail；VI-01…VI-06 与 SD-09…SD-12 既有测试保持绿，不出现第二校验机制（承载：FR-012、FR-013；证据指针：合并/门禁夹具输出、verifier 派发计数与 E6 verdict 夹具、既有验证契约测试） **Path**: final
- **SC-005**: 方向 4 调用约定可判定：唯一 owner 与全部调用面携带 [[STR-004]] / [[STR-005]] 约定（单测/极小选择 [[STR-005]]、定向小集 [[STR-004]]、全量槽位 [[STR-006]] 且无显式 worker 标志）与 [[STR-007]] 唯一入口，drift 守卫对任一处漂移或缺失转红；全仓无 raw pytest 调用；086/098 契约（默认并行、`--serial` 一等、嵌套串行、无 xdist 回退、fast/full 分档、排除计数、退出码、`--names-out`）测试未修改/未削弱且全绿；代表性子集记录显示显式约定与默认调用结果集/退出码一致且 runner mode 行显示 worker 数受控（≤4 或串行 1），并附耗时对比读数；变异转红后恢复（承载：FR-015、FR-016、FR-017、FR-018；证据指针：守卫与 drift 测试输出、runner 契约测试、调用读数记录） **Path**: final
- **SC-006**: 单一 owner 与复用-first 可判定：每个方向的规则正文只在其声明 owner 一处定义、其余为指针或受守卫投影；结构化扫描确认无新增第二存储/注册表/ledger/调度器/队列/daemon/运行时/第三方依赖，既有并发/槽位/读数/类别/预算闭集未被复制或扩张；`sync-mirrors.py --check` 零漂移且镜像由生成器产出、无手改；改动客户端中性，临时文件仅走受制裁临时根；文档/指针更新可被既有文档一致性检查识别（承载：FR-019、FR-020、FR-023；证据指针：变更集与结构化检索输出、`sync-mirrors.py --check` 输出、文档检查输出） **Path**: supporting
- **SC-007**: 保留边界与不回归可判定：U4/analyze/review 质量门、完成哨兵、watcher verdict/退出码、阶段链、快车道、两槽位预算、plan 只小修、任务/包有界上限与阶段子代理预算语义未改；被触及的既有钉住测试同趟更新且断言强度未降低（无删除/跳过/放宽/`--no-verify`）；方向 1/2/4 变异演练均红后恢复；实现/收口经唯一入口跑全量套件并以名称级 `comm -13` 相对冻结基线无新增失败；无 push（承载：FR-021、FR-022；证据指针：owner diff、钉住测试 diff、变异演练记录、全量失败名比较与阶段 E2/E3 行） **Path**: supporting
- **SC-008**: 委托保真与范围闭合可判定：`**Input**` 行在唯一比较窗口（`User description: "` 前缀与行末闭引号之间）与委托原文逐字节相等——283 字符 / UTF-8 453 字节 / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`（复算记录见 `test-evidence/verbatim-check.txt`）；四个方向均至少被一条 FR 与一条 final-path SC 承载，non-goals（不放宽质量门/哨兵、不动 135、不改主仓脏文件、不破坏 086/098 契约、不 push）逐项有 FR/约束承载；范围闭合按包含性声明书写：基线参照物 = feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`，比较单元 = 仓库根相对路径变更集（`git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` ∪ `git ls-files --others --exclude-standard`），允许差异集来源 = plan 的 Expected Artifact Set 具名成员 ∪ 规格子树证据类（`.specify/specs/136-sdd-loop-efficiency/` 的 `test-evidence/`、`checklists/`、`checkpoints/`、`notes/`、`journal.md`、`verification.md`、`requirements.md`）∪ 阶段 wrap-up 记录类 ∪ plan Fact Impact Sweep 声明的既有守卫更新集，允许集之外变更路径数 MUST 为 0，允许集内结构不变量 = 无新增技能/命令/第二机制/引擎 schema 变更/镜像手改/135 产物改动/脏文件提交/远端推送（承载：FR-001、FR-022；证据指针：`test-evidence/verbatim-check.txt`、变更集归类与结构化扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: `stage-prompts.md` 第②段条款定位、守卫测试与变异红跑/恢复记录、相邻 surface 唯一 owner 检索、既有 G5/骨架/镜像测试输出。
- **SC-002 Source**: `state-awareness.md`/`SKILL.md` 条款守卫、交接状态脊夹具的 `loop-state.py check-spine` 输出、watcher 延迟交付夹具读数与既有 loop-state/watcher 测试输出。
- **SC-003 Source**: 写包调度与 `wp-gate.py` 正反夹具输出、C-074 形态报告/ledger 记录、既有 SD/WG/VI/C-069…C-074 契约测试输出与变异记录。
- **SC-004 Source**: 纯文档/证据小包合并夹具的包集、verifier 派发计数、E6 verdict 夹具与既有 VI/SD 契约测试输出。
- **SC-005 Source**: owner 与调用面 drift/内容守卫、`test_test_entry_guard.py`、086/098 契约测试输出、代表性子集调用记录（命令、结果集、退出码、mode 行、耗时）。
- **SC-006 Source**: 变更集路径与符号检索、`sync-mirrors.py --check` 输出、文档一致性检查输出、目录/依赖清单。
- **SC-007 Source**: 既有钉住测试 diff 与输出、变异演练记录、全量套件 `--names-out` 失败名清单及 `comm -13` 比较、状态脊 E2/E3 行。
- **SC-008 Source**: 委托原文持久化参照与 `**Input**` 窗口比对输出（`test-evidence/verbatim-check.txt`）、feature base 变更集归类与结构化扫描输出、non-goals 核对清单。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | "write_isolation=worktree" | FR-009, SC-003 |
| `STR-002` | "shared-tree" | FR-009, SC-003 |
| `STR-003` | "reentry-required" | FR-006, SC-002 |
| `STR-004` | "--workers 4" | FR-015, FR-016, SC-005 |
| `STR-005` | "--serial" | FR-015, FR-016, SC-005 |
| `STR-006` | "run-tests.sh --full --names-out" | FR-015, SC-005 |
| `STR-007` | "SPECKIT_PYTHON" | FR-015, FR-017, SC-005 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析。

## Open Questions

- **Q-01** 方向 3 的 `wp-gate.py` 新/调整 WG 检查的契约条款编号、finding 码名与纯证据/文档合并判据的精确路径白名单表达（与既有 WG-13 收益测试、WG-15 领域检查的关系）如何定界？ **Disposition**: `deferred` — owner `/speckit.plan`；timing: plan 阶段在 070/093 既有契约与 `wp-gate.py` 上定界并同步钉住测试；requirements 已固定行为判据（FR-009…FR-014）与不削弱约束（FR-021）。
- **Q-02** 方向 4 owner 与各调用面投影的精确文本形态及 drift 守卫落点（修改既有 `test_sdd_loop_driver_efficiency.py` / `test_suite_tier_contract.py` 或新增守卫模块）如何安排？ **Disposition**: `deferred` — owner `/speckit.plan`；timing: plan 阶段在 Fact Impact Sweep 中列明并保持既有断言不削弱（FR-016、FR-021）。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（文件拆分、语法细节、脚本实现、契约文件）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：driver（加载 `SKILL.md` 的根代理，负责派发/监听/校验/收尾，FR-005…FR-011、FR-015、FR-019）；阶段子代理（按三段骨架提示词执行的阶段执行者，FR-002…FR-004）；包执行者与独立 verifier（FR-009、FR-012、FR-013）；确定性门禁与脚本（`wp-gate.py` / `loop-state.py` / `sync-mirrors.py` / `run-tests.sh`，FR-005…FR-010、FR-017、FR-020）；维护者与测试读者（FR-001、FR-023）。
- **组件与边界**：方向 1 owner `stage-prompts.md` 第②段与相邻投影（FR-002…FR-004）；方向 2 owner `state-awareness.md` + `SKILL.md` 运行期指针 + 既有状态脊/恢复引擎（FR-005…FR-008）；方向 3 owner `decomposition-model.md` §13/§15 + `wp-gate.py` + 070/093 契约与并发闭集事实（FR-009…FR-014）；方向 4 owner `efficiency-model.md` §2 + 调用面提示与 `run-tests.sh` 只读契约（FR-015…FR-018）。读边界：既有框架源 owner 文档/脚本与只读证据；写边界：框架源 owner 文件、同趟守卫测试、特性注册/详情、spec 证据与文档指针；135 线产物与主仓脏文件在写边界之外（FR-019、FR-020、FR-022）。
- **数据流（requirement-level）**：委托/任务输入 → driver 读取摘要或状态快照（不读 raw）→ 阶段派发携带第②段纪律与测试调用约定 → 子代理批量读取/落笔并按约定调用 runner → 写包按准入判据决定 worktree 并发或具名串行、小包按判据合并 → 每包独立 verifier 写 E6 verdict → driver 汇总并按 C-074 记录形态；接近上下文阈值/压缩时写状态脊交接并进入既有重入通道（FR-005…FR-011、FR-015、FR-019）。
- **约束（Constraints）**：唯一 owner 与投影守卫（FR-003、FR-014、FR-016、FR-019）；不建第二机制/存储/注册表/运行时（FR-019、FR-022）；镜像生成器零漂移与客户端中性（FR-020）；质量门/哨兵/watcher/预算/阶段链保留（FR-022）；既有钉住测试不削弱与变异演练（FR-021）；委托原文逐字与范围闭合（FR-001、SC-008）；不 push 与 135/脏文件隔离（FR-022）。

## Clarifications

<!-- 
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->



