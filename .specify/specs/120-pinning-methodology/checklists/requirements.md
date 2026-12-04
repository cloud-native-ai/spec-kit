# Specification Quality Checklist: Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-02
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为入口特性描述、既有证据锚（`skill-slimming-principles.md` / `constraint-placement.md` / `pushdown-optimization.md` / `prompt-adherence-definitions.md` / `one-source-of-truth.md` / `re-anchoring-definitions.md` / instructions 常驻节先例 / `shared/patterns/` 层）、以及宪法 v1.21.0。

**Note**: 本清单记录的计数与结构命题来自确定性 checker 与 stage gate 的真实运行（逐字输出见 § Notes 与 `../test-evidence/`），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 文件、载体与节锚（指针可解析性与可发现性所需）；判断规则保持 WHAT/WHY，契约编号与夹具留待 plan
- [x] Focused on user value — 钉住可判定、被忽略的规则有可执行对策、方法随既有分发面到达框架所开发的项目、与 109 边界互引不互写
- [x] Written for non-technical stakeholders — 读者基线为框架维护者与 agent 操作者（house convention，cf. 116）；行话按项目白名单
- [x] All mandatory sections completed — Related Feature / Overview / Assumptions & Decisions / User Scenarios & Testing / Requirements（含 Runtime Stack & Dependency Ownership）/ Success Criteria / Shared Strings / Clarifications 齐备

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 21 条 FR（gate summary `fr=21`）全为 MUST / MUST NOT，含封闭集、优先级规则、逆样本与只读可观测判据
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — FR-009 / FR-018 / SC-005 / SC-006 以实现入口提交与实现入口树为基线参照物，比较单元逐条声明（逐字节 diff / 扫描器 finding 行），允许差异集为「恰一条互引指针行」或「空集」
- [x] Success criteria measurable — SC-001…SC-008 每条带 Path 与 Measurement Source
- [x] Success criteria technology-agnostic — 以结构契约测试、镜像 parity、fresh-init 夹具与扫描器输出表达；本特性的验收 oracle 即机器判定面（交付价值本身），非实现泄漏
- [x] All acceptance scenarios defined — 5 条故事共 18 条 Given/When/Then
- [x] Edge cases identified — 9 条（无 owner 规则、双 owner 冲突、位置免疫规则、预算超限、用户要求复制、标题重命名、可执行钉失配、下游未刷新、字面含义冲突）
- [x] Scope bounded — § Out of Scope、A-05（可观测复用）、A-08（不新增命令/技能）
- [x] Dependencies and assumptions identified — A-01…A-10；Runtime Stack 5 行（3 signed-contract + 2 in-scope）

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景、SC 或守卫腿（守卫腿清单见 FR-018）
- [x] User scenarios cover primary flows — 定义（US1）、指导（US2）、模式（US3）、分发落地（US4）、109 边界（US5）
- [x] Feature meets measurable outcomes — Measurement Sources & Collection Methods 逐条给出
- [x] No implementation leak — 契约条款编号、夹具文件名、指针行的精确落点与门禁检查命令留待 plan / contracts

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/120-pinning-methodology/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`；scanned **247 lines, 29 definition rows, 4 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/120-pinning-methodology --stage requirements --repo .` → `decision=pass errors=0 advisories=4 waived=0`；`fr=21 sc=8`；逐字输出 `../test-evidence/pre-analyze-requirements.txt`。四条 advisory 全为 `missing-path`，指向本特性计划内交付物（`shared/definitions/pinning-definitions.md`、`shared/guidelines/pinning-guidelines.md`），按驱动纪律属交付前置的合法 advisory。
- **Flow-class lookup**: `flow-class-check.py --action lookup --unit-id "spec:120-pinning-methodology"` → `flow_class: execution` / `flow_type: -`（来源：声明行，exit 0）；逐字输出 `../test-evidence/flow-class-lookup.txt`；既有 requirements 门禁集保持不变。
- **Feature binding posture**: `Related Feature` 按协议保持 `Need clarification`；reuse-first 裁决与理由已记录在 § Assumptions & Decisions A-01，注册行与详情文件的写入留给 clarify 检查点执行（owner: `shared/workflow/feature-integration.md` § Feature Binding Rules / § Status State Machine）。
- **Evidence anchoring**: § Overview 的证据锚表把用户前提逐项对回本仓实读载体；A-02 明确「强调」只采纳实测形态（问题时刻重述而非内容复制）。
- **Deferred to plan**: 定义页各节的精确结构与令牌集、契约条款编号、夹具文件、常驻节落位与指针行的精确位置、守卫测试文件组织。
- **No failing items; zero remaining validation iterations.**