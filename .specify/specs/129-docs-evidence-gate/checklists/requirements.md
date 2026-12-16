# Specification Quality Checklist: Docs Evidence Gate（文档证据门禁）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-16
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 交付物是两个既有确定性引擎（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`）、门禁 owner 文档（`shared/workflow/expression-gates.md`）与守卫；规格以缺陷现象、规则归属与可复算判据表述，旗标拼写/基线文件名/pointer-only diff 判据细节已在 clarify 阶段裁定并写入 § Clarifications（Q1–Q7；A-11），不引入新实现栈或服务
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
- [x] No implementation details leak into specification — 无新服务/新机制/新命令；规则句与判据的结构要求是验收对象本身；具体旗标/文件名/判定细节已在 clarify 阶段裁定（§ Clarifications Session 2026-12-16，Q1–Q7；A-11）

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 342 lines, 30 definition rows, 0 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（落盘前 `owner-unavailable` 降级读数见 `../test-evidence/flow-class-lookup-before.txt`）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error / 0 advisory（`fr: 20, sc: 10`）。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`，stage_base=c1a77f060）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（两条 backlog 原文均逐字符命中 `**Input**` 载荷）；现状读数与缺陷探针见 `../test-evidence/measurements-2026-12-16.txt`。
- 特性绑定：requirements 阶段按固定身份注册 Feature 129（`Draft`）；clarify 阶段按 reuse-first 门复扫候选 037/069/077/124/125（Implemented ×2 / Ready for Review ×3）无范围重叠 → 维持绑定 129、不改绑（Q6，A-08）。
- **Clarify 阶段（2026-12-16，Mode A 无人值守自裁，无用户提问）**：追加 7 条 `- Q: … → A: …` 裁决行（append-only：0 → 7）并回写 FR-004/FR-005/FR-006/FR-007/FR-009/FR-010/FR-011/FR-012/FR-013/FR-014、Edge Cases（无提交仓库 / pointer-only 边界 / 身份漂移 / 缺失与畸形 / 生命周期）、Assumptions A-02…A-06 / A-08 / A-11 / A-15 与 Related Feature（复扫维持绑定 129）；定义数保持 20 FR / 10 SC（30 definition rows），清单计数与边界情形数（14）未变。
- Clarify 门读数（verbatim 记录于 `../test-evidence/clarify-gates.txt`）：`validate-requirements.py` status ok（0 error / 0 warning；352 lines / 30 definition rows / 0 shared strings，doc-order pass）；`pre-analyze-check --stage requirements` decision=pass（0 error / 5 预期 missing-path advisory——requirements.md ×4 + checklists/requirements.md ×1，均为 `docs/.speckit/validate-baseline.json` 消费项目运行时数据文件路径，不作为本仓交付物）；`overlap-check` decision=clear；E3 `not-run-docs-only`（`../test-evidence/clarify.jsonl`，stage_base=8c1b096a9）。
- Clarify 事实读数见 `../test-evidence/clarify-facts.txt`（引擎锚点、测试钉值复核、候选 Feature 复扫、same-author gate 判定）。
