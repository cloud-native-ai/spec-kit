# Requirements Specification: Skill Delegation（技能委派）

**Requirement Branch**: `134-skill-delegation`
**Created**: 2026-12-21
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
**Readers**: spec-kit 维护者、技能作者、框架代理与下游项目使用者——需要核对 Skill Delegation（技能委派）的术语边界、两种实现形态与选择判据、委派输入/输出契约、递归嵌套防护、技能内委派声明与后处理归属的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「什么算技能之间的委派、何时用独立子代理何时可会话内联调用、委派载荷与回传字段、嵌套深度与循环如何拒绝、技能如何声明自身可能委派的目标以及运行时如何动态触发、feedback/run-determination/exec-quant 等后处理在委派链中由谁记账」时打开本规格，据 FR-001…FR-034 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "需要在整个框架中明确定义和规范技能之间的委派行为, 补全这种委派应该如何实现,以及定义委派的输入和输出处理方式.  通常情况下委派应该使用一个独立子代理调用对应的技能(遵循superagent-subagent结构), 但某些特殊的场景也可能之间在当前agent和session中之间调用委派的技能.  另外这种委派可能会存在递归和嵌套的情况, 需要在技能内部明确记录当前技能会委派给哪些技能, 在执行时动态按情况触发委派.  最后"委派"本身这个语义也需要进行明确定义,以及和框架相关的后处理(如feedback机制等)也需要在委派的过程中能够正确处理."

## Related Feature *(mandatory)*

**Feature ID**: 134
**Feature Name**: Skill Delegation（技能委派）

**Binding basis（requirements 阶段按派发简报 §0 固定身份登记；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-03）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`（2026-12-21 实测），与本特性范围相关的候选如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `013` Skills Command | Implemented | 技能创建/改进/合并/运行与两层安装模型（057）；有状态技能概念（121 演化规格绑定） | 正交：013 管技能生命周期与分发；本特性管技能执行时对另一技能的委派语义、形态与后处理归属 | 不改绑 |
| `019` Agents Command | Ready for Review | 三层 Agent 分类（Template→Instance→Execution）与单代理 create/refine/run（104） | 边界：019 拥有代理定义与派发面；本特性的 `isolated-subagent` 形态经该既有派发面落地，不重定义代理层 | 不改绑 |
| `027` Team Management | Ready for Review | 团队定义、席位与运行编排（103 / 108） | 正交：团队席位派发不是技能委派；仅作为相邻概念边界与并发/写域机制引用 | 不改绑 |
| `028` Feedback Mechanism | Implemented | 本地反馈 store、`feedback-utils.py`、Wrap-up 反射/去重/阈值规则 | 引用 owner：本特性明确委派链中各单元的 feedback 记账归属与去重语义，不修改其引擎/值域 | 不改绑 |
| `058` 无人值守 SDD 循环驱动机制 | Implemented | U0–U6 驱动手册、阶段派发、U4 独立校验与 Wrap-up 记账核验 | 引用 owner：本特性保留驱动拓扑与反嵌套边界，并复用 U4 记账核验与 `WRAPUP-DEFERRED` 规则 | 不改绑 |
| `060` 「驱动子代理」机制的技能化分解与公用化 | Implemented | create-agent / run-agent / improve-agent 承接驱动子代理的公用机制 | 正交：060 管代理驱动机制；本特性管技能→技能委派 | 不改绑 |
| `083` 元技能治理：机制/策略分离与技能引用归一化 | Ready for Review | 技能引用语法、归一化与失败语义 owner（`skill-reference-definitions.md`） | 引用 owner：委派目标与声明目标 MUST 经该归一化解析，本特性不另造语法 | 不改绑 |
| `095` Super Agent Role | Ready for Review | superagent/subagent 相对角色、角色边、七字段下行协议、uplink、终止结算与身份转变注入 | 引用 owner：`isolated-subagent` 形态遵循该结构；本特性不新增角色值、层或协议字段 | 不改绑 |
| `096` SDD Observer Agent | Ready for Review | 线级 observer 实例与 journal | 边界：委派不新增 observer 或第二 journal | 不改绑 |
| `122` Super↔Sub Communication Channel | Implemented | 通信通道分类、能力探测与 stdio 回退 | 正交：本特性沿用既有通道选择，不改通道规则 | 不改绑 |
| `123` Commission Fidelity | Implemented | 委托原文逐字保留与保真台账原则（宪法 XXV） | 引用 owner：本规格 `**Input**` 逐字承载用户委托原文 | 不改绑 |
| `131` Pre-Action Structure Review | Ready for Review | 一次性前置评估的结构面、执行图、粒度界与只读判定引擎 | 边界：其定义第 37 行提及 “existing delegation-reuse carrier”，但仓内实测无该载体的实现或声明（仅此一处提及）；本特性不虚构它，且不复述 131 的结构分类/执行图规则 | 不改绑 |

裁定理由（requirements 阶段记录，clarify 复扫）：无候选 Feature 以「技能之间的委派语义、两种实现形态与选择判据、输入/输出契约、递归嵌套、技能内委派声明与动态触发、委派链框架后处理归属」为职责。本特性需新增一个概念 owner 文档（[[STR-001]]）并在既有 owner 边界处做最小指针式接线。注册义务：`.specify/features.md` 的 `134` 行与 `.specify/features/134-skill-delegation.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫候选并裁定保留或改绑（A-03）。

## Overview

用户委托（本轮，逐字承载于 `**Input**`）要求在整个框架中明确定义并规范**技能之间的委派行为**，补全其实现方式，定义委派的输入与输出处理方式，说明通常应由独立子代理调用对应技能（遵循 superagent-subagent 结构）而特殊场景允许在当前 agent 与当前 session 内直接调用，处理递归与嵌套，要求技能内部明确记录本技能会委派给哪些技能并在执行时动态按情况触发，并明确定义「委派」语义本身以及 feedback 等框架后处理在委派过程中的正确处理。

问题背景（2026-12-21 本仓实测，详见 § 现状锚点）：框架内命令模板与技能已在多处调用/委托其他技能（`templates/commands/*.md` 的命令→技能委派；技能正文对另一技能 `SKILL.md` 的显式路径引用，实测 9 个技能文件含此类跨技能路径引用；`sdd-loop-driver` 委派 `create-agent` / `run-agent` 并软 handoff `sdd-project-setup` / `sdd-house-keeping`），但**技能之间的委派**本身缺少统一语义、规范形态、输入/输出契约、递归/嵌套规则与技能内声明面；框架后处理（feedback、run-determination、exec-quant、state-sync、closeout 等）在委派链中的逐单元归属也只零散见于先例（`feedback-step.md` § Nesting rule、`templates/commands/review.md` 的四单元规则、`stage-prompts.md` 只读阶段的 Wrap-up 记账例外与 `WRAPUP-DEFERRED`）。同时 `shared/definitions/pre-action-structure-review-definitions.md:37` 提到的 “existing delegation-reuse carrier” 在仓内实测只有这一处文本提及，既无声明文档、无引擎、无测试，本规格如实记录为未落地缺口而不虚构它（A-09）。

本特性在既有 owner 体系之上收敛出可判定、可复用的定义与规范，覆盖七条主线：

1. **委派语义定义与相邻边界**：什么算 skill-to-skill 委派、什么不是；与命令→技能委派、superagent↔subagent 角色边、技能引用/加载/执行（`run-skills`）、技能文档引用、团队/代理席位派发、同作者检测委派、嵌套 SDD 调用等相邻概念的边界与责任主体。
2. **两种实现形态与可判定选择判据**：通常形态 `isolated-subagent`（独立子代理调用对应技能，遵循 superagent-subagent 结构）与特殊场景形态 `inline-session`（当前 agent/session 同步内联调用），及其等价面、差异面与封闭准入理由。
3. **委派输入与输出处理**：与既有三段骨架、命令→技能模板、superagent-subagent 七字段/四注入/workdir harness 三件套/决策块衔接的输入载荷；结构化回传、异常行、失败分类与逐层传播；禁止另起第二套载荷。
4. **递归与嵌套**：链身份与归属逐层传递、循环与自委派防护、深度上限、结果聚合回传、预算/并发不放大、写域/隔离约束，以及和既有反嵌套治理的边界与最小 owner 修订。
5. **技能内委派声明与动态触发**：技能自身定义内的声明面（目标清单 + 触发条件）、未声明即缺陷的封闭世界规则、运行时按条件动态触发、确定性只读校验与既有技能回填，以及 create-skills / improve-skills / run-skills / run-agent / 模板脚手架的接入。
6. **框架后处理正确性**：委派链中每个合格单元以自身 `(unit_id, run_id)` 完成自身 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）；去重、`simple-unit`、特性归属、只读阶段记账例外、`WRAPUP-DEFERRED`、STATE-SYNC 提示保留、probe/closeout/observer/evidence/镜像边界均由既有 owner 承接，禁止双重记账或漏记。
7. **复用-first 落点**：单一新概念 owner（[[STR-001]]）加既有 owner 的最小指针式接线；不新增第二套机制、存储、注册表、运行时、调度器或依赖，不虚构未落地机制。

明确不做（详见 § 显式排除项）：不新增技能或 `/speckit.*` 命令；不修改 feedback / run-determination / exec-quant 引擎的 schema 与取值域；不重定义 superagent-subagent 角色模型、通信通道、结构审视或团队授权；不修改已有 spec 目录；不 push。

