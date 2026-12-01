# Specification Quality Checklist: Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-30
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为 Feature 114 review 的 F2/A2 与 REC-114-02、`shared/workflow/acceptance-hardening.md` § Verification Vocabulary、`.specify/glossary.md` 的 Red-First 取证条目，以及既有 `notes/red-first-evidence.md` 实践。

**Note**: 计数与结构命题来自确定性 checker 与 stage gate 的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 文件与载体（可发现性所需）；判断规则保持 WHAT/WHY
- [x] Focused on user value — 红跑证据可查、无证声称不得成立、既有语义零回归
- [x] Written for non-technical stakeholders — 读者为框架维护者与 agent 操作者；行话按项目白名单
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 11 条 FR 全 MUST/MUST NOT，含有效性规则、声称面封闭集与夹具判定
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — FR-008/SC-004 以 implement 起始冻结的失败名基线为参照物、允许差异集 = 点名既有契约测试的零新增失败名，并以 smoke 三字段/唯一性为结构不变量
- [x] Success criteria measurable — SC-001…SC-006 每条有来源与判定
- [x] Success criteria technology-agnostic — 以契约测试、夹具判定、名称级 diff、镜像 parity 表达
- [x] All acceptance scenarios defined — 3 条故事共 8 条 Given/When/Then
- [x] Edge cases identified — 7 条（运行器无失败名、收集错误、Tests Mode OFF、非零空清单、跨切片复用、run-determination 引用、下游未刷新）
- [x] Scope bounded — § Out of Scope + A-04/A-05/A-07
- [x] Dependencies and assumptions identified — A-01…A-07；Runtime Stack 4 行

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景或 SC 读数
- [x] User scenarios cover primary flows — 词表定义（US1）、执行时捕获与门禁（US2）、无证声称审计（US3）
- [x] Feature meets measurable outcomes — Measurement Sources 逐条给出
- [x] No implementation leak — 段落落点、字段块形态与测试形态留待 plan/contracts

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/116-red-run-evidence/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **177 lines, 17 definition rows, 5 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`（首轮 4 条 `Consumed by` 引用错误已修复后转绿）。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/116-red-run-evidence --stage requirements --repo .` → `decision=pass errors=0 advisories=0`，`fr=11 sc=6`；逐字输出 `../test-evidence/pre-analyze-requirements.txt`。
- **Flow-class lookup**: `flow-class-check.py --action lookup --unit-id "spec:116-red-run-evidence"` → `flow_class: execution`（来源：声明行），既有 requirements 门禁集保持不变；逐字输出 `../test-evidence/flow-class-lookup.txt`。
- **Evidence anchoring**: § Overview 的锚表把每项义务指到 114 review F2/REC-114-02、114 verification 的重建记录、glossary 的 Red-First 取证条目、create-tasks/implement-feature 的义务点与 run-determination 的引用面。
- **Stability posture**: 纯加法；smoke 三元组、六值状态集、测量阶梯、`Planned → Implemented` 四条件与 closure checker 语义均不动（FR-008 与 § Out of Scope）。
- **Deferred to plan**: 三要素的精确字段块形态、契约条款编号、夹具文件、门禁项的检查命令与扫描器实现。
- **No failing items; zero remaining validation iterations.**