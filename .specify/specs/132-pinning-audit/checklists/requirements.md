# Specification Quality Checklist: Pinning Audit（钉住审计）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-18
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `execution`-class criteria may name acceptance-surface technical carriers (engine path, fact slugs, exit codes, CLI options) and still state a measurable result (owner: `.specify/shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception (类作用域例外)) — 交付物是只读审计引擎、四份声明事实、120 owner 文档与命令模板接线；判据以退出码、JSON 载荷、finding 集合、镜像 `--check` 与产物清单表述
- [x] Focused on user value and business needs — 核心价值：钉住声明有可复算的确定性审计读数，补全 Feature 120 的交付面观测，并与 prompt-adherence 运行时读数分离
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带解释或指针（钉住声明、声明形态、locator、强调组、两传感器边界）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Shared Strings、Clarifications

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-020 每条带「可复算判据」；SC-001…SC-010 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-009 按五要件书写：基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = plan 声明的产物类；允许差异集 = `plan.md` § Expected Artifact Set 具名成员（由被编辑源与依赖映射派生或被守卫钉住）∪ 本特性规格子树证据类；允许集之外逐字节一致 + 允许集之内结构不变量；无未定义聚合词
- [x] Success criteria are measurable — 每条 SC 给出判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result — 判据对象是退出码、JSON 载荷键、finding 标签集合、事实读取、镜像 / 副本 `--check` 读数与产物清单；既有引擎 / 脚本仅作为测量载体被点名
- [x] All acceptance scenarios are defined — 6 个用户故事共 21 条 Given/When/Then，逐条承载 FR / SC
- [x] Edge cases are identified — 15 条边界情形（未闭合声明块、围栏内标记、块内行违规、键间约束、声明邻近性、locator 形态、不可读载体、主题身份与强调组、第二 owner、双内联冲突、预算委派边界、`--workspace-root` 与 `--`、事实失配 / 缺失、重复运行确定性、缺席语义）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-002 + FR-014 + SC-009
- [x] Dependencies and assumptions identified — A-01…A-16；RS-001…RS-012；EP-001…EP-007；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — 无 Open Questions 节（无阻塞且无待记项）；阻塞性歧义均以缺省裁决记录于 § Assumptions / § Clarifications
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — 无独立 Architecture 节；需求级上下文（现状锚点 / 既有约束）逐条带来源指针与 FR / SC 承载，详细设计留 plan

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 只读引擎（US1）、四份事实（US2）、owner 语义与边界（US3）、接线分发（US4）、守卫不回退（US5）、委托与阶段证据（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications — 本线为 `execution` 类；无新服务 / 新机制 / 新命令；技术载体仅限验收面（引擎路径、事实 slug、退出码、CLI 选项、既有 helper）；具体插入位置与实现细节留 plan / clarify

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 362 lines, 30 definition rows, 8 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error / 0 advisory（`fr: 20, sc: 10`）。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`，stage_base=`3ee961a171565325fbab611b25f612746aa9c0ed`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`；实测读数见 `../test-evidence/measurements-2026-12-18.txt`。
- 本阶段已注册未绑定的 Feature 132 行与详情（Draft）；`Related Feature` 保持 `Need clarification`，候选为既有 Feature 120 pinning-methodology，绑定留 clarify 解析（A-03）。
- 已知摩擦：按固定身份纪律不运行 `scripts/bash/create-new-requirements.sh`（驱动已预建分支 / worktree / spec scaffold），记录于 `../test-evidence/flow-class-lookup.txt` 旁注与提交说明（A-14）。