## 现状锚点（2026-12-21 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **技能与命令规模**：`skills/external/` 18 个技能目录、`skills/internal/` 43 个技能目录（共 61 个技能，均带 `SKILL.md`）；`templates/commands/` 33 个命令模板；其中 30 个模板文本提及 `skill`、28 个引用 `.specify/skills/` 运行路径、5 个带显式 `## Skill Delegation` 小节（`history` / `implement` / `instructions` / `interview` / `plan`，实测 `grep -l '^## Skill Delegation'`）。`.qoder/skills` 与 `.github/skills` 均为指向 `../.specify/skills` 的符号链接。
- **既有跨技能引用实测**：在 `SKILL.md` 中排除自身 `skill_id` 后，9 个技能文件显式引用另一技能的 `SKILL.md` 路径：`merge-skills` → `create-skills`；`create-tasks` → `implement-feature`；`manage-instructions` → `memory-recall` / `memory-record`；`manage-todo` → `memory-recall` / `memory-record`；`review-feature-quality` → `code-review` / `review-sdd-process`；`review-sdd-process` → `code-review`；`run-team` → `create-team`；`sanitize-materials` → `create-requirements`；`view-team` → `create-team`。另 `sdd-loop-driver` 委派 `create-agent` / `run-agent`（`SKILL.md:198–199`）并软 handoff `sdd-project-setup` / `sdd-house-keeping`（`SKILL.md:192`）；`sdd-project-setup` 与 `sdd-house-keeping` 之间为软 handoff（`sdd-project-setup/SKILL.md:15,87`）。
- **既定语义与角色协议 owner**：`shared/definitions/superagent-definitions.md`（269 行；§ The Relative Role 位于 line 5，§ Role Edges 位于 line 15，§ Role Depth 位于 line 34，§ The super↔sub Protocol 位于 line 42（七字段下行 line 44、决策块 line 46、uplink line 48），§ Termination 位于 line 123（七值结算表 line 129），§ Role-Transition Injection 位于 line 202，§ Zero Second Mechanism 位于 line 246）；`shared/definitions/subagent-definitions.md`（224 行；§ The Concurrency Obligation 位于 line 23，Pre-action assessment 位于 lines 33–40，§ Workdir Harness Duty 位于 line 67，§ Three Execution Modes 位于 line 85，§ Mode Selection 位于 line 106，§ Dispatch-Time Governance Obligation 位于 line 187（反嵌套禁令 line 195，收窄谓词 line 199，permitted chain 深度 2 line 203，virtual cannot host line 205，one run per member line 207））；`shared/definitions/agent-definitions.md`（115 行；三层分类 line 5，§ Driving Subagents via the Three Layers lines 28–38）；`shared/definitions/surface-interface-definitions.md`（204 行；§ 7 Programmatic Contract lines 133–161，含「A command or skill that delegates to it by explicit path as an execution step is delegation, not registration」lines 158–161）；`shared/definitions/skill-reference-definitions.md`（133 行；接受形式 line 9、归一化 NP-1…NP-8 line 24、失败语义 line 99）；`shared/definitions/stateful-skill-definitions.md`（166 行；§ State Declaration line 76，§ State-Sync Notice at Execution End line 89，§ Perceived Flow Roster line 117）。
- **既有后处理 owner 与先例**：`shared/workflow/feedback-step.md`（372 行；Reflection procedure line 72，**Nesting rule** lines 150–152「When a command invokes a skill (or a skill invokes a skill), each qualifying unit records feedback for its own scope only, keyed by its own `(unit_id, run_id)`. The same unit+run MUST NOT be recorded twice.」，Run Determination line 156，Embedded reference forms line 251，Threshold prompt protocol line 287，Notes for embedders line 359）；`templates/commands/review.md:164` 四单元四记录先例（命令 + 三个被委派技能共享 run id、各持不同 `unit_id`）；`docs/reference/skills/feedback.md:36` 说明简单命令把编写委派给已带反馈的技能；`skills/external/sdd-loop-driver/references/stage-prompts.md` 三段骨架 line 5、只读阶段变体 lines 65–70（Wrap-up 记账例外与 `WRAPUP-DEFERRED: <原因>` line 70）、§ Independent Verification 记账核验 line 94（`simple-unit` / `duplicate` 跳过同样计入满足）；`shared/workflow/artifact-commit-step.md`（164 行；§ The `## Close-out` step 自 line 59 起）；`.specify/scripts/python/run-determination.py`（1830 行；`--complexity simple` 返回 `{"skipped": "simple-unit"}` line 1479；同 `(unit_id, run_id)` 重复返回 `duplicate: true` line 1483）；`.specify/scripts/python/feedback-utils.py`（3152 行；`(unit_id, run_id)` 重复分支 lines 943–963 返回 `duplicate: true` 且不写第二条）；`.specify/scripts/python/exec-quant.py`（1540 行；`unit_types` 封闭集 `command` / `skill` / `custom-unit` / `agent` line 66，`unit_type_of` line 256）；`shared/definitions/probe-definitions.md` 含 62 行 `skill-wrapup` probe 对象与 `h-run-determination` / `h-exec-quant` / `h-feedback-record` / `h-threshold-notice` / `h-token-reflection` / `h-closeout` / `h-state-sync-notice` 订阅（lines 282–288）。
- **缺口实测**：在全仓 `shared/ skills/ templates/ scripts/ docs/` 的文本源中检索 `skill-delegation` / `skill_delegation` 零命中（无 owner 文件、无声明 fact、无引擎、无守卫；仅 `__pycache__` 二进制副产物命中，非源文件）；`delegation-reuse` 仅命中 `shared/definitions/pre-action-structure-review-definitions.md:37` 一句 “Internal skill delegation reuses the caller's assessment through the existing delegation-reuse carrier and writes no second record.”，无任何声明/实现/测试对应——按现状记录为未落地引用，本特性不虚构该载体（A-09）。命令→技能委派与技能执行现状依赖 `templates/commands/*.md` 的 `## Skill Delegation` / `## Delegation` 字段与 `skills/internal/run-skills/SKILL.md` 的显式路径加载（位置阶梯 7 级、信任边界、runtime-mode 门控）；`run-skills` 自调用按普通执行处理（`run-skills/SKILL.md:22`），该行为属 runner 递归而非技能委派。
- **既有守卫与分发**：`tests/contract/` 共 463 个文件；与技能/反馈面直接相关的既有守卫包括 `test_surface_interface_contract.py`、`test_surface_interface_declarations.py`、`test_stateful_skill_attribute.py`、`test_stateful_skill_definition.py`、`test_stateful_skill_notice.py`、`test_stateful_skill_surfaces.py`、`test_skill_layer_visibility_guards.py`、`test_skill_install_layout_contract.py`、`test_no_nested_skills.py`、`test_feedback_skill_conformance.py`、`test_sdd_loop_driver_wrapup_accounting.py`、`test_wrap_up_line_budget.py`、`test_skill_reference_grammar.py` 等；`scripts/python/sync-mirrors.py --check` 实测 rc 0（`shared/ == .specify/shared/` 148 files byte-identical）；测试唯一入口 `scripts/bash/run-tests.sh`；镜像生成器 `scripts/python/sync-mirrors.py`。
- **治理与固定身份环境**：worktree 分支 `134-skill-delegation`；feature base 提交 `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`；上一阶段完成提交 `589c6fe91`（observer instance）；`.specify/specs/134-skill-delegation/requirements.md` 由驱动从模板手工 scaffold（`create-new-requirements.sh` 有意不运行）；写声明前 `flow-class-check.py --action lookup --unit-id "spec:134-skill-delegation"` 读得 `declaration-malformed` rc 1（模板占位行，见 `test-evidence/flow-class-lookup-before.txt`）；派发四元组为 `flow_class=execution; source=default; marker=; error=owner-unavailable`。

## 既有约束（按指针引用）

- **宪法**：I Specification-Driven Development、IV Test-First & Contract-Driven、VI Continuous Quality & Observability（根因修复、症状抑制不是修复、版本控制是备份）、VII Specification-Plan-Task-Implementation Workflow、IX Framework Scope Discipline（零过度工程：框架是提示/文档/脚本框架而非多代理运行时）、XI Dogfooding（两顶帽子：框架源 vs 客户运行时）、XIV One Source of Truth（owner 与指针纪律）、XVI Fast Fail（修正 vs 决策的二元分诊、子代理派发注入）、XVII Directory Governance、XXV Commission Fidelity（委托原文即准与保真台账）、XXVI Gitignore Discipline——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`；`.specify/shared/guidelines/user-facing-output.md`。
- **既有机制 owner（只读边界）**：superagent-subagent 角色与协议归 `shared/definitions/superagent-definitions.md`；子代理三模态、并发义务、workdir harness 与反嵌套治理归 `shared/definitions/subagent-definitions.md`；Agent 三层分类归 `shared/definitions/agent-definitions.md`；技能引用语法归 `shared/definitions/skill-reference-definitions.md`；表面朝向（`classification`）与「显式路径调用是 delegation 不是 registration」归 `shared/definitions/surface-interface-definitions.md`；有状态技能与 STATE-SYNC 提示归 `shared/definitions/stateful-skill-definitions.md`；反馈/运行判定/量化与阈值归 `shared/workflow/feedback-step.md`、`scripts/python/run-determination.py`、`scripts/python/feedback-utils.py`、`scripts/python/exec-quant.py`；收口与制品提交归 `shared/workflow/artifact-commit-step.md`；阶段三段骨架、只读阶段记账例外与 `WRAPUP-DEFERRED` 归 `skills/external/sdd-loop-driver/references/stage-prompts.md`；嵌套 SDD 调用归 `skills/external/sdd-loop-driver/references/nested-invocation.md`；同作者检测委派归 `shared/workflow/objective-analysis-gate.md`；结构审视为 131 既有 owner（`shared/definitions/pre-action-structure-review-definitions.md`），本特性不复述也不虚构其未落地的 `delegation-reuse carrier`。
- **确认门与快速失败**：`.specify/shared/guidelines/confirmation-gates.md`；`.specify/shared/guidelines/fast-fail.md`（子代理派发注入与异常行）。
- **脚本、目录与分类契约**：`.specify/shared/definitions/script-interface-definitions.md`（`-h`/`--help`、`--version`、未声明选项非零退出、零副作用）；`.specify/shared/definitions/flow-class-definitions.md`；`.specify/shared/guidelines/directory-governance.md`；`.specify/shared/guidelines/temp-directory-discipline.md`；`.specify/shared/guidelines/gitignore-discipline.md`。
- **验收与测试**：`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict、SC `Path`）；`.specify/shared/guidelines/test-execution-efficiency.md`；AGENTS.md § Testing（唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`）；`.specify/shared/workflow/artifact-commit-step.md`；`.specify/workflow/git.md`（不 push）。
- **既有守卫不回退**：§ 现状锚点 列出的技能/反馈/surface/stateful 守卫并存；本线 MUST NOT 削弱既有断言。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 委派语义有唯一定义点，相邻概念可判定地划清 (Priority: P1)

框架维护者、技能作者与代理要能打开一个 owner 文档就判断「这次调用算不算技能委派」：一个正在执行的技能把一项有界职责交给另一技能、后者按自己的 `SKILL.md` 执行并把结果交给前者，才算 skill-to-skill 委派；命令模板委派技能、superagent↔subagent 派发边、`run-skills` 的显式路径执行、技能文档引用、团队/代理席位派发、同作者检测委派、嵌套 SDD 调用各自保留既有 owner，只以可判定规则与本概念划界。责任主体明确：调用者决定与消费、被委派技能对自己的执行与产出负责、根会话独占用户可见输出。

**Why this priority**: 没有单一含义 owner 与可判定的相邻边界，后续形态、载荷、声明与后处理都无法一致落地，容易把命令→技能、代理派发或 pure 文档引用误读为技能委派。

**Independent Test**: 在 owner 页定位定义、责任主体与相邻概念边界表；用确定性守卫断言各边界行存在且与既有 owner 指针一致；对照既有 owner 文本确认无可判定的冲突或第二定义点。

**Acceptance Scenarios**:

1. **Given** 新建的 owner 文档 [[STR-001]]，**When** 查找技能委派的定义、触发条件与调用者/被委派者/根会话的责任划分，**Then** 定义与责任均在该页唯一定义，其他文档只以指针引用（承载：FR-002、FR-003；SC-001）。
2. **Given** 一个待判断的调用场景（命令模板调用技能、superagent 派发子代理、`run-skills` 按路径执行技能、技能正文引用另一技能文档、团队席位派发、同作者检测委派、嵌套 SDD 调用、`run-skills` 自调用），**When** 对照相邻概念边界表，**Then** 每类都有「是/不是技能委派」的可判定判据与 owner 指针，无模糊措辞；`run-skills` 自调用被判为 runner 递归而非技能委派（承载：FR-004；SC-001）。
3. **Given** `isolated-subagent` 形态的一次技能委派，**When** 判定它与 superagent-subagent 模型的关系，**Then** 恰好形成一条角色边，遵循七字段下行、uplink 与终止结算，不新增角色值、层或实体类型；同一技能的内联形态不形成派发边但保留用于后处理归属的链身份（承载：FR-005；SC-001）。
4. **Given** 既有 owner 文档（`superagent-definitions.md`、`subagent-definitions.md`、`surface-interface-definitions.md`、`skill-reference-definitions.md`、`stateful-skill-definitions.md`），**When** 检索技能委派语义的定义点，**Then** 不出现第二定义点或复述闭集，仅出现指向 [[STR-001]] 的指针（承载：FR-002、FR-032；SC-001、SC-007）。

---

### User Story 2 - 两种委派实现形态有封闭取值与可判定选择判据 (Priority: P1)

默认情况下，一次技能委派产生独立子代理调用被委派技能（`isolated-subagent`），遵循 superagent-subagent 结构并复用既有派发承载与角色信封；只有在封闭的特例理由成立时，才允许当前 agent 与当前 session 内同步内联调用（`inline-session`）。两种形态的等价面（同一语义合同）与差异面（上下文继承、权限与写范围、可见性、失败回传、记账身份、并发与嵌套约束）逐项成文，选择由判据决定而不是习惯。

**Why this priority**: 两种形态是用户委托的核心要求；若没有默认规则与封闭准入理由，「内联更省事」会侵蚀隔离与并发能力，或反之让必须共享会话上下文的技能无法合法工作。

**Independent Test**: 构造形态选择矩阵（有界任务 + 合法承载、依赖会话上下文、无隔离承载、需交互连续性、仅因省事/更快、无理由编码），运行选择规则断言 chosen form 与被拒理由；对照 owner 页断言等价/差异面齐全。

**Acceptance Scenarios**:

1. **Given** 一项可由有界载荷表达且存在合法隔离承载的委派职责，**When** 求值形态选择，**Then** 选择 [[STR-002]] 并记录该形态，不得默认落入内联（承载：FR-006、FR-007、FR-008；SC-002）。
2. **Given** 被委派技能依赖当前会话的实时上下文（载荷无法表达），**When** 选择形态，**Then** 仅以 [[STR-004]] 为理由选择 [[STR-003]] 并在调用者结果中记录该理由码；宿主无合法隔离承载时仅以 [[STR-005]]；需要同回合交互连续性时仅以 [[STR-006]]（承载：FR-006、FR-009；SC-002）。
3. **Given** 调用者以「省事 / 更快 / 简单」或闭合集之外的理由、或无理由地请求内联形态，**When** 校验形态选择，**Then** 该选择被拒绝并具名为非法内联理由，不得静默降级为内联（承载：FR-008、FR-009；SC-002）。
4. **Given** owner 页的等价面/差异面矩阵，**When** 逐项核对上下文继承、权限与写范围、可见性、失败回传、记账身份、并发与嵌套约束，**Then** 两种形态共享同一语义合同且各项差异有明确取值与约束（承载：FR-010；SC-002）。

---

### User Story 3 - 委派输入与输出有统一契约且复用既有信封 (Priority: P1)

调用者向被委派技能传入的职责、权威文档、参数、上下文、身份与角色字段、写域与并发声明、决策块与持久化输入落点，全部组装自既有信封（三段骨架、命令→技能模板字段、superagent-subagent 七字段与四注入、workdir harness 三件套、决策块），不另起第二套载荷。被委派技能回传结构化结果、证据指针、显式异常行、并发读数三元组与返回身份（隔离形态另含 harness 回执与结算证据）；缺项即不完整，调用者不得消费结论或补填；失败与异常逐层原样上送，不掩盖、不伪造结算。

**Why this priority**: 输入/输出是委派的接口面；没有统一契约与不完整回传的拒绝规则，父层会消费半成品、漏掉异常或重复造一套载荷。

**Independent Test**: 构造缺字段的输入载荷与缺项的回传（缺异常行 / 缺 harness 回执 / 缺并发三元组 / 缺证据指针），断言拒绝派发、不消费结论、逐层传播异常；核对内联形态保留被委派技能的异常行与 STATE-SYNC 行；校验载荷字段全部来自既有 owner 既有字段。

**Acceptance Scenarios**:

1. **Given** 一次隔离形态委派，**When** 组装输入载荷，**Then** 载荷含目标技能归一化引用、有界职责、权威文档、参数/上下文、调用者与链身份、写线/写域与并发声明、回传契约、适用的决策块、快速失败条款、既有四注入与 workdir harness 三件套；任一必需字段缺失即阻断派发，且不存在第二套载荷 schema（承载：FR-011；SC-003）。
2. **Given** 被委派技能回传缺少结果路径、证据指针、显式异常行、并发三元组、返回身份或隔离形态的 harness 回执/结算证据之一，**When** 父层核验收到的回传，**Then** 判为不完整回传，父层 MUST NOT 消费结论、MUST NOT 补填缺失字段（承载：FR-013；SC-003）。
3. **Given** 被委派技能失败或返回显式 `ANOMALY:` 行，**When** 向父层传播，**Then** 失败分类沿用快速失败二元分诊与既有结算值集（不新增值），异常行原样上送，不得伪装成功或静默重试；确认门控规则不变（承载：FR-014；SC-003）。
4. **Given** 一次内联形态委派，**When** 调用者把输入交给被委派技能并取回其产出，**Then** 输入/输出语义字段与隔离形态一致（仅省去派发专属字段），被委派技能输出的异常行与 STATE-SYNC 行被原样保留，且不得编造结算边或结算证据（承载：FR-015；SC-003）。

---

### User Story 4 - 技能内委派声明与动态触发可机械校验 (Priority: P1)

每个技能在自己的 `SKILL.md` 内以 `## Delegation Declaration`（[[STR-010]]）小节明确记录本技能可能委派给哪些技能：每行一个目标技能引用与一个非空触发条件；没有小节即表示不委派。运行时只在触发条件成立的当下动态委派，不静态全量调用；调用未声明的目标即缺陷（[[STR-009]]）。确定性只读校验器检查目标可解析性、重复、自身/祖先、禁用目标（driver/loop 技能）与空条件，并对技能正文中的显式跨技能执行引用做未声明审计；create-skills / improve-skills / run-skills / run-agent 与技能模板/脚手架在各自面上维护与尊重该声明，external 与 internal 两层技能同规，声明随技能包经镜像分发。

