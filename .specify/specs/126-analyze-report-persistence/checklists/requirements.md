# Specification Quality Checklist: Analyze Report Persistence（分析报告持久化）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-16
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 需求聚焦可判定的持久化契约、ID/disposition/digest 行为与只读边界；clarify 已定稿路径拼写、owner 落点与检查器接口并作为可判定契约保留（FR-002/003/012/014/021；A-02、A-03、A-06、A-09），其余设计与实现细节归 plan；既有机制仅作为接口事实源被点名（`account-clause-coverage.py` argparse、`sync-mirrors.py`、`regen-command-copies.py`、`specify init`、`run-tests.sh`）
- [x] Focused on user value and business needs — 核心价值：analyze 报告/ledger 一等持久化、稳定 finding ID 跨轮次一致、finding→locus+after-text digest 可复算核对
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带解释或指针（ledger / disposition / locus / digest / owner / OSOT）
- [x] All mandatory sections completed — Related Feature / Overview / 特性切片 / 既有约束 / 现状锚点 / 边界 / User Scenarios & Testing / Requirements / Key Entities / Assumptions / Runtime Stack & Dependency Ownership / Execution Premises / Inherited Blockers / Success Criteria / Clarifications 齐备

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-023 每条带「可复算判据」；SC-001…SC-010 均给出判据与证据指针
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-009 按五要件书写：基线参照物 = feature base 提交 `3152eaa21`；比较单元 = 本特性允许产物类；允许差异集由本特性声明与生成投影派生；补集断言 + 结构不变量；无未定义聚合词
- [x] Success criteria are measurable — 每条 SC 给出判据与 `### Measurement Sources & Collection Methods` 逐条对应
- [x] Success criteria are technology-agnostic (no implementation details) — 判据对象是路径存在性、JSONL 解析、集合差、三态判定、计数 = 1 与文案定位；既有载体仅作为测量/接口事实源被点名
- [x] All acceptance scenarios are defined — 7 个用户故事覆盖持久化载体 / ID-disposition-跨轮次 / digest / OSOT / `--spec` 修复 / 分发与 driver 接线 / 边界裁定，逐条承载 FR 与 SC
- [x] Edge cases are identified — 无历史 ledger、并发 analyze 波、ID 冲突、误报 rejected 保留、行号漂移、零 finding 与未运行区分、只读证明与写盘时序、写面越界、旧文档表述冲突、`--spec` 守卫兼容、下游层级、持久化文件提交约定
- [x] Scope is clearly bounded — 显式排除项 + FR-004、FR-015、FR-022 + SC-009
- [x] Dependencies and assumptions identified — A-01…A-15；RS-001…RS-008；EP-001…EP-006；Inherited Blockers 指向 plan 侧

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 持久化载体（US1）、ID 与跨轮次（US2）、digest（US3）、OSOT（US4）、相关点修复（US5）、自托管分发与接线（US6）、边界裁定（US7）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 均为可判定表述，且至少一条 final 路径 SC
- [x] No implementation details leak into specification — clarify 已定稿的路径/文件拼写、owner 落点与检查器接口作为可判定契约写入（FR-002/003/012/014/021），实现算法与设计细节归 plan

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 390 lines, 33 definition rows, 0 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error；advisory 均为尚待实施创建的 owner 文档路径等预期 missing-path。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`；现状读数见 `../test-evidence/measurements-2026-12-16.txt`。
- Clarify stage（2026-12-16，无人值守自裁决，6 项裁决追加为 Session clarify：Q 8→14，append-only）：`validate-requirements` status ok（401 lines / 33 definition rows / 0 shared strings，doc-order pass，0 error / 0 warning）；`pre-analyze --stage requirements` decision=pass（0 error / 10 预期 missing-path advisory：owner 文档与校验器镜像尚未创建）；`overlap-check` decision=clear（无 declaration artifact）；E3 `not-run-docs-only`（`../test-evidence/clarify.jsonl`，stage_base=94164f607）；读数见 `../test-evidence/clarify-gates.txt` 与 `../test-evidence/clarify-facts.txt`。
