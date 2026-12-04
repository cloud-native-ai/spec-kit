# Specification Quality Checklist: Stateful Skills — 有状态的技能

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-04
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为入口特性描述、既有证据锚（`create-skills` 技能解剖与质量清单 / `improve-skills` 自优化飞轮 / `feedback-step.md` + probe registry 最终小节链 / `run-skills` / 既有四类 store / `surface-interface-definitions.md` / `self-improvement-definitions.md` / 镜像与 init 分发面）、以及宪法 v1.21.0。

**Note**: 本清单记录的计数与结构命题来自确定性 checker 与 stage gate 的真实运行（逐字输出见 § Notes 与 `../test-evidence/`），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 页、载体与指针（可解析性与可发现性所需）；判定规则保持 WHAT/WHY，契约编号、夹具与指针精确落点留待 plan
- [x] Focused on user value — 概念可判定、创作面有明确属性、执行末尾有可判定同步提示、随既有分发面到达下游
- [x] Written for non-technical stakeholders — 读者基线为框架维护者与 agent 操作者（house convention，cf. 120）；行话按项目白名单
- [x] All mandatory sections completed — Related Feature / Overview / Assumptions & Decisions / User Scenarios & Testing / Requirements（含 Runtime Stack & Dependency Ownership）/ Success Criteria / Shared Strings / Clarifications / Out of Scope 齐备

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 13 条 FR 全为 MUST / MUST NOT，含三问判定、两个闭集（状态种类 / 属性取值）、触发谓词、名册封闭性与逆样本义务
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — FR-012 声明封闭九类成员集、基线 = 实现入口树、允许差异集 = 空集（比较单元与派生命令归实现阶段容器审计契约）；SC-005 / SC-006 以冻结基线与 owner 页声明的计量单位承接
- [x] Success criteria measurable — SC-001…SC-007 每条带 `Path` 与 Measurement Source
- [x] Success criteria technology-agnostic — 以结构契约测试、镜像 parity、fresh-init 夹具、形状门退出码与逆样本表达；本特性的验收 oracle 即机器判定面（交付价值本身），非实现泄漏
- [x] All acceptance scenarios defined — 4 条故事共 14 条 Given/When/Then
- [x] Edge cases identified — 13 条（有/无状态迁移、合并携带、无写入、无状态有写入、框架簿记、非法值、standalone、多副本、落点缺失、run-skills 转述、用户要求自动同步、人类可见性）
- [x] Scope bounded — § Out of Scope、A-08（不新增 instructions 常驻节）、A-11（守卫落点）、FR-012（零新增机制）
- [x] Dependencies and assumptions identified — A-01…A-12；Runtime Stack 5 行（3 signed-contract + 2 in-scope）

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景、SC 或守卫腿（守卫腿清单见 FR-010）
- [x] User scenarios cover primary flows — 定义（US1）、创作/合并登记（US2）、执行末尾提示（US3）、分发与感知（US4）
- [x] Feature meets measurable outcomes — Measurement Sources & Collection Methods 逐条给出
- [x] No implementation leak — 契约条款编号、夹具文件名、提示载体的精确落点与守卫测试组织留待 plan / contracts

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/121-stateful-skills/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`；scanned **231 lines, 20 definition rows, 3 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/121-stateful-skills --stage requirements --repo .` → `decision=pass errors=0 advisories=2 waived=0`；`fr=13 sc=7`；两条 advisory 均为 `missing-path`，指向本特性计划内交付物 `shared/definitions/stateful-skill-definitions.md`（FR-001 的实现产物），属交付前置的合法 advisory；逐字输出 `../test-evidence/pre-analyze-requirements.txt`。
- **Decomposition gate**: `decomposition-check.py --mode plan --requirements .specify/specs/121-stateful-skills/requirements.md` → `decision=proceed`（fr_count=13，ceiling=120）；逐字输出 `../test-evidence/decomposition-check-requirements.txt`。
- **Flow-class lookup**: `flow-class-check.py --action lookup --unit-id "spec:121-stateful-skills"` → `flow_class: execution` / `flow_type: -`（来源：声明行，exit 0）；逐字输出 `../test-evidence/flow-class-lookup.txt`；既有 requirements 门禁集保持不变。
- **Feature binding（clarify 后）**: `Related Feature` = 013 Skills Command；reuse-first 裁决（兄弟规格 007/008/012/013-portable/017/030 六个迭代绑定 013；057 自身绑定 057 不计入）与绑定义务执行记录见 § Clarifications › Session 2026-12-04（clarify）、`.specify/features/013-skills-command.md` 与索引行；状态保持 `Implemented`（owner: `shared/workflow/feature-integration.md` § Feature Binding Rules / § Status State Machine）。
- **Test budget**: 本阶段为 docs-only 改动；E3 `stage-status` 行以 `not-run-docs-only` 六项缩减字段记录于 `../test-evidence/requirements.jsonl`。
- **Clarify recheck（2026-12-04）**: `validate-requirements.py` → `status: ok`，`0 error(s), 0 warning(s)`；scanned **242 lines, 20 definition rows, 3 shared strings**（逐字 `../test-evidence/clarify-validator.txt`）；`pre-analyze-check.py --stage requirements` → `decision=pass errors=0 advisories=4`（四条 `missing-path` 均指向计划内交付物 `shared/definitions/stateful-skill-definitions.md`；逐字 `../test-evidence/clarify-pre-analyze.txt`）；`overlap-check.py` → `decision=clear`（note: no declaration artifact；逐字 `../test-evidence/clarify-overlap.txt`）；`glossary-utils.py --action validate` → `valid`；registry guards `test_spec_feature_binding_integrity.py` + `test_registry_completeness.py` → 6 passed / rc 0（逐字 `../test-evidence/clarify-registry-guards.txt`）；同作者检测记录 `../test-evidence/clarify-detection-record.md`。
- **Clarify test budget（2026-12-04）**: `targeted-set-v1` with `stage_base=f22aaf4b1` — the changed set is spec/registry/glossary documents, so the executable-surface selection is empty (docs-only); an auxiliary targeted selection runs the two guards that assert the edited registry carriers; E3 `stage-status` row `status=ran` in `../test-evidence/clarify.jsonl`（6 passed / rc 0 / new failures []）。
- **Evidence anchoring**: § Overview 的证据锚表把用户前提逐项对回本仓实读载体；A-10 明确框架簿记（wrap-up 反馈、运行判定、exec-quant）不构成技能状态；A-09 明确执行末尾的两种运行模式载体。
- **Deferred to plan**: owner 页各节结构与令牌集、契约条款编号、夹具文件、提示载体的精确落位（probe registry 行 / feedback-step 指针节）、守卫测试文件组织。
- **No failing items; zero remaining validation iterations.**