**Why this priority**: 用户委托明确要求技能内部「明确记录当前技能会委派给哪些技能，在执行时动态按情况触发」；没有声明面与校验，动态触发无法与任意临时调用区分，声明也容易沦为第二真源。

**Independent Test**: 构造合法声明、缺条件声明、未声明调用、目标不可解析/重复/自身/祖先/driver-loop 目标、无声明技能等夹具运行校验器断言退出码与可区分 finding；检查模板/脚手架与 create/improve/run-skills/run-agent 的接入行；运行既有技能回填审计断言未声明 error 数为 0。

**Acceptance Scenarios**:

1. **Given** 一个声明了委派的技能，**When** 读取其 `## Delegation Declaration`（[[STR-010]]），**Then** 每行含一个经既有技能引用语法归一化的目标与一个非空触发条件；无该小节的技能读作不委派；声明只含目标引用与条件，不复制目标技能规则（非第二真源）（承载：FR-023；SC-004）。
2. **Given** 技能正文执行了未声明目标，或声明的目标不可解析 / 重复 / 指向自身或祖先 / 指向 driver 或 loop 技能 / 触发条件为空，**When** 运行确定性只读校验，**Then** 对应情形给出可区分 finding，合法输入退出 0、违规退出 1、输入错误退出 2，零写盘（承载：FR-023、FR-025；SC-004）。
3. **Given** 一个技能声明了多个可能目标，**When** 执行时只有部分触发条件成立，**Then** 只动态委派条件成立的目标（不静态全量调用），并在调用者结果中记录已触发的委派（目标、形态、理由）；未触发的声明不构成缺陷（承载：FR-024；SC-004）。
4. **Given** 技能模板、创建/改进/运行技能与派发技能的接入面，**When** 检查创建新技能、优化改变委派、经 `run-skills` 执行带声明技能、经 `run-agent` 派发隔离委派，以及镜像分发，**Then** 各接入面按契约维护、尊重或校验声明，external/internal 两层同规，既有显式跨技能调用已完成声明回填（未声明审计零 error）（承载：FR-025、FR-026；SC-004）。

---

### User Story 5 - 递归与嵌套委派受循环、深度、预算、写域与反嵌套边界约束 (Priority: P1)

技能委派可以递归/嵌套（A→B→C），但链上每一层都携带身份、深度位置、共享 run 身份与特性上下文，结果按子项归属逐层聚合回传；自委派或回到链上祖先被拒绝（[[STR-007]]），超过自链根起 2 条委派边的深度被拒绝（[[STR-008]]）；委派不放大既有并发槽位、reserve、单元预算或上限，并发被委派单元使用合法进程承载且文件级写域不相交（否则由既有机制串行化或拒绝）；既有反嵌套治理（阶段执行者叶子、禁止委派给 driver/loop 技能、禁止 SDD-within-SDD、virtual 不得承载、one run per member、宿主 in-process 不得作为并发承载、session-creation API 不是承载）全部保持有效，只对 `subagent-definitions.md` 做最小边界修订以区分「单一声明目标作为叶子任务权威」与环境性技能加载。

**Why this priority**: 递归与嵌套若无防护会成为无限循环、预算放大或反嵌套逃逸的入口；用户委托专门要求处理递归与嵌套，并不得放大既有槽位/预算。

**Independent Test**: 构造链 A→B→C、A→B→A 环、自委派、深度 3 链、超预算/超槽位请求、写域相交的并发委派、试图委派 driver/loop 技能或承载嵌套 SDD 运行、以宿主 in-process 承载并发等夹具，逐项断言允许/拒绝、具名理由、聚合回传与边界读数。

**Acceptance Scenarios**:

1. **Given** 链 A→B→C 无环且深度不超过 2 条委派边，**When** 执行嵌套委派，**Then** 每层携带父/子身份、深度位置、共享 run 身份与特性上下文，最终聚合回传保留每个子项的结果、证据路径、失败与异常且不替代子证据（承载：FR-016；SC-005）。
2. **Given** A→B→A 环或技能委派给自身，**When** 求值委派请求，**Then** 请求被拒绝并具名 [[STR-007]]，不产生第二次执行（承载：FR-017；SC-005）。
3. **Given** 从深度 2 的单元再次发起委派（将形成第 3 条委派边），**When** 求值委派请求，**Then** 请求被拒绝并具名 [[STR-008]]，任何技能不得抬高上限，既有 SDD permitted chain 深度 2 不受影响（承载：FR-018；SC-005）。
4. **Given** 并发被委派单元或超预算请求，**When** 校验并发与写域声明，**Then** 委派只消耗调用者既有槽位/reserve/预算且 N≥2 使用合法进程承载、inline 永不计为并发、文件级写域相交时由既有机制串行化或拒绝；同时委派 driver/loop 目标、阶段执行者承载 SDD 运行、宿主 in-process 并发承载或 session-creation API 承载均被拒绝，既有禁令逐条保持（承载：FR-019、FR-020、FR-021、FR-022；SC-005）。

---

### User Story 6 - 委派链中各单元各自完成框架后处理，不双重记账也不漏记 (Priority: P1)

一个命令或技能委派另一技能后，链上每个运行时可达的合格单元都以自身 `(unit_id, run_id)` 完成自身的 Run Determination / Exec Quant / Feedback Record；调用者不得抑制、代写或事后回填被委派技能的记录，被委派单元也不得写父单元记录。委派链共享 run id 而各单元 unit_id 不同，故既有引擎的 `(unit_id, run_id)` 去重不会互相吞并；同一技能在一次 run 内被多次委派仍按既有去重语义至多一条条目；`simple-unit` 跳过与 `duplicate` 同样计入记账核验；只读阶段的三步记账例外与 `WRAPUP-DEFERRED` 语义在委派链中继承；STATE-SYNC 提示行被原样保留；probe、closeout、observer、证据与镜像边界不被新增第二套。

**Why this priority**: 用户委托点名 feedback 等框架后处理在委派过程中必须正确处理；现状已有零散规则与先例，但缺少委派链的统一归属与禁止双重/漏记要求。

**Independent Test**: 驱动一个命令委派技能、技能再委派技能的链，检查 `session/`、`feedback/`、`exec-quant/` 记录按 `(unit_id, run_id)` 逐单元存在且无重复/缺失；模拟同技能两次委派、`simple-unit`、只读阶段、无法写账（`WRAPUP-DEFERRED`）、有状态技能的 STATE-SYNC 行，断言引擎读数与既有规则一致。

**Acceptance Scenarios**:

