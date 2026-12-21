# Feature Detail: Skill Delegation（技能委派）

**Feature ID**: 134
**Name**: Skill Delegation（技能委派）
**Description**: 在整个框架中明确定义和规范技能之间的委派行为：建立单一概念 owner（`shared/definitions/skill-delegation-definitions.md`）承载术语定义、相邻概念边界、两种封闭实现形态（`isolated-subagent` 通常形态 / `inline-session` 特殊场景封闭理由）与选择判据、复用既有信封的输入/输出契约与失败传播、递归嵌套的循环/深度/预算不放大/写域/反嵌套边界、技能内 `## Delegation Declaration` 声明与动态触发及确定性只读校验、以及委派链中各单元以自身 `(unit_id, run_id)` 完成 feedback / run-determination / exec-quant 等框架后处理的正确归属；复用-first，不新增第二套机制/存储/注册表/运行时。
**Status**: Planned
**Created**: 2026-12-21
**Last Updated**: 2026-12-21（requirements 落盘：FR-001…FR-034 / SC-001…SC-010 / Shared Strings 10 条 / A-01…A-16 / RS-001…RS-006 / EP-001…EP-006；validator status ok 0 error / 0 warning；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass（0 error / 0 advisory）；E3 not-run-docs-only（stage_base=8dd79206e5d987b89496f2b2e22330daf2b7f5a6）；clarify 落账：Mode A 11 条裁决、Shared Strings 15（新增 STR-011…STR-015）、声明行文法/finding 集/软交接与 runner 边界/最小声明事实/131 owner 不改写、Q-01/Q-03/Q-04 resolved、Q-02 留 plan、verify 0 error / pre-analyze pass / overlap clear；E3 not-run-docs-only（stage_base=32724fe5f）；plan 落账：Draft → Planned；设计 bundle = plan/research/data-model（13 E / 14 I / 20 V）/4 契约 60 条款 C-01…C-60/quickstart（S-1…S-11）/feature-ref；Q-02 裁定：新只读检查器 scripts/python/skill-delegation-check.py（--action check/--repo/--format；0/1/2）+ 最小声明事实 skill-delegation.yaml（5 statement keys，contract.yaml append-only 登记）+ 未声明审计 SM-only 句级识别器；Decision Tensions T-001…T-003；Fact Impact Sweep affected 6 个测试文件（F-7×4、F-8/F-9×2）；EAS standard 69 成员；pre-analyze --stage plan pass（0 error / 103 missing-path advisory）；validate-decision-tensions ok（3 records）；clause_extract 4 files 60 clauses md-bold-closed；overlap-check decision=overlap（23 declared paths / 180 overlaps / 115 checked specs，全部裁定为既有 owner 面增量编辑）；E3 not-run-docs-only（stage_base=00357b04b）；tasks 落账：tasks.md 91 条任务（Setup 3 / Foundational 6 / US1 6 / US2 5 / US3 8 / US5 8 / US4 30 / US6 6 / US7 15 / Polish 4）、Tests Mode ON（宪法 IV）、34 FR / 10 SC / 60 条款 [green:] 认领（12/12/21/15，零重复）、Plan-Derived Coverage 76 行（69 EAS + 7 affected pinned hit 条目）、coverage-baseline 冻结 787 行（base-sha 5e2d87eb3bfa）、validate-tasks 0 error / 0 warning、decomposition proceed（fr=34 task=91）、pre-analyze --stage tasks decision=pass（0 error / 169 expected missing-path advisory）、account-clause-coverage status ok（claimed 60 / FR 34/34 / beyond-baseline 0）、E3 not-run-docs-only（stage_base=5e2d87eb3）、状态保持 Planned）；2026-12-21（134 checklist 落账：新增 dated 需求质量清单 checklists/requirements-quality-2026-12-21.md（40 条 CHK001…CHK040 / 12 类高风险面 / FR 34/34 + SC 10/10 追溯）；validate-requirements ok 0/0、validate-checklist status ok（5 项结构检查 pass、104 lines / 40 items / traceable 40/40 / ratio 1.0）、doc-consistency reader pass、pre-analyze --stage checklist 无算子记为工具覆盖；既有 checklists/requirements.md 原样保留；状态保持 Planned；无 plan-owned 改动）

