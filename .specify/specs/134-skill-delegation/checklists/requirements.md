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

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-16 裁决，非阻塞疑问记入 `## Open Questions`（Q-01/Q-03/Q-04 已由 clarify 2026-12-21 裁定为 `resolved`；Q-02 仍 `deferred` 归 plan，声明行文法/finding 码/无自动误报边界已在 clarify 钉死）；`## Clarifications` Session 2026-12-21 追加 11 条裁决
- [x] Requirements are testable and unambiguous — FR-001…FR-034 每条带 MUST 规范判据并指向承载 SC；SC-001…SC-010 均可判定；形态取值、内联理由码、拒绝/校验 finding 码（`STR-011`…`STR-015`）与声明小节以 Shared Strings 单一声明；声明行文法、软交接/runner 回退边界与无自动误报边界已钉死
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`；比较单元 = 仓库根相对路径变更集（`git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6` ∪ `git ls-files --others --exclude-standard`，纳入工作树改动）逐路径归类；允许差异集（单一公式）= Expected Artifact Set 具名成员（已提交快照 `test-evidence/eas-snapshot-896b3f05d.txt` 固定 69 成员，注册载体已由 EAS lifecycle-target 承载）∪ 规格子树证据类 ∪ 阶段 wrap-up 记录类（显式阶段枚举）；允许集之外变更路径数为 0 + 允许集内不变量（dirty-file 基线 `test-evidence/dirty-file-baseline.txt`、无 push）；含推翻/失败条件与可复算命令（repair-r1 后表述）
- [x] Success criteria are measurable — SC-001…SC-010 每条给出可判定结果与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 均为可测结果（章节/表格定位、夹具断言、退出码、记录键、镜像 `--check`、变更集归类），技术载体只在验收面出现
- [x] All acceptance scenarios are defined — 7 个用户故事共 28 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 25 条边界情形（自委派/回环/超深度、未声明/不可解析/重复/自身/禁用目标、空条件、不合规声明行、内联非法理由、内联并发、宿主 in-process 并发、缺七字段/三件套/四注入/决策块、回传缺项、异常与退出码矛盾、同技能多次委派去重、`simple-unit`、只读阶段正常/无法写账、STATE-SYNC、standalone、写域相交、父子记账误归并、命令→技能与技能→技能混用、软交接/runner 回退被误判为委派、调用 `run-agent` 技能 vs agent 派发动作、未落地 delegation-reuse carrier、Shared Strings 引用、委托原文比对窗口与持久化参照）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-034 + SC-007 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-16（A-03 候选绑定已复扫、A-04 闭集确认、A-05 深度实测维持、A-06 文法钉死、A-07 后处理确认、A-08 additive 修订边界、A-09 缺口裁定、A-10 finding 集、A-11 回填清单修正为 8 技能 / 11 边、A-12 落点含最小 fact、A-15 内联身份、A-16 范围保留）；RS-001…RS-006；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01/Q-03/Q-04 `resolved`（2026-12-21 clarify），Q-02 `deferred`（owner `/speckit.plan`，文法/finding 码/无自动误报边界已钉）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 每段标注 FR 编号或显式约束（A-06、A-07、A-09），不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有 MUST 判据并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 语义与边界（US1）、两形态与选择（US2）、输入/输出（US3）、声明与动态触发（US4）、递归嵌套（US5）、后处理归属（US6）、落点/守卫/闭合（US7）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；校验器/脚本实现与声明行具体标点留给 plan（Q-02、A-10）

## Notes

- Deterministic checker run（clarify 2026-12-21 复跑，verbatim 记录于 `../test-evidence/clarify-gates.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 464 lines, 44 definition rows, 15 shared strings`；`0 error(s), 0 warning(s)`，rc 0（requirements 阶段读数为 442 行 / 44 definition rows / 10 shared strings，见 `../test-evidence/requirements-validator.txt`）。
- Pre-analyze gate（clarify 复跑，`../test-evidence/clarify-gates.txt`）：`decision=pass`，`errors=0` / `advisories=9`（均为计划交付但尚未落地路径的 `missing-path` 提示：`shared/definitions/skill-delegation-definitions.md`、`shared/declarations/facts/skill-delegation.yaml` 及占位符路径示例，覆盖 requirements.md 与 checklists/requirements.md），`fr: 34, sc: 10`；overlap-check `decision=clear checked=1 overlaps=0`（rc 0）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（brief §1.1 原文逐字符命中 `**Input**`，clarify 未改动 `**Input**` 行）。
- 现状读数与实测锚点见 `../test-evidence/measurements-2026-12-21.txt`；候选绑定扫描见 `../test-evidence/candidate-binding.txt`；clarify 复扫见 `../test-evidence/clarify-binding-rescan.txt`（Q-01/Q-04）；跨技能引用分类与深度审计见 `../test-evidence/clarify-cross-skill-audit.txt`（Q-03/A-05/A-11）。
- 测试预算：本阶段为文档型阶段（无代码/测试路径变更），E3 行 `status=not-run-docs-only`（`../test-evidence/clarify.jsonl`，stage_base=`32724fe5f`）。
- 固定身份与已知摩擦：`create-new-requirements.sh` 未运行（branch 已预建、spec 目录手工 scaffold）；本线以 `134-skill-delegation` 就地填写；clarify Mode A（`plan.md` 不存在）只写回 requirements.md / checklists / test-evidence 与特性详情、134 行 Last Updated。