1. **Given** 一条含多个运行时可达单元（命令与各被委派技能）的委派链，**When** 各单元到达 wrap-up，**Then** 每个合格单元以自身 `(unit_id, run_id)` 产生自己的 Run Determination、Exec Quant、Feedback Record；共享 run id、unit_id 互异；调用者不抑制、不代写、不回填，子单元不写父记录（承载：FR-027、FR-028；SC-006）。
2. **Given** 同一技能在一次 run 内被委派两次，或某单元 `run-determination` 因 `--complexity simple` 跳过，**When** 记录并核验记账，**Then** 前者按 `(unit_id, run_id)` 去重返回 `duplicate: true` 且只有一条反馈条目，后者返回 `skipped: simple-unit` 且不写判定记录；两者在记账核验中同样计入满足；有特性上下文时每条记录携带 `--feature` 与 `--feature-id`（承载：FR-028、FR-029；SC-006）。
3. **Given** 只读阶段（如 analyze）中的委派，**When** 执行 wrap-up，**Then** 三步记账是唯一获准写面且被委派单元照常执行自己的三步；确无法写账时单元最后一行输出 `WRAPUP-DEFERRED: <原因>`，既有 owner 在放行前补跑三步并留指针，未补跑不得判完成（承载：FR-030；SC-006）。
4. **Given** 被委派技能声明 `stateful: true` 且执行了写入点，**When** 回传进入调用者，**Then** STATE-SYNC 提示行被原样保留（不吞掉、不伪造）；同时 probe 归因、closeout/artifact commit、observer/journal、证据路径与镜像同步均沿用既有 owner，无第二收据、第二 observer、第二存储或双重/缺失记录（承载：FR-031；SC-006）。

---

### User Story 7 - 复用-first 落点、确定性守卫与范围闭合 (Priority: P2)

本特性只新增一个概念 owner 文档 [[STR-001]]（框架源 + 镜像），既有 owner 仅在边界必需处做最小指针式修订（反嵌套边界句、framework-map 行、技能指南与参考文档指针、技能模板与脚手架、create-skills / improve-skills / run-skills / run-agent 接入面）；不引入第二套机制、存储、注册表、运行时、调度器、队列或依赖，不新增技能或命令。确定性守卫经唯一测试入口验证红/绿与变异演练；镜像由 `sync-mirrors.py` 生成且零漂移；范围闭合、委托原文逐字承载与不 push 按包含性声明判定。

**Why this priority**: 落点与守卫保证前述语义不是纸面定义而是可判定、可回归的框架能力，同时守住宪法 IX 的零过度工程与 XIV 的单一真源。

**Independent Test**: 检查改动路径集合全部落在 `plan.md` § Expected Artifact Set 与规格子树证据类内；运行镜像 `--check` 与新增守卫、变异演练、既有相关守卫与全量基线比较；核对 `**Input**` 逐字符承载委托原文。

**Acceptance Scenarios**:

1. **Given** 落地后的 owner 文档与既有 owner，**When** 检查指针与镜像，**Then** [[STR-001]] 与 `.specify/` 镜像字节一致、既有 owner 仅含必要指针/最小修订、framework-map 与技能指南/参考文档指针可定位、`sync-mirrors.py --check` 零漂移（承载：FR-032；SC-007、SC-009）。
2. **Given** 新增守卫与既有相关守卫，**When** 经唯一入口 `scripts/bash/run-tests.sh` 运行并执行变异演练，**Then** 新增守卫全绿、至少一次移除关键规则使具名守卫转红、既有守卫未被削弱、全量套件相对冻结基线零新增失败（承载：FR-033；SC-008）。
3. **Given** 交付后的变更集，**When** 执行结构化搜索与目录/依赖清单比对，**Then** 不存在第二套存储/注册表/运行时/调度器/队列、无新运行时依赖、无未登记目录、无新增技能或命令、镜像未手改（承载：FR-032、FR-034；SC-007）。
4. **Given** 派发简报 §1.1 的委托原文与 feature base `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`，**When** 运行委托保真与范围闭合复算，**Then** `**Input**` 逐字符包含原文；允许差异集之外路径数为 0、允许集内满足禁止项扫描为零、无 push；任一推翻条件命中即失败（承载：FR-001、FR-034；SC-010）。

---

### Edge Cases