**Readers**: spec-kit 维护者、技能作者与框架代理——需要核对 Feature 134（Skill Delegation（技能委派））的问题范围、需求契约、阶段状态与交付面的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 134（Skill Delegation（技能委派））的当前状态与状态迁移依据、关键变更、需求摘要、相关文件路径或追溯其阶段证据时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `134-skill-delegation` (2026-12-21, per the dispatch brief's fixed identity 134 / slug `skill-delegation`).

Motivation: the framework already invokes skills from commands (`templates/commands/*.md`), and skills reference other skills' `SKILL.md` paths (measured at clarify: 14 skills with explicit cross-skill path references, 9 at the earlier requirements scan; `sdd-loop-driver` delegates to `create-agent` / `run-agent` and soft-handoffs `sdd-project-setup` / `sdd-house-keeping`), but **skill-to-skill delegation** has no unified semantics, no canonical implementation forms, no input/output contract, no recursion/nesting rules, no skill-internal declaration surface, and no explicit per-unit attribution of framework post-processing (feedback, run-determination, exec-quant, state-sync, closeout, etc.) across a delegation chain. The single textual mention of an "existing delegation-reuse carrier" (`shared/definitions/pre-action-structure-review-definitions.md:37`) has no implementation or declaration in the repository and is recorded as an un-landed gap without inventing it.

The feature lands one concept owner document (`shared/definitions/skill-delegation-definitions.md` + runtime mirror) with minimal pointer-level integration into existing owners and skill authoring/runtime surfaces; introduces no second mechanism, store, registry, runtime, dispatcher, queue, skill or command.

## Latest Review

Requirements 阶段（2026-12-21，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字承载派发简报 §1.1 的用户委托原文（含原语言、标点、双空格与引号；Commission Fidelity XXV；FR-001、SC-010）；逐字符比对记录见 `test-evidence/verbatim-check.txt`。
- **语义与相邻边界（US1）**：单一 owner 文档 [[STR-001]] 定义 skill-to-skill 委派及调用者/被委派者/根会话责任；与命令→技能、superagent↔subagent 角色边、`run-skills` runner、文档引用、团队/代理席位、同作者检测、嵌套 SDD 与普通指针逐行可判定划界；与 superagent-subagent 结构的关系明确不新增角色/层/协议（FR-002…FR-005、SC-001）。
- **两种实现形态（US2）**：封闭两值 [[STR-002]]（通常：独立子代理调用目标技能，遵循 superagent-subagent 结构、既有派发承载与角色信封）与 [[STR-003]]（特殊：当前 agent/session 同步内联）；默认选 [[STR-002]]，内联仅以封闭理由 [[STR-004]] / [[STR-005]] / [[STR-006]] 之一成立并记录；等价面与差异面逐项成文（FR-006…FR-010、SC-002）。
- **输入/输出契约（US3）**：输入由既有信封组合（三段骨架、命令→技能模板字段、七字段下行与四注入、workdir harness 三件套、决策块），不另起第二载荷；回传结构化结果/证据/异常行/并发三元组/身份（隔离另含 harness 回执与结算证据），缺项不完整且不消费/不补填；失败沿用快速失败与既有结算值集；内联保留异常行与 STATE-SYNC、不伪造结算（FR-011…FR-015、SC-003）。
- **递归与嵌套（US5）**：链身份/深度/共享 run/特性上下文逐层传递与逐子项聚合；自委派与祖先回环拒绝 [[STR-007]]；深度上限 2 条委派边、超限拒绝 [[STR-008]]；槽位/预算不放大；写域冲突由既有机制串行化或拒绝；反嵌套禁令保留，仅对 `subagent-definitions.md` § Dispatch-Time Governance Obligation 做最小边界句修订；嵌套 SDD 调用正交（FR-016…FR-022、SC-005）。
- **技能内声明与动态触发（US4）**：`SKILL.md` 内 `## Delegation Declaration`（[[STR-010]]）逐行「归一化目标引用 + 非空触发条件」，缺席=不委派，未声明调用具名 [[STR-009]]；声明为潜在集合、运行时按条件动态触发并记录已触发项；确定性只读校验/审计（退出码 0/1/2、零写盘）覆盖解析/重复/自身/祖先/禁用目标/空条件与既有技能回填；create-skills / improve-skills / run-skills / run-agent / 模板/脚手架与镜像分发接入（FR-023…FR-026、SC-004）。
- **框架后处理正确性（US6）**：每个运行时可达合格单元以自身 `(unit_id, run_id)` 完成自身 Run Determination / Exec Quant / Feedback Record；共享 run id、unit_id 互异；`duplicate` 与 `simple-unit` 语义沿用；`--feature`/`--feature-id` 传递；只读阶段三步记账例外与 `WRAPUP-DEFERRED` 继承；STATE-SYNC 原样保留；probe/closeout/observer/evidence/mirror 无第二套（FR-027…FR-031、SC-006）。
- **复用-first 与边界（US7）**：唯一新概念 owner + 既有 owner 最小指针式修订；不新增第二套机制/存储/注册表/运行时/调度器/队列/依赖；不新增技能或命令；守卫与变异演练、镜像零漂移、范围闭合与委托保真按包含性声明判定（FR-032…FR-034、SC-007…SC-010）。

门读数：`validate-requirements.py` status ok（0 error / 0 warning；442 行 / 44 definition rows / 10 shared strings；七项检查全 pass）；`flow-class-check.py --action lookup --unit-id "spec:134-skill-delegation"` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error / 0 advisory；fr 34 / sc 10）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`，stage_base=`8dd79206e5d987b89496f2b2e22330daf2b7f5a6`）。

Clarify 阶段（2026-12-21，Mode A，无人值守自裁决）：

- **11 条追加裁决（§ Clarifications Session 2026-12-21）**：Q-01 Feature 绑定复扫保留独立 Feature 134（`Draft`）；Q-04 未落地 `delegation-reuse carrier` 保持缺口、不改 131 owner、不引用不依赖；Q-03/A-05 跨技能实测 14 文件 / 8 技能 / 11 委派边（回填清单）、软交接与 runner/命令面回退按 FR-004 边界表排除、最长既有委派链 1 条边（≤2，上限维持 2）；A-06 声明面文法与 finding 码 [[STR-011]]…[[STR-015]] 钉死；A-04 两闭集确认为最终封闭集；A-07 后处理按 `(unit_id, run_id)` 逐单元记账、三引擎同键去重、内联与隔离同一 `skill:<name>` 身份、混用每载体一单元、只读阶段与 `WRAPUP-DEFERRED`/STATE-SYNC 保留；A-08 反嵌套 additive 最小修订（原三禁逐字保留 + 有界 allowance，`run-agent/SKILL.md` 同步同句，`superagent-definitions.md` 不改写）；FR-032 落点与排除项（不改 131 owner、不改引擎 schema、不新增机制/技能/命令）；FR-025 校验器 finding 集与无自动误报边界；最小声明事实 `shared/declarations/facts/skill-delegation.yaml`（finding 标签 / 声明行文法 token / driver-loop roster）与 Shared Strings 15；术语/glossary 与范围残留。
- **门读数（`test-evidence/clarify-gates.txt`）**：`validate-requirements.py` status ok（0 error / 0 warning；464 行 / 44 definition rows / 15 shared strings；七项全 pass）；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error / 9 advisory，均为计划交付未落地路径提示）；`overlap-check.py` decision=clear（checked=1 / overlaps=0）；flow-class lookup `execution / - / source=declaration`；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`，stage_base=`32724fe5f`）。
- **证据**：`test-evidence/clarify-binding-rescan.txt`、`test-evidence/clarify-cross-skill-audit.txt`、`test-evidence/clarify-gates.txt`、`test-evidence/clarify.jsonl`。

Plan 阶段（2026-12-21，无人值守自裁决）：

- **Q-02 已裁定**：确定性只读校验/审计器载体 = 新单用途脚本 `scripts/python/skill-delegation-check.py`（+镜像；仅标准库、零写盘、确定性），CLI `--action check [--repo <root>] [--format text|json]`，退出码 0/1/2，JSON/text 信封与 7 类 finding 标签（[[STR-007]]/[[STR-009]]/[[STR-011]]…[[STR-015]]）见契约 C-36…C-38；未声明审计扫描面闭合为 `SKILL.md` 正文，句级闭词识别器（`execution_context_verbs`）与五类排除组（`pointer`/`handoff`/`inbound`/`negation`/`runner`）全部落事实；实测 61 技能回填模拟后 0 未声明误差。
- **最小声明事实**：`shared/declarations/facts/skill-delegation.yaml`（`kind: mapping`；`statement` 5 键：`finding_labels` / `declaration_grammar` / `driver_loop_targets` / `execution_context_verbs` / `audit_exclusion_markers`）；`contract.yaml` 末尾 append-only 登记 `skill-delegation: shared/declarations/facts/skill-delegation.yaml`；形态值/理由码/深度上限不落 fact。
- **设计 bundle**：`plan.md`（26 条 Constitution Check 全 Pass；Decision Tensions T-001/T-002/T-003；EAS standard 69 成员；Mirror Obligations 10 行；Fact Impact Sweep F-1…F-16 affected 6 个测试文件；Execution Premises EP-001…EP-006；Inherited Blockers 10 条抽取行全处置；SC Acceptance Coverage 10 行）、`research.md`（M-01…M-10 + R-01…R-12）、`data-model.md`（13 E / 14 I / 20 V）、`contracts/` 4 文件 60 条款 C-01…C-60、`quickstart.md`（S-1 已执行 + S-2…S-11 计划）、`feature-ref.md`（23 声明交付根、34 FR→条款、10 SC→证据、overlap 180 条裁决）。
- **跨 owner 张力披露**：T-002 检查器内实现技能引用归一化（requirements FR-025/Clarifications 优先于 `skill-reference-definitions.md` § Boundary，不改该 owner）；T-003 审计扫描面不含 references（实测 references-inclusive 9 条噪声/候选；`test-evidence/m04-audit-probe.txt`）；T-001 新单用途检查器而非扩展现有检查器。
- **门读数（`test-evidence/plan-gates.txt`）**：`validate-requirements.py` status ok（0 error / 0 warning；464 行 / 44 definition rows / 15 shared strings）；`pre-analyze-check.py --stage plan --repo .` decision=pass（0 error / 103 advisory，均为计划交付未落地路径 missing-path；fr 34 / sc 10 / clauses 60 / files 11）；`validate-decision-tensions.py` ok（3 records，0 error / 0 warning）；`clause_extract.py` 4 文件 md-bold-closed、C-01…C-60 连续；`overlap-check.py` decision=overlap（checked_specs=115 / current_paths=23 / overlaps=180：same-path 147 + nested-path 33，全部裁定为既有 owner 面增量编辑，3 个新文件零 same-path 重叠）；`sync-mirrors.py --check` rc 0 基线；E3 `not-run-docs-only`（`test-evidence/plan.jsonl`，stage_base=`00357b04b`）。
- **证据**：`test-evidence/{plan-gates.txt, plan.jsonl, plan-audit.md, research-measurements.txt, fact-impact-sweep.txt, overlap-plan.json}`。

Tasks 阶段（2026-12-21，无人值守自裁决）：

- **任务清单**：`.specify/specs/134-skill-delegation/tasks.md` 共 91 条任务（Setup 3 / Foundational 6 / US1 6 / US2 5 / US3 8 / US5 8 / US4 30 / US6 6 / US7 15 / Polish 4；上限 160）；Tests Mode ON（宪法 Principle IV；先红后绿，红跑义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary，GATE-5）；US5 排在 US4 之前使 recursion-and-declaration 契约 C-25…C-31 与 C-32…C-45 的 `[green:]` 认领随行序单调。
- **条款认领**：60 条款 C-01…C-60 逐条恰一次 `[green:]` 认领（owner-and-boundaries 12 / forms-and-contracts 12 / recursion-and-declaration 21 / postprocessing-and-delivery 15；validate-tasks 零 collision / cross-phase / dangling）；34 FR 与 10 SC 均在任务行引用。
- **Plan-Derived Coverage**：76 行 = plan EAS 69 成员（standard-spec-stage / feature-delivery / pinned-test / lifecycle-target）+ Fact Impact Sweep affected 7 个命中条目（6 个既有钉值测试：F-7×4、F-8×2、F-9×1）；镜像义务 10 行逐行映射到 write 行与 verify 行。
- **关键裁决/假设**：文档型阶段测试预算 `status=not-run-docs-only`（`test-evidence/tasks.jsonl`，stage_base=`5e2d87eb3`）；计划制品零改动（plan_constraint=active，无 PLAN-EDIT）；`notes/` 由 implement T001 创建；`verify` 动作仅用于早阶段已产出的 standard-spec-stage 成员（131/132 先例）。
- **门读数（`test-evidence/tasks-gates.txt`）**：`validate-tasks.py` PASS 0 error / 0 warning；`decomposition-check.py --mode tasks` decision=proceed（fr=34 task=91，ceilings 120/160）；`pre-analyze-check.py --stage tasks --repo .` decision=pass（0 error / 169 advisory，均为计划交付尚未创建路径的 missing-path；fr 34 / sc 10 / tasks 91 / clauses 60 / files 12）；`account-clause-coverage.py --freeze` 冻结 `coverage-baseline.txt` 787 行（2 header + 785 names；base-sha `5e2d87eb3bfa`；files 446 = parsed 343 + named 103）且实时核算 status ok（claimed clauses 60 / FR 34/34 / uncovered-beyond-baseline 0 / 0 error 1 warning 为既有 103 md-none 文件；全文 `test-evidence/coverage-accounting.txt`）；flow-class lookup `execution / - / source=declaration`。
- **证据**：`coverage-baseline.txt`、`test-evidence/{tasks-gates.txt, coverage-accounting.txt, tasks.jsonl}`。

## Key Changes

1. Requirements artifact landed: `.specify/specs/134-skill-delegation/requirements.md` — FR-001…FR-034 / SC-001…SC-010 / Shared Strings / Assumptions / Runtime Stack / Execution Premises; Flow Class `execution`; the commission original preserved verbatim in `**Input**`.
2. Single owner definition (`shared/definitions/skill-delegation-definitions.md`, pointer-only integration) for delegation semantics and adjacent-concept boundaries (FR-002…FR-005).
3. Two closed delegation forms with decidable selection criteria and equivalence/difference matrix (FR-006…FR-010).
4. Delegation input/output contract reusing existing envelopes, incomplete-return refusal and failure propagation (FR-011…FR-015).
5. Recursion/nesting bounds: identity/aggregation, cycle refusal, depth cap, budget non-amplification, write-domain isolation, minimal anti-nesting boundary revision (FR-016…FR-022).
6. Skill-internal declaration (`## Delegation Declaration`), dynamic triggering, deterministic read-only validation/audit and authoring/runtime wiring (FR-023…FR-026).
7. Framework post-processing per-unit attribution and dedupe semantics reusing existing engines and rules (FR-027…FR-031).
8. Reuse-first landing, guard tests/mutation drill, documentation/dual-identity and scope closure (FR-032…FR-034).

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/134-skill-delegation.md
- Requirements: .specify/specs/134-skill-delegation/requirements.md
- Plan: .specify/specs/134-skill-delegation/plan.md
- Research: .specify/specs/134-skill-delegation/research.md
- Data Model: .specify/specs/134-skill-delegation/data-model.md
- Contracts: .specify/specs/134-skill-delegation/contracts/（owner-and-boundaries / forms-and-contracts / recursion-and-declaration / postprocessing-and-delivery）
- Quickstart: .specify/specs/134-skill-delegation/quickstart.md
- Feature Reference: .specify/specs/134-skill-delegation/feature-ref.md
- Tasks: .specify/specs/134-skill-delegation/tasks.md
- Coverage Baseline: .specify/specs/134-skill-delegation/coverage-baseline.txt
- Quality Checklist: .specify/specs/134-skill-delegation/checklists/requirements.md
- Requirements-Quality Checklist: .specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md
- Evidence: .specify/specs/134-skill-delegation/test-evidence/（flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / measurements-2026-12-21.txt / candidate-binding.txt / requirements.jsonl / clarify-binding-rescan.txt / clarify-cross-skill-audit.txt / clarify-gates.txt / clarify.jsonl / plan-gates.txt / plan.jsonl / plan-audit.md / research-measurements.txt / fact-impact-sweep.txt / overlap-plan.json / tasks-gates.txt / coverage-accounting.txt / tasks.jsonl / checklist-gates.txt / checklist-validator-requirements-quality-2026-12-21.json / checklist-spec-readings.txt / checklist-selfcheck.txt / checklist.jsonl）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-21 | requirements | Draft | FR-001…FR-034 / SC-001…SC-010 / Shared Strings 10 / A-01…A-16 / RS-001…RS-006 / EP-001…EP-006；`validate-requirements.py` status ok（0 error / 0 warning；442 行 / 44 definition rows / 10 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 0 advisory）；E3 `not-run-docs-only`（stage_base=8dd79206e5d987b89496f2b2e22330daf2b7f5a6）；Feature 134 注册为 Draft（Total Features 126 → 127）；候选绑定留 clarify 复扫（A-03） |
| 2026-12-21 | clarify | Draft | Mode A；Q-01/Q-03/Q-04 resolved，Q-02 仍 deferred（owner plan）；11 条追加裁决；Shared Strings 15（新增 STR-011…STR-015）；声明行文法 / finding 集 / 软交接与 runner 回退边界 / 最小声明事实 / additive 反嵌套边界 / 131 owner 不改写；回填清单 8 技能 11 边；`validate-requirements.py` 0 error / 0 warning（464 行 / 44 definition rows / 15 shared strings）；`pre-analyze-check --stage requirements` decision=pass（0 error / 9 advisory）；`overlap-check` clear；E3 `not-run-docs-only`（stage_base=32724fe5f）；状态保持 Draft（clarify 无状态迁移） |
| 2026-12-21 | plan | Planned | Draft → Planned；plan 设计 bundle（plan/research/data-model 13E-14I-20V/4 契约 60 条款 C-01…C-60/quickstart S-1…S-11/feature-ref）；Q-02 裁定（新只读检查器 `scripts/python/skill-delegation-check.py` + 最小事实 `skill-delegation.yaml` 5 statement keys + SM-only 句级审计识别器）；Decision Tensions T-001…T-003；EAS standard 69 成员；Fact Impact Sweep affected 6 测试文件；`pre-analyze-check --stage plan` decision=pass（0 error / 103 missing-path advisory；fr 34 / sc 10 / clauses 60 / files 11）；`validate-decision-tensions.py` ok（3 records）；`clause_extract.py` 4 files md-bold-closed C-01…C-60；`overlap-check.py` decision=overlap（23 declared paths / 180 overlaps / 115 checked specs，全部裁定为既有 owner 面增量编辑）；`sync-mirrors.py --check` rc 0 基线；E3 `not-run-docs-only`（stage_base=00357b04b） |
| 2026-12-21 | tasks | Planned | tasks.md 91 条任务（Setup 3 / Foundational 6 / US1 6 / US2 5 / US3 8 / US5 8 / US4 30 / US6 6 / US7 15 / Polish 4）；Tests Mode ON（宪法 IV）；60 条款 `[green:]` 认领（12/12/21/15，零重复）；Plan-Derived Coverage 76 行（69 EAS + 7 affected pinned hit 条目，6 个既有钉值测试）；`validate-tasks.py` PASS 0 error / 0 warning；`decomposition-check --mode tasks` proceed（fr=34 task=91）；`pre-analyze-check --stage tasks` decision=pass（0 error / 169 missing-path advisory；fr 34 / sc 10 / tasks 91 / clauses 60 / files 12）；`account-clause-coverage --freeze` 787 行（base-sha 5e2d87eb3bfa）且核算 status ok（claimed 60 / FR 34/34 / beyond-baseline 0）；E3 `not-run-docs-only`（stage_base=5e2d87eb3）；状态保持 Planned；无 plan-owned 改动 |
| 2026-12-21 | checklist | Planned | 新增 dated requirements-quality checklist `checklists/requirements-quality-2026-12-21.md`（40 条 CHK001…CHK040 / 12 类高风险面 / 40/40 追溯锚 / 40/40 维度标签 / FR 34/34 + SC 10/10 + 44 个 Cnn 条款引用）；`validate-checklist.py` exit 0 status ok（5 项结构检查 pass、104 lines / 40 items / traceable 40/40 / ratio 1.0、0 error / 0 warning）；`validate-requirements.py` status ok 0 error / 0 warning（464 行 / 44 definition rows / 15 shared strings）；`doc-consistency-check --faces reader` reader=pass（`**Readers**` / `**Reading scenario**` 前 40 非空行内）；`pre-analyze-check --stage checklist` exit 2 usage error（无 checklist 算子，记工具覆盖）；`flow-class-check lookup` execution / - / source=declaration；E3 `not-run-docs-only`（stage_base=1b05a1336）；既有 `checklists/requirements.md` 原样保留；状态保持 Planned；无 plan-owned 改动 |
