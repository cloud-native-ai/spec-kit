# Specification Quality Checklist: Gitignore Discipline（忽略纪律）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-14
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 交付物是规则正文、指针接线与确定性守卫；clarify 将确定的载体路径（owner 页 / 门控脚本 / 守卫模块）作为接口契约点名，架构性引用只指向仓内既有机制（`run-tests.sh` / git CLI / `sync-mirrors.py` / `specify init`），不引入新实现栈或服务
- [x] Focused on user value and business needs — 核心价值：尊重项目 `.gitignore` 及其 pattern，从规则源头杜绝 agent 生成未忽略临时文件并被误提交
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带解释或指针（OSOT / 意图交付物 / 暂存门控）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Shared Strings、Clarifications

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-023 每条带「可复算判据」；SC-001…SC-010 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-009 按五要件书写：基线参照物 = feature base 提交 `aaccec31d`；比较单元 = plan 声明的产物类；允许差异集由被编辑源 + 依赖映射派生（或被钉住的 drift guard 固定）；允许集之外逐字节一致 + 允许集之内结构不变量；无未定义聚合词
- [x] Success criteria are measurable — 每条 SC 给出判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria are technology-agnostic (no implementation details) — 判据对象是路径集合、忽略查询 verdict、文件/节结构与集合差，不含语言/框架选型（既有机制仅作为测量载体被点名）
- [x] All acceptance scenarios are defined — 6 个用户故事共 26 条 Given/When/Then，逐条承载 FR / SC
- [x] Edge cases are identified — 14 条边界情形（多 ignore 层与否定模式、非候选不阻断、缺 `.gitignore`、非 git、已跟踪文件、宽 pattern 误伤记录、原子写残留、构建产物、仓外路径、既有宽暂存引用、特殊字符路径、worktree、既有脏文件、强制添加滥用）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-021 + SC-009
- [x] Dependencies and assumptions identified — A-01…A-14；RS-001…RS-010；EP-001…EP-006；Inherited Blockers 指向 plan 侧

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 宪法原则（US1）、instructions 完整流程（US2）、机械守卫（US3）、OSOT 边界（US4）、例外封闭集（US5）、分发与自托管（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] No implementation details leak into specification — 无新服务/新机制；规则正文与守卫的结构要求是验收对象本身；载体路径与接口形态由 clarify 裁定（FR-002 / FR-010 / FR-013 / FR-014 / FR-015），具体旗标拼写与实现细节归 plan

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 357 lines, 33 definition rows, 2 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（派发断点前的 `owner-unavailable` 随 requirements.md 落盘解除）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error；advisory 均为 feature detail、owner 页、守卫模块等未落盘路径的预期 missing-path。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`；现状读数见 `../test-evidence/measurements-2026-12-14.txt`。
- clarify 已运行（2026-12-14，Mode A 无人值守自裁，无提问）：6 项裁决（宪法原则形态/编号与双落地计数；owner 页落点与边界；门控接口与 `artifact-commit-step` 衔接；例外精化与 `git add -f` 授权记录；守卫落点与红/绿最小集；A-10 复扫保留绑定 125）回写 FR-002 / FR-005 / FR-008 / FR-010 / FR-011 / FR-013 / FR-014 / FR-015、Edge Cases 与 Assumptions A-02/A-03/A-04/A-05/A-07/A-08/A-09/A-10，并追加 `## Clarifications` 会话（Q 5 → 11，append-only）；FR / SC 计数不变（23 / 10）；裁决后门读数见 `../test-evidence/clarify-gates.txt`（validator `status ok`，368 行 / 33 definition rows，doc-order pass；pre-analyze `decision=pass` 0 error / 24 预期 missing-path advisory；overlap `clear`）。