- 技能把自身列为委派目标（自委派）：按循环规则拒绝并具名 [[STR-007]]；`run-skills` 对自身目标的普通执行按 runner 递归而非技能委派（FR-004、FR-017）。
- 链 A→B→A 或更长的祖先回环：按循环规则拒绝，不产生第二次执行（FR-017）。
- 链深度达到 2 条委派边后继续委派：拒绝并具名 [[STR-008]]；任何技能不得抬高上限，SDD permitted chain 深度 2 仍独立生效（FR-018、FR-021）。
- 目标技能未在调用者 `## Delegation Declaration` 中声明：判缺陷并具名 [[STR-009]]（与 FR-025 的静态审计一致）；空声明小节或无小节均表示不委派（FR-023）。
- 声明目标不存在、不可解析、两层同名冲突（借既有 `dual-layer` 失败语义）、重复目标、空触发条件：校验器给出可区分 finding 且合法输入不误报（FR-025）。
- 声明的目标是 driver / loop 技能，或被委派子代理试图启动/承载 SDD 运行：拒绝，既有反嵌套与 nested-invocation 边界不变（FR-021、FR-022）。
- 仅因「省事 / 更快 / 简单」请求内联形态，或无理由码、或理由码不在封闭集：拒绝（FR-008、FR-009）。
- 内联形态被用于 N≥2 并发单元或宣称并发：拒绝，inline 永不计为并发承载（FR-009、FR-019）。
- 宿主提供原生 in-process subagent 路径并试图用于并发委派：按既有禁令拒绝作为并发承载（FR-007、FR-021）。
- 隔离形态载荷缺七字段之一、缺 workdir harness 三件套之一、缺四注入之一或缺决策块（当实施已记录决策）：阻断派发（FR-011、FR-016、FR-021）。
- 回传缺结果路径、证据指针、异常行、并发三元组、返回身份、harness 回执或结算证据：判不完整，不得消费结论或补填（FR-013）。
- 被委派技能返回异常行但退出码为 0，或失败但无异常行：按既有结算与快速失败规则分类，不伪造成功（FR-014、FR-016）。
- 同一技能在一次 run 内被多次委派：`(unit_id, run_id)` 去重返回 `duplicate: true`，至多一条反馈条目；不得强行制造重复（FR-028）。
- 只读阶段委派且被委派单元正常写账：三步记账是唯一写面并照常执行（FR-030）。
- 只读阶段委派且被委派单元无法写账：最后一行输出 `WRAPUP-DEFERRED: <原因>`，既有 owner 放行前补跑三步；该行不是完成信号（FR-030）。
- 有状态被委派技能执行写入点：STATE-SYNC 提示行由调用者原样保留，不吞掉也不伪造（FR-015、FR-031）。
- 独立安装/standalone 模式（`${SKILL_WORKDIR}/.specify/` 不存在）：被委派技能按既有 runtime-mode 门跳过敏捷 Wrap-up；internal 目标技能拒绝执行（既有 `run-skills` 规则，沿用不改）。
- 并发被委派单元的写域相交：由既有单写者 / line-registry / worktree-per-write-line 机制串行化或拒绝，不引入第二把锁（FR-020）。
- 父层试图把多个子单元的 feedback / exec-quant 记录求和为自己的记录，或把子单元记录当父记录提交：判双重记账缺陷（FR-027、FR-029）。
- 命令→技能委派（如 `/speckit.review` 的四单元）与技能→技能委派混用：命令面按既有 `## Skill Delegation` 模板接线，技能面按本声明与形态规则；两者的记账单元各自成立（FR-004、FR-027）。
- `pre-action-structure-review-definitions.md:37` 的未落地 `delegation-reuse carrier` 被当作既有机制引用：拒绝把未落地引用当作事实，须在 clarify/plan 中裁定处理；本规格不虚构（A-09）。
- 返回结果中包含 `[[STR-001]]` 等字面量或新闭集 token 时，测试与文档以 Shared Strings 表为单一引用点，不复制散落。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载派发简报 §1.1 的用户委托原文（含原语言、标点、双空格与引号，不翻译、不改写、不概括）；原文及其语言为 canonical，本规格的 FR/SC 是其可判定解读而非替代；任何行动前转述按 Commission Fidelity 纪律记录保真台账（合宪 XXV；`shared/definitions/commission-fidelity-definitions.md`）。
- **FR-002**: 技能委派概念 MUST 有唯一权威定义点：新建 owner 文档 [[STR-001]] 拥有技能委派术语定义、触发条件与责任主体、相邻概念边界、两种形态及选择判据、输入/输出契约边界、递归/嵌套规则、技能内声明语义与后处理归属；其他位置 MUST 只按路径/节锚引用，MUST NOT 复述其闭集、判据或表；任何新的闭集值域 MUST 由该 owner（或其登记的唯一声明事实）单一声明。
- **FR-003**: owner 文档 MUST 给出技能委派的定义：当一个正在执行的技能（调用者）在自己的 `SKILL.md` 工作流中把一项有界职责交给另一技能（被委派者），后者按自身 `SKILL.md` 执行并将结果交回，即构成一次 skill-to-skill 委派；调用者负责委派决定、输入载荷、结果消费、聚合回传与自身 Wrap-up；被委派者负责自身执行、产出与自身 Wrap-up；用户可见输出只由根执行者负责（owner: `shared/guidelines/user-facing-output.md`）。
- **FR-004**: owner 文档 MUST 以可判定判据划清至少以下相邻概念边界（每行：概念、是否技能委派、判据、既有 owner 指针）：命令模板→技能执行（命令面委派，`surface-interface-definitions.md` § 7“delegation, not registration”）；superagent↔subagent 角色边与派发（`superagent-definitions.md`）；`run-skills` 显式路径解析与执行（runner，含自调用属 runner 递归而非技能委派）；技能文档引用/阅读（非委派）；团队/代理席位派发（`create-team` / `run-agent` / `agent-definitions.md`）；同作者检测委派（`objective-analysis-gate.md` 的子代理检测，非技能委派）；团队席位嵌套 SDD 调用（`nested-invocation.md`，非技能委派）；普通文档指针引用（非委派）。边界表 MUST NOT 修改这些既有 owner 的语义。
- **FR-005**: owner 文档 MUST 说明与既有 superagent-subagent 结构的关系：`isolated-subagent` 形态的每次委派恰好形成一条角色边（父=调用者执行，子=被委派技能执行），遵循 `superagent-definitions.md` 的七字段下行、返回 uplink、终止结算与角色深度语义；MUST NOT 新增角色值、第四层、实体类型或第二套协议；`inline-session` 形态不形成派发边（无独立 Execution 与角色边），但 MUST 携带用于后处理归属的链身份（见 FR-016）。
- **FR-006**: 委派形态 MUST 只有两个封闭取值：[[STR-002]]（独立子代理形态，通常形态）与 [[STR-003]]（当前 agent 与当前 session 内直接调用形态，特殊场景形态）；取值由 owner 文档单一声明与解释；每次委派调用 MUST 恰好选择其一并在调用者结果/回传中记录所选的形态取值；MUST NOT 发明第三形态或隐含形态。
- **FR-007**: 通常形态 [[STR-002]] MUST 以独立子代理调用被委派技能：一次新的、隔离上下文的 Agent Execution，以目标技能的 `SKILL.md` 为唯一有界任务权威，按既有派发承载落地（同族 fork 承载 / 异构 subprocess 承载；native 仅按既有单派发规则；宿主 in-process subagent 路径 MUST NOT 作为并发承载；session-creation API 不是承载）；载荷携带七字段下行与四注入及 workdir harness 三件套；父层按既有 Termination 契约结算该次尝试并仅消费完整回传；MUST NOT 新增派发机制、调度器或队列。
- **FR-008**: owner 文档 MUST 给出可判定的形态选择规则：当职责可由有界载荷表达且存在合法隔离承载时 MUST 选择 [[STR-002]]（默认）；仅当至少一个封闭理由成立时才 MAY 选择 [[STR-003]]；「省事 / 更快 / 简单 / 成本」或闭合集之外的理由、或无理由编码的内联选择 MUST 被拒绝并具名为非法内联理由，不得静默降级。
- **FR-009**: 特殊形态 [[STR-003]] MUST 仅以封闭理由集之一的具名理由成立并记录于调用者结果：[[STR-004]]（被委派技能依赖当前会话的实时上下文，有界载荷无法表达）；[[STR-005]]（宿主不提供合法隔离承载，沿用既有 virtual 降级语义）；[[STR-006]]（需要同回合交互连续性/同步交互）；该形态在当前 agent/session 内同步读取并遵照被委派技能的 `SKILL.md` 执行，无独立上下文、无并发、共享会话预算与写作用域，MUST NOT 承载 N≥2 并发或 SDD 运行，MUST NOT 伪造派发边或结算证据；理由码与形态 MUST 可在复核时重新判定。
- **FR-010**: owner 文档 MUST 给出两形态的等价面与差异面：等价面至少含委派语义定义、输入/输出契约义务、身份与归属（用于后处理记账）、失败与异常传播、声明与动态触发、后处理责任；差异面至少逐项声明上下文继承（隔离独立上下文 vs 共享当前会话）、权限与写范围（声明写域/隔离工作区 vs 调用者作用域）、可见性（既有产物三元组/派发记录 vs 会话内联）、失败回传通道（终止结算 vs 直接返回）、记账身份（独立 `unit_id` + 共享 run 身份 vs 同一链上的单元归属）、并发（可作并发单元 vs 严格串行）、嵌套约束（角色边链 vs 会话内链）。消费者 MUST 按指针引用该矩阵而不复述。
- **FR-011**: 委派输入 MUST 由既有信封组成、不得另起第二套载荷 schema：至少包含目标技能引用（经 `skill-reference-definitions.md` 归一化）、有界职责与任务边界、权威文档/简报、参数与上下文、调用者与链身份（见 FR-016）、写线/写域与并发声明、回传契约与返回通道、适用的决策块（`decision-definitions.md` § 传递与实施）、快速失败条款与四注入（快速失败、并发义务、报告义务、再锚定锚摘要）、以及隔离形态的 workdir harness 三件套；语义组成为既有阶段三段骨架（背景与权威文档 / 执行要求 / 完成尾标与回传契约）与命令→技能模板 `Inputs`/`Outputs` 字段的等价组合，不新增第二套骨架；任一必需字段缺失即阻断派发。
- **FR-012**: 持久化输入/输出与临时文件 MUST 落在既有受制裁位置（目标项目 workdir、spec 目录、证据目录、受制裁临时根等），MUST NOT 新建存储根、第二状态面或把状态数据放进技能包；临时材料遵循临时目录纪律（已忽略的受制裁根）与 gitignore 纪律，技能状态与 policy 边界沿用 `stateful-skill-definitions.md` 与 `mechanism-policy-definitions.md`。
- **FR-013**: 委派输出/回传 MUST 为结构化结果并至少携带：结果或交付物路径、证据指针、显式异常行（无异常时明确写“未发现异常”）、并发读数三元组（`requested` / `effective` / `effective_reason`，缺区间时用既有 `not_evaluated` 字面量而非 `0` 或估算）、返回者身份；隔离形态另 MUST 携带 `harness=<解析路径>`（或 `harness=absent`）回执与既有 Termination 契约要求的结算证据；缺任一必需项即判回传不完整，父层 MUST NOT 消费结论、MUST NOT 补填缺失字段。
- **FR-014**: 委派失败与异常 MUST 按既有分类与集合传播：快速失败二元分诊（修正 vs 决策）与显式异常行（`ANOMALY: <一句话事实>`）沿用 `shared/guidelines/fast-fail.md`；确认门控沿用 `shared/guidelines/confirmation-gates.md`，不新增门；隔离形态的结算值沿用 `superagent-definitions.md` § Termination 的七值封闭集，MUST NOT 新增或自创取值；失败与非完整回传 MUST 逐层原样上送父层，禁止伪装成功、静默重试或静默修复（反应仍按既有 report / retry / stop）。
- **FR-015**: 内联形态的输入/输出 MUST 与隔离形态保持同一语义合同（仅省去派发专属字段，如角色边七字段、workdir harness 三件套与结算证据）；调用者 MUST 原样保留被委派技能产出中的显式异常行与 STATE-SYNC 提示行（不吞掉、不伪造，沿用 `run-skills` 转述保留先例）；失败 MUST fail-closed；MUST NOT 编造派发边、结算值或 harness 回执。
- **FR-016**: 委派链身份与归属 MUST 逐层传递：每次委派携带父身份、子身份（隔离形态为派发 label，内联形态为目标技能身份加调用链记录）、共享 run 身份（按既有 run-id 规则）、链根身份、深度位置（链根执行=0，每层 +1）与特性上下文（requirement key / feature id，存在时）；返回 MUST 保留逐子项归属（每个子项的结果、证据路径、失败与异常），聚合结果 MUST NOT 替代子项证据，父层可逐层下钻。
- **FR-017**: 循环与自委派 MUST 被阻止：任何技能 MUST NOT 委派给自身或委派链中任一祖先/活动技能；命中 MUST 拒绝该次委派并具名理由 [[STR-007]]，不产生第二次执行；`run-skills` 对自身目标的普通执行属 runner 递归而非技能委派（FR-004），不受本条改写。
- **FR-018**: 委派深度 MUST 有封闭上限：自链根执行（depth 0）起最多 2 条委派边（depth 1 与 depth 2）；超过上限的委派 MUST 被拒绝并具名理由 [[STR-008]]；任何技能或配置 MUST NOT 抬高该上限；既有 SDD permitted chain 深度 2 与授权规则（`subagent-definitions.md` § Dispatch-Time Governance Obligation）保持独立并存，委派 MUST NOT 扩展 SDD 链深度或授予 SDD 承载资格。
- **FR-019**: 委派 MUST NOT 放大既有槽位或预算：每次委派只消耗调用者既有并发槽位、verifier reserve 与单元预算上限，MUST NOT 新建槽位池、抬高 `shared/declarations/facts/concurrency-slot-and-reserve.yaml` 的上限、抬高 `unit_count_ceiling` 或 per-run cap；N≥2 个并发被委派单元 MUST 使用合法进程承载（fork / subprocess），内联形态永不计为并发承载；各单元的并发读数三元组逐层进入父聚合，缺失区间按既有规则记 `not_evaluated`，MUST NOT 写 `0` 或估算。
- **FR-020**: 每次委派 MUST 声明写域/territory：并发被委派单元的文件级写域 MUST 不相交，否则 MUST 由既有单写者 / line registry / worktree-per-write-line / ownership 机制串行化或拒绝，MUST NOT 静默并行写或引入第二把锁；隔离形态子代理在其声明的 workdir（含独立 worktree 时）内工作；内联形态共享调用者的会话与写作用域，MUST NOT 越出调用者已声明写域或在其外层写入。
- **FR-021**: 既有反嵌套治理 MUST 全部保持有效：派发提示词 MUST NOT 引用 driver/loop 技能、MUST NOT 含循环逻辑；阶段执行者是叶子且 MUST NOT 启动或承载 SDD 运行；SDD-within-SDD 递归禁止；virtual 模态不得承载 SDD 运行；one run per member 硬上限不变；宿主内建 in-process subagent 路径 MUST NOT 作为并发承载；session-creation API 不是承载；driver topology（加载者即驱动者、亲自执行 U0–U6、不派发嵌套驱动）不变。`isolated-subagent` 形态的唯一目标技能以显式路径作为该叶子的有界任务权威，仅当目标不是 driver/loop 技能、该边不授予新的派发职责（`dispatch_duty` 维持既有治理判定）、且子代理在其深度保持叶子；`shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation 的反嵌套句 MUST 做最小边界修订以写明「单一声明目标技能作为叶子任务权威」与环境性技能加载的区别，其余禁令逐字保留、不得放宽。
- **FR-022**: 嵌套 SDD 调用 MUST 与技能委派保持正交：团队席位经 `skills/external/sdd-loop-driver/references/nested-invocation.md` 启动的嵌套 SDD 运行不是技能委派；技能委派 MUST NOT 被用于启动、承载或替代嵌套 SDD 运行，被委派技能 MUST NOT 成为 driver host；既有授权谓词、六项入口校验与 handoff 契约不变。
- **FR-023**: 技能内委派声明 MUST 落在技能自身 `SKILL.md` 的 `## Delegation Declaration`（[[STR-010]]）小节：每行恰是一个经 `skill-reference-definitions.md` 归一化的目标技能引用加一个非空触发条件（机器可解析的配对行文法，plan 可细化具体标点但 MUST 保持逐行可解析）；声明小节缺席或空显式声明均读作「不委派」；声明只携带目标引用与触发条件，MUST NOT 复制目标技能规则或成为第二真源；技能正文执行了未在声明中列出的目标技能 MUST 判为缺陷并具名 [[STR-009]]；命令模板的 `## Skill Delegation` 小节属于命令→技能接线，不是本声明面。
- **FR-024**: 声明只是潜在集合，触发 MUST 动态：运行时仅当某声明行的触发条件在当下情境成立时才委派该目标，MUST NOT 静态无条件下调用所有声明目标；已触发的委派（目标、形态、理由码或条件依据）MUST 记录在调用者既有的结果/报告/回传载体中（不新建存储）；未触发的声明不构成缺陷。
- **FR-025**: 确定性只读校验与审计 MUST 存在（复用既有只读检查器或新增一个只读检查器，具体载体归 plan）：解析每个技能的 `## Delegation Declaration`（[[STR-010]]），校验目标经既有引用语法归一化与位置阶梯可解析、拒绝重复目标、自身/祖先目标、driver/loop 目标与空触发条件（各为可区分 finding）；对技能正文中的显式跨技能执行引用做未声明审计；执行入口零写盘，若为可执行脚本则遵循 Script Interface Contract（`-h`/`--help`、`--version`、未声明选项非零退出，退出码 0 合法 / 1 违规 / 2 输入错误）；MUST NOT 新增注册表、索引或第二声明存储；既有技能完成回填后未声明审计的 error 数为 0。
- **FR-026**: 技能创作、改进与运行面 MUST 接入声明契约：`templates/skills-template.md` 与 `scripts/bash/create-new-skill.sh` 以指针登记可选的 `## Delegation Declaration`（[[STR-010]]）且脚手架产物缺省无声明；`create-skills` 在创建与质量清单中判定并登记声明；`improve-skills` 在委派关系变化时同批更新声明（不迁移状态）；`run-skills` 遵循既有解析/转述义务并在目标技能发生委派时按本契约执行、原样保留返回异常行与 STATE-SYNC 行；`run-agent` 派发治理接受 `isolated-subagent` 委派载荷边界（与 FR-021 的最小修订同处）；external 与 internal 两层技能同规；声明随技能包经既有镜像机制分发，MUST NOT 手改镜像。
- **FR-027**: 委派链中每个运行时可达的合格单元（命令与技能身份各自）MUST 以自身 `(unit_id, run_id)` 经其编译 `## Wrap-up` 执行并登记自身的 Run Determination / Exec Quant / Feedback Record；调用者 MUST NOT 抑制被委派技能的 wrap-up、MUST NOT 代写其记录、MUST NOT 事后回填；被委派单元 MUST NOT 写父单元记录；复用 `shared/workflow/feedback-step.md` § Nesting rule 与 `templates/commands/review.md` 的四单元先例，不新增机制、存储或记录类型。
- **FR-028**: 委派链共享 run 身份而各单元 `unit_id` 不同；存在特性上下文时每个记账单元 MUST 传入 `--feature <requirement-key>` 并在已登记时传 `--feature-id <ID>`；feedback 去重 MUST 沿用引擎的 `(unit_id, run_id)` 键：重复返回 `duplicate: true` 且不产生第二条条目，MUST NOT 强行制造重复；同一技能在一次 run 内被多次委派时该键至多一条条目；`run-determination` 的 `simple-unit` 跳过与 `duplicate` 在记账核验中同样计入满足（既有 `stage-prompts.md` 规则）；缺源参数按引擎读数如实记录，MUST NOT 虚构数值。
- **FR-029**: Run Determination 与 Exec Quant MUST 按单元自身身份执行：`--complexity simple` 返回 `{"skipped": "simple-unit"}` 且不写判定记录；非 simple 的判定记录落既有 session store 并带 `run-determination` 标签，记录缺席按既有 owner 降级、不得伪造；Exec Quant 沿用既有 `command` / `skill` / `custom-unit` / `agent` 值域与既有 store，MUST NOT 新增测量或记录类型；Step 6 阈值提示仍由 `should_prompt` 与判定 routing bit 共同决定，组合规则不变；父单元 MUST NOT 把子单元记录求和或复制冒充自身记录。
- **FR-030**: 只读阶段（如 analyze）的 Wrap-up 记账例外 MUST 在委派链中继承：Run Determination / Exec Quant / Feedback Record 三步是获准的唯一写面，被委派单元 MUST 照常执行自己的三步；确无法写记账时，单元 MUST 在最后一行输出 `WRAPUP-DEFERRED: <原因>`（替代静默跳过），该行不是完成信号；既有 owner（驱动者 U4 或按同一规则具权的调用者）MUST 在放行/消费前补跑三步并写入指针，未补跑即判未完成，MUST NOT 以完成声称放行。
- **FR-031**: 其他框架后处理 MUST 保持单 owner 且不重复：`stateful: true` 的被委派技能若执行了写入点，其回传中的 STATE-SYNC 提示行 MUST 被调用者原样保留（不吞掉、不伪造）；probe 归因仍由既有 `unit_id → probe object` 解析，不新增 probe class；closeout / artifact commit 仍由产出制品的单元按 `shared/workflow/artifact-commit-step.md` 执行，不写第二份收据或第二条提交路径；observer/journal 不因委派新增第二 observer 或第二 journal；证据落既有路径并遵守调用者阶段测试预算；镜像只由 `scripts/python/sync-mirrors.py` 生成。
- **FR-032**: 复用-first 落点 MUST 是单一新 owner 加既有 owner 最小指针式接线：新建 [[STR-001]] 及其 `.specify/` 镜像作为技能委派概念唯一 owner；既有 owner（`superagent-definitions.md`、`subagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md`、`framework-map.md`、`skills.md` 及参考文档）只在边界必需处做最小修订（反嵌套边界句、framework-map 登记行、技能指南/参考文档指针、技能模板与接入面），MUST NOT 复述其闭集或规则；MUST NOT 引入第二套机制、存储、注册表、运行时、调度器、队列、新运行时依赖或未登记目录；框架源先行、镜像由 `sync-mirrors.py` 生成。
- **FR-033**: 确定性守卫与不回退 MUST 成立：新增 contract/unit 守卫覆盖定义与边界表、形态选择矩阵、输入/输出与失败传播、声明解析/校验/动态触发、链循环/深度/聚合、后处理记账与 `WRAPUP-DEFERRED`、接线面与镜像一致；守卫经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行；至少一次变异演练移除关键规则使具名守卫转红；既有技能/反馈/surface/stateful/引用语法守卫 MUST NOT 被削弱，全量套件相对冻结失败名基线零新增失败；FR-021 的最小 owner 修订同批同步守卫。
- **FR-034**: 范围闭合与非目标 MUST 可判定：本特性 MUST NOT 新增技能、新增 `/speckit.*` 命令、修改既有 spec 目录（133 及更早）、修改 `feedback-utils.py` / `run-determination.py` / `exec-quant.py` 的 schema 与取值域、改写既有 owner 的闭集与计量、或 push；只提交本特性产物且不提交/还原既有脏文件；范围闭合按 SC-010 的包含性声明判定。

