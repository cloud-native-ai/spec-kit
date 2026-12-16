# Specification Quality Checklist: Docs Evidence Gate（文档证据门禁）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-16
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 交付物是两个既有确定性引擎（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`）、门禁 owner 文档（`shared/workflow/expression-gates.md`）与守卫；规格以缺陷现象、规则归属与可复算判据表述，旗标拼写/基线文件名/pointer-only diff 判据细节明示下放 clarify/plan（A-11），不引入新实现栈或服务
- [x] Focused on user value and business needs — 核心价值：evidence 面判定不再误判/降级、pointer-only 编辑不触发批量重盖、validate 既有违规不重复阻断、gate-then-commit 可跑通
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带中文解释或指针（注解行、行内代码 span、as-of 基线、pointer-only commit、豁免清单/基线、gate-then-commit）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-020 每条带「可复算判据」；SC-001…SC-010 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `3152eaa21`；比较单元 = plan 声明的产物类；允许差异集 = `plan.md` § Expected Artifact Set 具名成员（由被编辑源 + 依赖映射派生或被守卫钉住）∪ 本特性规格子树证据类；允许集之外逐字节一致 + 允许集之内结构不变量；无未定义聚合词
- [x] Success criteria are measurable — 每条 SC 给出判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria are technology-agnostic (no implementation details) — 判据对象是 face 状态、finding 规则名、退出码、JSON 分类字段、提交序列读数、定义点计数与集合差（既有引擎/脚本仅作为测量载体被点名）
- [x] All acceptance scenarios are defined — 6 个用户故事共 21 条 Given/When/Then，逐条承载 FR / SC
- [x] Edge cases are identified — 14 条边界情形（行内代码形态、注记字段内行内代码、半角冒号、untracked 多种无历史情形、无提交仓库、非 git、pointer-only 边界、特殊字符路径、基线身份漂移、基线缺失/畸形、生命周期、跨日、失败侧、CLI `--`）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-015 + FR-019 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-16；RS-001…RS-008；EP-001…EP-006；Inherited Blockers 指向 plan 侧

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 行内代码标记判定（US1）、untracked 读数（US2）、pointer-only 基线（US3）、validate 豁免/基线（US4）、owner 接线与 gate-then-commit（US5）、双身份与接口兼容（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] No implementation details leak into specification — 无新服务/新机制/新命令；规则句与判据的结构要求是验收对象本身；具体旗标/文件名/判定细节归 clarify/plan（A-11）

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 342 lines, 30 definition rows, 0 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（落盘前 `owner-unavailable` 降级读数见 `../test-evidence/flow-class-lookup-before.txt`）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error / 0 advisory（`fr: 20, sc: 10`）。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`，stage_base=c1a77f060）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（两条 backlog 原文均逐字符命中 `**Input**` 载荷）；现状读数与缺陷探针见 `../test-evidence/measurements-2026-12-16.txt`。
- 特性绑定：requirements 阶段按固定身份注册 Feature 129（`Draft`），候选 037/069/077/124/125 复核不改绑；绑定待 clarify 按 reuse-first 门复扫（A-08）。
