# Specification Quality Checklist: Surface Interface Classification — 人读自然语言接口与机读程序化接口

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-28
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；既有上下文来源为 `shared/definitions/script-interface-definitions.md`（技能 `classification` 标记所有者）、`shared/definitions/superagent-definitions.md`（属性不可从执行器推断的同构先例）、`.specify/skills.md`、`templates/requirements-template.md`、`templates/checklist-template.md`。

**Note**: 本清单的计数与结构命题全部来自确定性 checker 的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner/命令/技能路径（可发现性所需）；原则与判定规则保持 WHAT/WHY
- [x] Focused on user value — 人读面无参可用、机读面契约明确、全量分类可校验、改造零回归
- [x] Written for non-technical stakeholders — 读者为框架维护者与项目所有者；面向用户的回应沿用既有读者基准
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 18 条 FR 全部以 MUST/MUST NOT 表达，分类为封闭二值
- [x] Every required outcome from the brief has at least one functional requirement — 原则固化=FR-001/FR-002/FR-014/FR-015；显式分类与集中登记=FR-002…FR-004/FR-017/FR-018；人读面无参回应=FR-005…FR-007/FR-009/FR-010；机读面契约=FR-008；确定性=FR-007；分批改造与零回归=FR-011/FR-012/FR-016
- [x] Backward-incompatible changes are closed over migration/refusal behaviors — FR-012 保留既有机器契约，替代需显式记录；迁移期未分类表面按 `unclassified` 阻断完成判据
- [x] Success criteria are measurable — SC-001…SC-006 每条有 source 与判定读数
- [x] Success criteria are technology-agnostic — 以运行时枚举、检查器红样例、夹具会话与契约差异表达
- [x] All acceptance scenarios are defined — 5 条用户故事共 11 条 Given/When/Then 场景
- [x] Edge cases are identified — 8 条（空会话、无人值守、一外一内配对、目录约定冲突、迁移遗留、人类误触机读面、双调用方表面、分类语义迁移）
- [x] Scope is clearly bounded — § Out of Scope + A-05/A-07
- [x] Dependencies and assumptions identified — A-01…A-08；Runtime Stack 七行

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 映射到用户故事场景或 SC 读数
- [x] User scenarios cover primary flows — 原则（US1）、分类（US2）、人读体验（US3）、机读契约（US4）、分批改造（US5）
- [x] Feature meets measurable outcomes — SC 与 FR 的映射在 Measurement Sources 中按读数给出
- [x] No implementation details leak into specification — 检查器实现、模板字段落点与批次切分留待 plan/contracts

## Notes

- **Checker run（requirements 阶段，pre-clarify；结构命题的权威读取）**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/113-surface-interface-classification/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **204 lines, 24 definition rows, 4 shared strings**；逐字输出在 `../test-evidence/requirements-validator.txt`（首轮 12 条 ref-resolvable + 6 条 path-marker 错误已在同一轮修复后复跑转绿）。
- **Clarify re-run（2026-11-28，本阶段收尾）**: 3 项自裁决写回 `requirements.md` § Clarifications（Session 2026-11-28）——新建 Feature 113；`classification` 单义化为面向并按 FR-012 迁移 §1.5 来源消费者；每安装单一权威表面树。`validate-requirements.py` → `status: ok`（0 error / 0 warning，209 lines / 24 definition rows / 4 shared strings，doc-order pass）；`pre-analyze-check.py --stage requirements` → `decision=pass errors=0 advisories=0 waived=0`，`fr=18 sc=6`；逐字输出在 `../test-evidence/clarify-validator.txt` 与 `../test-evidence/clarify-pre-analyze.txt`。
- **Runtime-derived inventory（不写死）**: 命令与技能数量由分类检查器在运行时枚举（`templates/commands/*.md`、`skills/**/SKILL.md`），本规格不承诺时点数字。
- **Concept-owner check**: 技能 `classification` 标记复用 `shared/definitions/script-interface-definitions.md`；probe `kind`（采集范围）与表面分类概念不同，已在 § Out of Scope 明确不合并；「角色不按执行器类型推断」的同构先例引用 `shared/definitions/superagent-definitions.md`。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/113-surface-interface-classification --stage requirements --repo .` → `decision=pass errors=0 advisories=0 waived=0`，`fr=18 sc=6`；逐字输出在 `../test-evidence/pre-analyze-requirements.txt` 与 `.json`（首轮 1 条 `runtime-dependency-not-owned` 与 1 条 Contract 路径不可解析已修复后复跑转绿）。
- **Deferred to plan**: 原则所有者文档的具体名称与落点、分类登记视图的派生方式、检查器实现、改造批次划分、humanize 摘要模式的数据模型变更、§1.5 第三方判定的独立来源信号机制。
- **No failing items; zero remaining validation iterations.**