### 相邻概念边界表（FR-004 的展开；逐行可判定，owner 指针为准）

| 场景 | 是否技能委派 | 可判定判据 | 既有 owner（指针） |
|------|--------------|------------|--------------------|
| 命令模板经 `## Skill Delegation` / `## Delegation` 调用技能 | 否（命令→技能委派） | 调用方是命令模板、技能是命令的可执行体；命令保留入口与 Wrap-up 生命周期 | `shared/definitions/surface-interface-definitions.md` § 7；`templates/commands/*.md` |
| superagent 派发 subagent 执行代理职责 | 否（角色边/派发） | 子执行体按 Agent Instance/Template 定义运行、不由某技能 `SKILL.md` 作为唯一任务权威 | `shared/definitions/superagent-definitions.md`；`shared/definitions/subagent-definitions.md` |
| `isolated-subagent` 形态调用目标技能 | 是 | 调用者是运行中技能；子执行体以目标技能 `SKILL.md` 为唯一有界任务权威；形成一条角色边 | 本 owner + `superagent-definitions.md` |
| `inline-session` 形态直接调用目标技能 | 是 | 调用者是运行中技能；同一 agent/session 同步执行目标技能 `SKILL.md`；无派发边；须具名封闭理由码 | 本 owner |
| `run-skills` 按名称/路径解析并执行技能 | 否（runner 执行；被它执行的目标技能内部若发生委派则另判） | 动作是解析位置阶梯与转述产出；自调用属 runner 递归 | `skills/internal/run-skills/SKILL.md`；`skill-reference-definitions.md` |
| 技能正文引用另一技能路径作为阅读材料 | 否（文档引用） | 仅引用路径获取规则/参考，不触发对方按自身 `SKILL.md` 执行 | 被引用技能 `SKILL.md` |
| 团队/代理席位派发（team seat / `run-agent`） | 否（团队或代理执行编排） | 派发对象是席位/代理执行；委派语义与声明规则不适用 | `agent-definitions.md`；`create-team`；`run-agent` |
| 同作者检测委派（fresh-context 只读子代理） | 否（检测委派门） | 目的是独立检测而非执行另一技能的 `SKILL.md` 工作流 | `shared/workflow/objective-analysis-gate.md` |
| 团队席位嵌套 SDD 运行 | 否（从属 SDD 执行路径） | 走六项入口校验、授权谓词与 handoff；有自身 line/状态脊 | `skills/external/sdd-loop-driver/references/nested-invocation.md` |
| 技能文档中指向其他技能/文档的普通指针 | 否（指针引用） | 仅路径/节锚指向，不构成调用 | 各 owner 文档 |

### 两形态等价面与差异面（FR-010 的展开；闭集归属 owner 文档）

| 维度 | [[STR-002]] | [[STR-003]] |
|------|-------------|-------------|
| 语义合同（定义/输入输出/失败/声明/后处理责任） | 相同 | 相同 |
| 上下文继承 | 独立上下文，仅收有界载荷 | 共享当前会话上下文与预算 |
| 权限与写范围 | 声明 workdir/写域；独立时用独立 worktree | 调用者会话作用域，不得越界写入 |
| 可见性 | 既有派发记录 / 产物三元组 | 会话内联活动 |
| 失败回传 | 既有 Termination 结算与 uplink | 直接返回，fail-closed，无结算边 |
| 记账身份 | 独立 `unit_id` + 共享 run 身份 | 同一链上的单元身份 + 共享 run 身份 |
| 并发 | 可作并发单元（N≥2 须合法进程承载） | 严格串行，永不计为并发承载 |
| 嵌套约束 | 角色边链受深度/循环与反嵌套约束 | 会话内链受深度/循环与写域约束 |

### 显式排除项（Out of Scope）

- 不重定义命令→技能委派（`templates/commands/*.md` 的 `## Skill Delegation` 与 `surface-interface-definitions.md` § 7 保持不变，仅作为相邻概念）。
- 不重写 superagent-subagent 角色模型、七字段、uplink、终止结算值集、角色深度或身份转变注入（owner 095/122；仅 FR-021 的最小反嵌套边界句修订）。
- 不改变团队/代理三层分类、席位策略、路由授权谓词、嵌套 SDD 调用授权与 line registry / worktree 机制（owner 019/027/060/074/095/058）。
- 不修改 `feedback-utils.py`、`run-determination.py`、`exec-quant.py` 的 schema、取值域、存储布局、阈值或去重键；不新增第二反馈存储或记录类型。
- 不新增技能、`/speckit.*` 命令、守护进程、调度器、队列、注册表、第二存储、第二载荷 schema、第二报告渲染器或运行时依赖。
- 不实现或虚构 `pre-action-structure-review-definitions.md:37` 提及的未落地 `delegation-reuse carrier`；不修改 131 的结构审视语义（A-09）。
- 不改写已有 spec 目录（133 及更早），不触碰主仓未提交改动，不提交或还原既有脏文件，不 push。
- 不改写 `stateful-skill-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md` 的既有闭集与语法；仅按指针引用。

### Key Entities *(include if requirement involves data)*

