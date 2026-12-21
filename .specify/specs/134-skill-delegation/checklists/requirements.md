# Specification Quality Checklist: Skill Delegation（技能委派）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-21
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外) — 本线声明为 `execution`（`**Flow Class**: execution` / `**Flow Type**: -`），FR/SC 只在机器可观测验收面点名既有载体（owner 路径、声明小节、校验器退出码、既有引擎读数），不规定内部数据结构、模块布局或脚本实现（归 plan）
- [x] Focused on user value and business needs — 核心价值：为技能之间的委派给出单一语义定义、两种可判定选择判据的形态、统一且复用既有信封的输入/输出契约、递归嵌套防护、技能内声明与动态触发、以及委派链中框架后处理的正确归属
- [x] Written for non-technical stakeholders — 按全局基准读者写作；关键术语（skill-to-skill 委派、`isolated-subagent`/`inline-session`、声明小节、记账单元、`WRAPUP-DEFERRED`）均在首次出现处给中文解释或 owner 指针
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、边界表、等价差异表、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources、Shared Strings、Open Questions、Architecture、Clarifications 骨架

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-16 裁决，非阻塞疑问记入 `## Open Questions`（Q-01…Q-04 均 `deferred` 并具名 owner/timing）
- [x] Requirements are testable and unambiguous — FR-001…FR-034 每条带 MUST 规范判据并指向承载 SC；SC-001…SC-010 均可判定；形态取值、内联理由码、拒绝码与声明小节以 Shared Strings 单一声明
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`；比较单元 = 仓库根相对路径变更集（`git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6..HEAD` ∪ `git ls-files --others --exclude-standard`）逐路径归类；允许差异集 = `plan.md` § Expected Artifact Set 具名成员 ∪ 本规格子树证据类 ∪ 本阶段注册载体 ∪ 阶段 wrap-up 记录类；允许集之外变更路径数为 0 + 允许集内不变量；含推翻/失败条件与可复算命令
- [x] Success criteria are measurable — SC-001…SC-010 每条给出可判定结果与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 均为可测结果（章节/表格定位、夹具断言、退出码、记录键、镜像 `--check`、变更集归类），技术载体只在验收面出现
- [x] All acceptance scenarios are defined — 7 个用户故事共 28 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 22 条边界情形（自委派/回环/超深度、未声明/不可解析/重复/自身/禁用目标、空条件、内联非法理由、内联并发、宿主 in-process 并发、缺七字段/三件套/四注入/决策块、回传缺项、异常与退出码矛盾、同技能多次委派去重、`simple-unit`、只读阶段正常/无法写账、STATE-SYNC、standalone、写域相交、父子记账误归并、命令→技能与技能→技能混用、未落地 delegation-reuse carrier、Shared Strings 引用）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-034 + SC-007 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-16（A-03 候选绑定、A-05 深度上限、A-09 未落地载体、A-11 回填、A-13 测试基线）；RS-001…RS-006；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01…Q-04 均 `deferred` 且具名 owner 与 timing（分别归 `/speckit.clarify` 与 `/speckit.plan`）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 每段标注 FR 编号或显式约束（A-06、A-07、A-09），不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有 MUST 判据并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 语义与边界（US1）、两形态与选择（US2）、输入/输出（US3）、声明与动态触发（US4）、递归嵌套（US5）、后处理归属（US6）、落点/守卫/闭合（US7）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；校验器/脚本实现与声明行具体标点留给 plan（Q-02、A-10）

## Notes

- Deterministic checker run（requirements 阶段，verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 442 lines, 44 definition rows, 10 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（写声明后，`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0；写声明前为 `declaration-malformed` rc 1（模板占位，见 `../test-evidence/flow-class-lookup-before.txt`）；requirements 派发四元组为 `execution / default / owner-unavailable` 降级形态。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，`errors=0` / `advisories=0`，`fr: 34, sc: 10`。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（brief §1.1 原文逐字符命中 `**Input**` 载荷）。
- 现状读数与实测锚点见 `../test-evidence/measurements-2026-12-21.txt`；候选绑定扫描见 `../test-evidence/candidate-binding.txt`。
- 测试预算：本阶段为文档型阶段（无代码/测试路径变更），E3 行 `status=not-run-docs-only`（`../test-evidence/requirements.jsonl`，stage_base=`8dd79206e5d987b89496f2b2e22330daf2b7f5a6`）。
- 固定身份与已知摩擦：`create-new-requirements.sh` 未运行（branch 已预建、spec 目录手工 scaffold）；本线以 `134-skill-delegation` 就地填写。
