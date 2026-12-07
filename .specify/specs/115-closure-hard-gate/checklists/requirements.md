# Specification Quality Checklist: Closure Hard Gate — 闭合硬门

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-30
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为 Feature 114 评审记录（`.specify/specs/114-driver-stability-hardening/review.md`）、Feature 113 评审记录（`.specify/specs/113-surface-interface-classification/review.md`）与既有 owner 面 `shared/workflow/acceptance-hardening.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`。

**Note**: 计数与结构命题来自确定性 checker 与门禁的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 文件与章节（可发现性与可定位性所需）；判断规则保持 WHAT/WHY，运行细节（载荷字段集、豁免复现算法）留给 plan/contracts
- [x] Focused on user value — 没有运行就没有闭合、记录必须与确切树一致、既有判定面零变更
- [x] Written for non-technical stakeholders — 读者为框架维护者与驱动操作者；行话按项目白名单，术语在 A-07 定义
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-006 全部 MUST/MUST NOT，含三态夹具与五类拒绝分支的具名判定
- [x] Every brief outcome has at least one FR — 记录式运行与 block 禁令（FR-001）、owner 固化（FR-002）、U4 两读数（FR-003）、单一所有者（FR-004）、契约测试（FR-005）、稳定边界（FR-006）
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set — SC-005 点名基线参照物（本特性 clarify 收尾提交，`HARD_GATE_BASE_SHA` 记录于 `verification.md`）、比较单元（tracked 文件）、可机械导出的允许差异集（plan 声明的扇出类别：被编辑源 → 镜像/副本映射派生 + FR-004 指针落点 + spec 目录 + 新增测试 + 两状态载体 + 声明驱动的阶段记账类；派生等式由漂移守卫钉住）、集合外逐字节一致与集合内结构不变量两侧断言（owner：`.specify/shared/guidelines/closed-set-claims.md`）
- [x] Backward-incompatible changes closed over migration/refusal — FR-006 明确既有判定面零变更；双方冲突时以既有 owner 为准（A-06）
- [x] Success criteria measurable — SC-001…SC-006 每条有 Measurement Source 与判定方式
- [x] Success criteria technology-agnostic — 以阶段回传、载荷 verdict、U4 判定文本、失败名名称级比较与树级包含性表达；点名的引擎/测试路径是验收的既有判据载体，不是实现选型
- [x] All acceptance scenarios defined — 3 条故事共 8 条 Given/When/Then
- [x] Edge cases identified — 8 条（退出码 2、陈旧载荷、claimed_status 预期差异、waived 复现、既定 Blocked 转换、expression 类、非驱动路径、修复重跑）
- [x] Scope bounded — § Out of Scope + A-01/A-06
- [x] Dependencies and assumptions identified — A-01…A-07；Runtime Stack 4 行（全部 signed-contract，无 in-scope 交付）

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景或 SC 读数（FR-001/FR-003 → US1/US2 + SC-001/SC-002；FR-002/FR-004 → US3 + SC-004；FR-005 → SC-006（守卫模块与红先记录；SC-003 只测既有判定面，不含新守卫）；FR-006 → SC-003/SC-005）
- [x] User scenarios cover primary flows — 执行侧记录式硬门（US1）、驱动 U4 两读数（US2）、单一所有者与稳定性（US3）
- [x] Feature meets measurable outcomes — Measurement Sources 逐条给出
- [x] No implementation leak — 载荷落点与回传形态在 A-03 裁决；段落落点、契约条款编号与测试形态留待 plan/contracts

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/115-closure-hard-gate/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **170 lines, 11 definition rows, 4 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`（首轮 2 条 Shared Strings `Consumed by` 反向引用错误已修复后转绿）。**analyze 修复轮复跑（2026-11-30）**：`status: ok`，0 error / 0 warning，scanned **177 lines, 12 definition rows, 4 shared strings**（新增 SC-006）；逐字输出 `../test-evidence/analyze-repair-requirements-validator.txt`。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/115-closure-hard-gate --stage requirements --repo .` → `decision=pass errors=0 advisories=0`（fr=6 sc=5）；输出 `../test-evidence/pre-analyze-requirements.json`。**analyze 修复轮复跑**（`--stage plan` / `--stage tasks`）：`decision=pass errors=0 advisories=38`（fr=6 sc=6；advisory 全为预期 missing-path——守卫模块与临时目录尚未落盘）；输出 `../test-evidence/analyze-repair-pre-analyze-plan.txt` / `../test-evidence/analyze-repair-pre-analyze-tasks.txt`。
- **Decomposition gate**: `decomposition-check.py --mode plan --requirements ...` → `decision=proceed`（fr_count=6，ceiling=120）；输出 `../test-evidence/decomposition-plan.json`。
- **Evidence anchoring**: § Overview 的证据锚表把义务指到 REC-114-01 及其源发现（F1/A1/A3/I2）与 REC-113-01 复发记录，满足来源可追溯。
- **Stability posture**: 只增加读数与证据义务；零脚本改动；唯一新增**运行时**产物为既有证据目录内的载荷文件（契约测试模块 `tests/contract/test_closure_hard_gate.py` 与红腿记录 `notes/red-first-evidence.md` 是验证载体，位于运行时产物面之外）；不新增存储/台账/派发机制。
- **Deferred to plan**: 各义务的精确段落落点（§ Feature Status 内新增段、§ Independent Verification 内增补读数的位置与措辞）、契约条款编号、漂移守卫的枚举形式与测试文件。
- **No failing items; zero remaining validation iterations.**