- **Skill Delegation（技能委派）**：一次执行中技能把有界职责交给另一技能并按契约取回结果的行为单元；属主为调用者技能，含形态（[[STR-002]] / [[STR-003]]）、输入载荷、回传结果与链归属（FR-003、FR-006、FR-011、FR-013、FR-016）。
- **Delegation Form（委派形态）**：封闭两值；决定上下文、可见性、权限、并发与回传通道差异，不改变语义合同（FR-006、FR-010）。
- **Inline Reason（内联理由码）**：封闭理由集 [[STR-004]] / [[STR-005]] / [[STR-006]] 之一，记录于调用者结果（FR-009）。
- **Delegation Chain（委派链）**：由父身份、子身份、深度位置（根=0，边上限 2）、链根、共享 run 身份、特性上下文组成的归属链；循环与深度超限被拒绝（FR-016、FR-017、FR-018）。
- **Delegation Declaration（委派声明）**：技能 `SKILL.md` 内 [[STR-010]] 小节，行 = 归一化目标技能引用 + 非空触发条件；缺席即不委派（FR-023、FR-024、FR-025）。
- **Delegation Return（委派回传）**：结构化结果、证据指针、异常行、并发三元组、返回身份、隔离形态的 harness 回执与结算证据（FR-013、FR-014）。
- **Delegated Unit Record Key（记账单元键）**：`(unit_id, run_id)` 加上特性归属字段；每单元自记、引擎按此去重（FR-027、FR-028、FR-029）。
- **Delegation Post-Processing Map（后处理归属映射）**：按单元/框架/根层的责任边界（记账、STATE-SYNC、probe、closeout、observer、evidence、mirror）；由 owner 文档指向既有 owner（FR-027、FR-031）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1.1 的用户委托原文及其语言为 canonical；`**Input**` 逐字承载（FR-001），FR/SC 是可判定解读而非替代；无静默丢弃，所有裁决在本文与 Clarifications 留痕。
- **A-02 类别判定（execution）**：交付物包含机器执行的规范载体（owner 文档/模板/技能声明面/确定性只读校验器/守卫测试），验收靠确定性与守卫输出判定（不是仅靠读者理解），按 `flow-class-definitions.md` § 判据判为 `execution`；`**Flow Type**` 写 `-`。
- **A-03 固定身份与候选绑定**：Feature ID `134`、slug `skill-delegation`、spec 目录 `.specify/specs/134-skill-delegation` 为派发固定身份；requirements 阶段按简报建立独立 Feature 134 行与详情（`Draft`），并记录候选 Feature 扫描事实（013/019/027/028/058/060/083/095/096/122/123/131 均不拥有本范围）；`/speckit.clarify` MUST 按 reuse-first 门复扫并裁定保留或改绑（若改绑，须同趟履行绑定义务且不倒退既有状态）。
- **A-04 形态取值与内联理由码**：形态闭集取 [[STR-002]] / [[STR-003]]；内联理由码闭集取 [[STR-004]] / [[STR-005]] / [[STR-006]]；「省事/更快/简单/成本」明确不作理由；三码是否在声明事实层另落机器值域由 plan 裁定（但 MUST 单一声明、不复述）。
- **A-05 深度上限**：委派链深度上限取 2 条委派边（链根执行 depth 0，允许 depth 1 与 depth 2），与既有 SDD permitted chain 深度 2 数值相同但语义正交；该上限写入 owner 文档且不得由技能或配置抬高；若 clarify/plan 发现既有合法链超过 2 边，须以实测记录并明示修订，不得静默放宽。
- **A-06 声明面形态**：技能内声明采用 `SKILL.md` 正文 `## Delegation Declaration`（[[STR-010]]）小节，每行「归一化目标技能引用 + 非空触发条件」；缺席或显式空小节=不委派。该小节是技能→技能委派的唯一声明面；命令模板的 `## Skill Delegation` 是命令→技能接线面，A-06 不改其格式。
- **A-07 后处理零新机制**：委派链后处理完全复用既有引擎与规则（`feedback-step.md` § Nesting rule / Run Determination、`run-determination.py` 的 `simple-unit` 与 `duplicate`、`feedback-utils.py` 的 `(unit_id, run_id)` 去重、`exec-quant.py` 的既有单元类型、stage-prompts 只读记账例外与 `WRAPUP-DEFERRED`）；不新增记录类型、store、账本或引擎分支；内联形态的被委派技能同样是独立记账单元（共享 run 身份、不同 `unit_id`）。
- **A-08 反嵌套最小修订**：`subagent-definitions.md` § Dispatch-Time Governance Obligation 的反嵌套句只做一处最小边界修订（单一声明目标技能作为隔离委派叶子的有界任务权威，区别于环境性技能加载与 driver/loop 引用），其余反嵌套、许可链、virtual 禁承载与 one run per member 条款逐字保留；driver 拓扑与 stage 三段骨架不变；该修订在同一个改动内同步守卫。
- **A-09 未落地的 delegation-reuse carrier**：`shared/definitions/pre-action-structure-review-definitions.md:37` 仅有一处文本提及、无声明/实现/测试；本规格不虚构、不依赖该载体，并将其列为已知缺口；是否由后续阶段（clarify 或独立线）形式化或修订该句，另行裁定并记录，不在本特性静默改写 131 owner 语义。
- **A-10 校验器载体**：确定性只读校验/审计的具体载体（扩展现有只读检查器或新增一个只读脚本）由 plan 依据复用-first 裁定；无论何者 MUST 零写盘、可 `--help/--version`（若为可执行脚本）、退出码 0/1/2、不新增注册表与存储、不成为第二真源。
- **A-11 既有技能回填**：既有技能中能判定的显式 skill-to-skill 执行引用（§ 现状锚点列出的 9 个技能及 `sdd-loop-driver` 委派两技能）MUST 在实现阶段完成声明回填；属于软 handoff/阅读引用的不强行记为委派；回填后静态未声明审计 error 数为 0，歧义项按实测逐条记录。
- **A-12 落点与文档接线**：新 owner 文档置于 `shared/definitions/`（框架源）并经 `sync-mirrors.py` 投影 `.specify/shared/definitions/`；`shared/definitions/framework-map.md` 增登记行；技能指南 `.specify/skills.md`（及源模板对应位置，如适用）与 `docs/reference/skills/` 增加指针；不新增常驻 instructions 节（避免触碰既有 H2/字节预算守卫），除非 clarify/plan 有证据表明必要并同步守卫。
- **A-13 测试与基线**：新增守卫经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行；实现阶段冻结失败名基线并证明 `comm -13` 为空；至少一次变异演练转红；守卫对技能 census / surface / stateful / feedback 等既有断言不削弱（本特性不新增技能，census 不变）。
- **A-14 提交与隔离纪律**：不 push；只提交本特性产物与阶段收尾记录；既有脏文件不提交不还原；临时探针只落 `<worktree>/.specify/.tmp/` 并在结束前清理；不写其他线 worktree/状态脊/运行时产物。
- **A-15 内联记账与命名**：内联形态下若被委派技能满足合格单元条件，它按自身 `unit_id` 与共享 `run_id` 记录自己的 Wrap-up；若触发 `simple-unit` 或运行时门（standalone）则按既有规则跳过/不写；只读阶段无法写账按 `WRAPUP-DEFERRED` 处理；父单元不重复记录子单元内容。
- **A-16 命令→技能现状保留**：既有命令模板（33 个）与 `## Skill Delegation` 接线的语义保持不变；命令→技能委派是否也需声明/形态化不在本特性范围（仅作为边界与记账单元先例引用），若 clarify 要求扩展须显式记录范围变化。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 技能委派 owner 文档与既有 owner 指针式接线（[[STR-001]] 及最小修订面） | in-scope | 本特性 | 不适用（仓内文档交付） | — | owner 成文定义/边界/形态/契约/声明/后处理归属；既有 owner 仅指针与最小边界修订，无第二定义点（SC-001、SC-007、SC-009） | FR-002, FR-003, FR-004, FR-005, FR-008, FR-010, FR-013, FR-014, FR-015, FR-021, FR-027, FR-031, FR-032 | EP-001, EP-002 |
| RS-002 | 技能内委派声明面与确定性只读校验/审计 | in-scope | 本特性 | 不适用（仓内声明面与只读校验交付） | — | 声明解析/封闭世界/动态触发/校验退出码与既有技能回填审计逐项成立（SC-004） | FR-023, FR-024, FR-025 | EP-001, EP-003 |
| RS-003 | 创作/改进/运行/派发接入面与镜像投影（模板、脚手架、create-skills、improve-skills、run-skills、run-agent、framework-map、文档指针） | in-scope | 本特性 | 不适用（仓内模板/技能/文档接线交付） | — | 各接入面按契约维护/尊重/校验声明；镜像由生成器产出且零漂移（SC-004、SC-007、SC-009） | FR-026, FR-032, FR-034 | EP-003, EP-004 |
| RS-004 | 既有 superagent-subagent 角色/结算、并发/写域与 feedback/run-determination/exec-quant 引擎（只消费，零 schema 改动） | signed-contract | 既有 owner（095 / 122 / 028 / 058 / 093 等） | 既有 owner 文档与引擎在位且本特性不改其 schema、值域或去重键（2026-12-21 实测） | `shared/definitions/superagent-definitions.md` | 角色边/结算/反馈/量化/去重行为按既有守卫零回归，委派链各单元记录按既有引擎产生（SC-003、SC-005、SC-006） | FR-005, FR-007, FR-016, FR-019, FR-027, FR-028, FR-029, FR-030 | EP-002 |
| RS-005 | CPython 与 pytest 运行器（守卫收集、执行与基线比较） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-21 实测）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增与既有相关守卫经唯一入口运行，失败名相对冻结基线零新增，变异演练转红（SC-008） | FR-033 | EP-005 |
| RS-006 | 镜像同步生成器（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位，`--check` rc 0（2026-12-21 实测） | `scripts/python/sync-mirrors.py` | 触达镜像 `--check` 零漂移且逐字节一致，不手改镜像（SC-007、SC-009） | FR-032, FR-033 | EP-004 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（`**Input**` 逐字文本义务）、FR-006（形态取值声明）、FR-009（内联理由码与约束）、FR-011（输入载荷构成规范）、FR-012（落点与临时目录纪律）、FR-017（循环拒绝规则）、FR-018（深度上限规则）、FR-020（写域声明规则）、FR-022（嵌套 SDD 边界）不消费新的运行时能力，分别由 SC-010、SC-002、SC-003、SC-005 承载。任何后续把其中之一接到新运行时能力上的变更，MUST 同时补一行 RS 并补该行 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 既有 61 个技能、33 个命令模板与相关 owner 文档在位，可据以定义边界、回填声明与接线 | § 现状锚点（18 external / 43 internal；33 命令模板；owner 文档行锚；2026-12-21 实测） | verified | — |
| EP-002 | 既有 superagent-subagent 角色/结算、反馈/判定/量化引擎与口径可只读消费且无须改 schema | § 现状锚点（`superagent-definitions.md` 269 行；`feedback-utils.py` 3152 行；`run-determination.py` 1830 行；`exec-quant.py` 1540 行；2026-12-21 实测） | verified | — |
| EP-003 | 技能模板/脚手架与 create-skills / improve-skills / run-skills / run-agent 及既有守卫可在不破坏既有断言的条件下扩展 | § 现状锚点（`templates/skills-template.md`、`scripts/bash/create-new-skill.sh`、skills 正文与 tests/contract 守卫在位；2026-12-21 实测） | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`skills/`、`templates/`、`scripts/` 等触达对子并可 `--check` / `--write` | § 现状锚点（`sync-mirrors.py --check` rc 0，`shared/ == .specify/shared/` 148 files byte-identical；2026-12-21 实测） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-006 | `pre-action-structure-review-definitions.md:37` 提及的 `delegation-reuse carrier` 未在仓内落地，本特性不依赖它 | § 现状锚点（全仓仅一处文本命中，无声明/实现/测试；2026-12-21 实测） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的既有特性，重点为 028 Feedback / 058 sdd-loop-driver / 095 Super Agent Role / 122 Super↔Sub Channel / 131 Pre-Action Structure Review 的依赖关系），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 定义与相邻边界可判定：[[STR-001]] 存在并含技能委派定义、责任主体、相邻概念边界表（命令→技能、角色边/派发、`run-skills`、文档引用、团队/代理席位、同作者检测、嵌套 SDD、普通指针各一行且判据可判定）与 superagent-subagent 关系说明；全仓不存在第二定义点或复述闭集；确定性守卫断言上述章节与边界行并可红跑（承载：FR-002、FR-003、FR-004、FR-005；证据指针：守卫测试输出与 owner 文档章节检索） **Path**: final
- **SC-002**: 两种形态与选择判据可判定：形态闭集恰为 [[STR-002]] 与 [[STR-003]]；有界任务 + 合法隔离承载一律选 [[STR-002]]；内联仅以 [[STR-004]] / [[STR-005]] / [[STR-006]] 之一成立且记录理由码；闭合集外理由、无理由或仅「省事/更快/简单/成本」的内联选择被拒绝；等价面与差异面矩阵逐项存在；选择矩阵夹具断言逐行通过（承载：FR-006、FR-007、FR-008、FR-009、FR-010；证据指针：守卫输出与夹具断言） **Path**: final
- **SC-003**: 输入/输出契约可判定：隔离形态输入载荷含 FR-011 所列必需语义字段且全部由既有信封字段组成（无第二载荷 schema）；缺任一必需字段阻断派发；回传含结果路径、证据指针、异常行、并发三元组、返回身份及隔离形态的 harness 回执与结算证据，缺项判不完整且不被消费/补填；失败与异常按快速失败与既有结算值传播、不新增取值；内联形态原样保留异常行与 STATE-SYNC 行且不伪造结算；夹具断言逐项通过（承载：FR-011、FR-012、FR-013、FR-014、FR-015；证据指针：守卫输出与夹具断言） **Path**: final
- **SC-004**: 声明与动态触发可判定：技能 `## Delegation Declaration`（[[STR-010]]）逐行可解析为目标引用 + 非空触发条件，缺席=不委派；未声明调用具名 [[STR-009]]；动态触发只调用条件成立的目标并记录已触发委派，未触发非缺陷；确定性只读校验对合法/未解析/重复/自身/祖先/禁用目标/空条件给出可区分结果与退出码 0/1/2 且零写盘；模板、脚手架、create-skills、improve-skills、run-skills、run-agent 接入面与 external/internal 两层及镜像分发均被守卫覆盖；既有技能回填后未声明审计 error 数为 0（承载：FR-023、FR-024、FR-025、FR-026；证据指针：校验器输出、夹具红绿与接入面守卫） **Path**: final
- **SC-005**: 递归与嵌套约束可判定：无环且深度 ≤2 条委派边的链通过并逐层携带父/子身份、深度、run 身份、特性上下文，聚合回传保留逐子项归属；自委派与祖先回环被拒并具名 [[STR-007]]；超过 2 条委派边被拒并具名 [[STR-008]] 且无抬高途径；委派不放大槽位/reserve/预算，N≥2 并发仅用合法进程承载、内联不计并发、写域相交由既有机制串行化或拒绝；反嵌套既有禁令与 nested-invocation 边界逐条保持，`subagent-definitions.md` 仅含最小边界修订；夹具断言逐项通过（承载：FR-016、FR-017、FR-018、FR-019、FR-020、FR-021、FR-022；证据指针：守卫输出、夹具断言与 owner 文档 diff） **Path**: final
- **SC-006**: 委派链后处理正确可判定：链上每个运行时可达合格单元以自身 `(unit_id, run_id)` 产生自己的 Run Determination、Exec Quant、Feedback Record，共享 run id、unit_id 互异，无双重记账、无漏记、无父代写/回填；同技能多次委派按去重键至多一条反馈且重复返回 `duplicate: true`；`simple-unit` 与 `duplicate` 计入满足；特性上下文随每条记录传递；只读阶段三步记账为唯一写面，无法写账输出 `WRAPUP-DEFERRED: <原因>` 并由既有 owner 放行前补跑；STATE-SYNC 行原样保留；probe/closeout/observer/evidence/mirror 无第二套；引擎读数与夹具断言逐项成立（承载：FR-027、FR-028、FR-029、FR-030、FR-031；证据指针：引擎输出、夹具记录与守卫断言） **Path**: final
- **SC-007**: 复用-first 与零第二机制可判定：恰有一个新概念 owner（[[STR-001]]）与既有 owner 的最小指针式修订（反嵌套边界句、framework-map 行、技能指南/参考文档指针、模板与接入面）；结构化搜索确认不存在第二套存储/注册表/运行时/调度器/队列/载荷 schema 或新运行时依赖，不存在未登记目录，镜像未手改且 `sync-mirrors.py --check` 零漂移（承载：FR-032、FR-034；证据指针：变更集扫描、目录/依赖清单与 `--check` 输出） **Path**: supporting
- **SC-008**: 守卫与不回归可判定：新增 contract/unit 守卫经唯一入口 `scripts/bash/run-tests.sh` 全绿；至少一次变异演练移除关键规则使至少一条具名守卫转红；既有技能/反馈/surface/stateful/引用语法等守卫未被削弱；全量套件相对冻结失败名基线 `comm -13` 为空；镜像与文档一致性检查通过（承载：FR-033；证据指针：测试输出、变异演练红跑记录与基线比较读数） **Path**: supporting
- **SC-009**: 文档与双身份一致可判定：owner 文档框架源与 `.specify/shared/` 镜像字节一致；`framework-map.md` 登记行可解析；技能指南与参考文档指针可定位；技能模板与脚手架登记可选声明；被修订的既有 owner 两树一致；文档一致性检查的 reader 面 pass；无新增常驻 instructions 节（除非显式裁定并同步守卫）（承载：FR-026、FR-032；证据指针：镜像比对、指针检索与文档检查输出） **Path**: supporting
- **SC-010**: 委托保真与范围闭合可判定：① `**Input**` 行逐字符包含派发简报 §1.1 原文（含原语言、标点、双空格与引号）；② 范围闭合为包含性声明（五要件见 `.specify/shared/guidelines/closed-set-claims.md`）：基线参照物 = feature base 提交 `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`；比较单元 = 仓库根相对路径变更集（`git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6..HEAD` ∪ `git ls-files --others --exclude-standard`），逐路径归类；允许差异集 = `plan.md` § Expected Artifact Set 的具名成员 ∪ 本规格子树证据类（`.specify/specs/134-skill-delegation/` 下的 `test-evidence/`、`notes/`、`checklists/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt` 与 `requirements.md`）∪ 本阶段注册载体（`.specify/features/134-skill-delegation.md`、`.specify/features.md` 134 行）∪ 阶段 wrap-up 记录类（session / feedback / exec-quant / retention closeout 的本线新文件）；允许差异集之外的变更路径数 MUST 为 0；允许集之内 MUST 满足不变量：无新增技能或命令、无第二机制/存储/注册表/运行时/调度器/队列、引擎 schema/值域未改、镜像未手改、无 push、未提交/还原既有脏文件；③ 推翻/失败条件：任一原文子串比对失败、变更集出现允许差异集之外的路径、或任一结构化扫描命中禁止项即失败；④ 可复算命令：`git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6..HEAD` 并入 `git ls-files --others --exclude-standard` 后按上列集合逐路径归类（违规数 0）（承载：FR-001、FR-034；证据指针：`test-evidence/verbatim-check.txt`、变更集归类与扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: owner 文档章节/表格定位（确定性 grep/结构检查；守卫输出）；既有 owner 第二定义点检索结果。
- **SC-002 Source**: 形态选择矩阵夹具（各理由码、非法理由、无理由、默认隔离）的断言输出。
- **SC-003 Source**: 输入载荷缺字段与回传缺项夹具、失败/异常传播断言、内联保留行断言输出。
- **SC-004 Source**: 声明解析/校验夹具的退出码与 finding 输出；既有技能未声明审计输出；接入面与镜像守卫输出。
- **SC-005 Source**: 链/环/自委派/深度/预算/写域/反嵌套夹具断言输出；`subagent-definitions.md` 最小修订 diff。
- **SC-006 Source**: `session/`、`feedback/`、`exec-quant/` 记录清单与 `(unit_id, run_id)` 去重读数；`WRAPUP-DEFERRED` 与只读阶段夹具输出；STATE-SYNC 保留断言。
- **SC-007 Source**: 变更集路径归类、结构化搜索、目录/依赖清单与 `sync-mirrors.py --check` 输出。
- **SC-008 Source**: 唯一入口 `scripts/bash/run-tests.sh` 的守卫输出、变异演练红跑记录、冻结失败名基线 `comm -13` 读数。
- **SC-009 Source**: 框架源/镜像 `cmp` 与 `--check`、`framework-map.md` 与文档指针检索、文档一致性检查输出。
- **SC-010 Source**: 委托原文逐字符比对输出（`test-evidence/verbatim-check.txt`）、相对 feature base 的变更集归类读数与结构化扫描输出。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | "shared/definitions/skill-delegation-definitions.md" | FR-002, FR-032 |
| `STR-002` | "isolated-subagent" | FR-006, FR-007 |
| `STR-003` | "inline-session" | FR-006, FR-009 |
| `STR-004` | "session-bound-context" | FR-009 |
| `STR-005` | "no-isolated-carrier" | FR-009 |
| `STR-006` | "interactive-continuity" | FR-009 |
| `STR-007` | "delegation-cycle" | FR-017 |
| `STR-008` | "delegation-depth-exceeded" | FR-018 |
| `STR-009` | "undeclared-delegation-target" | FR-023 |
| `STR-010` | "## Delegation Declaration" | FR-023, FR-026 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析。

