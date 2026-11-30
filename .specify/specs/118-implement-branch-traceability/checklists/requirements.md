# Specification Quality Checklist: Implement Declared-Branch Traceability — implement 声明分支追溯（Completion Gate 读数）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-30
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为 ai-harness `.ah/specs/100-migrate-skill-prefix/review.md`（REC-W1 / F2 / F3）与本仓特性 114 的自省覆盖表。

**Note**: 计数与结构命题来自确定性 checker 与 gate 的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 技能与验证载体（可发现性所需）；判据保持 WHAT/WHY，机制留待 plan
- [x] Focused on user value — 实现引入的规则不再逃逸制品链；不可追溯分支与 NEW test name 同栏可见
- [x] Written for non-technical stakeholders — 读者为框架维护者与 implement 操作者；行话按项目白名单
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 8 条 FR 全部 MUST/MUST NOT，含三计数与具名上送形态
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set — FR-005 具名 implement 入口基线、按产物类的比较单元、机械派生 + 守卫钉住的允许差异集；owner `shared/guidelines/closed-set-claims.md`
- [x] Every brief outcome has at least one FR — 追溯清单 FR-001/002、门读数 FR-003、上送 FR-004、稳定封闭 FR-005/006、owner 与镜像 FR-007、自应用 FR-008
- [x] Backward-incompatible changes closed over migration/refusal — 无破坏性变更；FR-005/FR-006 以包含性声明封闭既有表面
- [x] Success criteria measurable — SC-001…SC-007 每条有来源与判定
- [x] Success criteria technology-agnostic — 以夹具红/绿、读数计数、名称级比较与镜像 diff 表达
- [x] All acceptance scenarios defined — 3 条故事共 7 条 Given/When/Then
- [x] Edge cases identified — 8 条（移动分类、测试分支、零分支、无门章节、基线缺失、悬空锚、既有分支修改、自应用）
- [x] Scope bounded — § Out of Scope + A-09
- [x] Dependencies and assumptions identified — A-01…A-09；Runtime Stack 4 行（clarify 增 RS-004 声明分支检查器）

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景或 SC 读数
- [x] User scenarios cover primary flows — 清单与追溯（US1）、上送（US2）、稳定封闭（US3）
- [x] Feature meets measurable outcomes — Measurement Sources 逐条给出
- [x] No implementation leak — 读数格式、检查器落点/接口与夹具形态留待 plan/contracts（派生机制类已由 Clarifications QA-3 裁定为确定性检查器 + 逐候选记录分类）

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/118-implement-branch-traceability/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **162 lines, 15 definition rows, 0 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`。
- **Stage gate**: `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/118-implement-branch-traceability --stage requirements --repo .` → `decision=pass errors=0 advisories=0`（fr=8 sc=7）；逐字输出 `../test-evidence/requirements-pre-analyze.txt`。
- **Flow class**: `flow-class-check.py --action lookup --unit-id "spec:118-implement-branch-traceability"` → `flow_class: execution`，`source: declaration`；输出 `../test-evidence/requirements-flow-class.txt`。执行类不启用表达类门禁集。
- **Evidence anchoring**: § Overview 的证据锚表把 REC-W1 / F2 / F3 与 114 的 defer 处置逐条指向来源段落。
- **Stability posture**: 文档/读数义务为主；零新增运行时依赖、零新增存储/派发/报告机制；既有完成条件逐字不变（FR-006）。
- **Clarify (2026-11-30)**: Mode A self-adjudicated, five answers QA-1…QA-5 in `../requirements.md` § Clarifications — standalone Feature 118 binding; entry-baseline carrier corrected (commit SHA + cleanliness at implement Step 0; the driver E2 row is not the tree baseline); deterministic checker + per-candidate recorded classification (A-01/FR-005 allowed set extended; RS-004 added); existence-based anchor resolution + per-row justification; inventory file under `test-evidence/` with the reading in `verification.md`. Post-clarify validator: `status: ok` — 0 error / 0 warning（170 lines / 15 definition rows / 0 shared strings）。
- **Deferred to plan**: 检查器落点与接口、清单文件路径与格式、读数的记录槽位形态、夹具形态与守卫测试文件、契约条款编号。
- **No failing items; zero remaining validation iterations.**