## Open Questions

- **Q-01** Feature 绑定与载体：本规格保留独立 Feature 134 行（新特性），还是按 reuse-first 门改绑既有 Feature 的演化规格？ **Disposition**: `deferred` — owner: `/speckit.clarify`; timing: clarify 阶段按 `feature-integration.md` § Feature Binding Rules 复扫并裁定（参见 A-03）。
- **Q-02** 确定性只读校验器与声明行文法的最终载体（扩展现有检查器或新增只读脚本；声明行具体标点）？ **Disposition**: `deferred` — owner: `/speckit.plan`; timing: plan 阶段按复用-first 与既有脚本接口契约裁定（参见 A-06、A-10）。
- **Q-03** 既有 9 个技能与 `sdd-loop-driver` 的跨技能引用中哪些属实例委派、哪些属阅读/软 handoff 引用，以及是否有既有合法链超过深度 2 条边？ **Disposition**: `deferred` — owner: `/speckit.plan`（实现前实测并回写声明回填清单；若超限则显式修订 A-05 而非静默放宽）; timing: clarify/plan 阶段。
- **Q-04** `pre-action-structure-review-definitions.md:37` 的未落地 `delegation-reuse carrier` 是否在后续阶段形式化、修订该句或另立缺口？ **Disposition**: `deferred` — owner: `/speckit.clarify`; timing: clarify 阶段裁定并记录（参见 A-09）。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（文件拆分、语法细节、脚本实现、契约文件）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：调用者技能（发起委派、组装输入、消费与聚合回传、完成自身 Wrap-up，FR-003、FR-011、FR-016）；被委派技能（按自身 `SKILL.md` 执行、返回结构化结果与自身 Wrap-up，FR-003、FR-013、FR-027）；根执行者（唯一用户可见输出撰写者，FR-003）；隔离派发承载（fork / subprocess 与既有 superagent-subagent 协议，FR-005、FR-007、FR-021）；脚本与引擎（技能引用归一化、确定性只读校验、feedback / run-determination / exec-quant 既有引擎，FR-025、FR-027、FR-029）。
- **组件与边界**：概念 owner 文档 [[STR-001]]（术语、边界表、形态矩阵、契约边界、声明语义、后处理归属；FR-002…FR-010、FR-023、FR-027）；技能内 `## Delegation Declaration` 声明面（FR-023、FR-024）；确定性只读校验/审计器（FR-025）；模板/脚手架/技能接入面（FR-026、FR-032）；既有 owner 的最小指针/边界修订（FR-021、FR-032）。读边界：技能定义与既有 owner 文档；写边界：本特性交付文档/模板/技能接入面/只读校验器与守卫测试，运行时记账只经既有引擎写入既有 store（FR-012、FR-027…FR-031、FR-032）。
- **数据流（requirement-level）**：调用者技能在声明条件成立时决定委派 → 形态选择（默认隔离，内联需封闭理由）→ 组装既有信封输入载荷 → 隔离形态经既有派发承载形成角色边并由被委派技能执行 / 内联形态在同会话按目标 `SKILL.md` 执行 → 被委派技能返回结构化结果、证据、异常行、并发三元组与身份（隔离另含 harness 回执与结算证据）→ 调用者核验完整性并逐层聚合回传 → 各合格单元各自完成既有 Wrap-up 记账（FR-008、FR-011、FR-013、FR-016、FR-024、FR-027）。
- **约束（Constraints）**：不新增第二套载荷/存储/注册表/运行时/调度器/队列/依赖（FR-012、FR-032、FR-034）；反嵌套、SDD 许可链、workdir harness 与宿主 in-process 禁令保持（FR-021、FR-022）；深度与循环有界（FR-017、FR-018），槽位与预算不放大（FR-019）；写域冲突由既有机制串行化或拒绝（FR-020）；后处理复用既有 owner 且不双重/漏记（FR-027…FR-031）；框架源与镜像双身份一致（FR-032）；不换行/不静默丢弃委托原文（FR-001）。

## Clarifications

<!-- 
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->







