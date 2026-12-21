# Tasks: Skill Delegation（技能委派）

**Requirement ID**: 134
**Requirement Key**: `134-skill-delegation`
**Branch**: `134-skill-delegation`
**Related Feature**: Feature 134 Skill Delegation（技能委派）— Status `Planned`（dated 历史记录：2026-12-21 tasks 阶段；plan 阶段 `Draft → Planned`，tasks 阶段不改状态；此后 implement close-out 已同趟把两载体迁为 `Implemented`，当前状态以载体为准）
**Input**: Design documents from `.specify/specs/134-skill-delegation/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 60 clauses C-01…C-60), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `896b3f05d`（Expected Artifact Set standard 69 成员；Mirror Obligations 10 行；Fact Impact Sweep affected 6 个既有测试文件 / 7 个命中条目；34 FR / 10 SC / 15 Shared Strings / 16 Assumptions）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` § Core Principles IV：Pure functions/utilities MUST have unit tests；Critical flows MUST have automated regression coverage；Integration/contract tests MUST cover cross-service communication and external APIs）要求先写或先更新测试再实现；本特性交付可执行只读检查器、声明事实、owner 文档与结构守卫，不属 template-only 豁免；新增 4 个守卫模块经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）运行并先红后绿，红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T008），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US1…US7 对应 requirements.md 七条用户故事；P1 六条在前、P2 US7 收尾）。同优先级按依赖序排列：US5（递归/嵌套规则与反嵌套边界，recursion-and-declaration 契约 C-25…C-31）排在 US4（技能内声明面、只读检查器与回填接线，同契约 C-32…C-45）之前，使同一契约的 `[green:]` 条款认领随行序单调不回退。doc-feature 形态：author-section → mirror-parity（`scripts/python/sync-mirrors.py --write` 扇出 + `cmp`）→ guard-verify（经唯一入口 `scripts/bash/run-tests.sh` 运行对应守卫）→ refresh-verify（US7/Polish 复采）。4 个新守卫模块及其红跑在 Foundational 落地并阻塞全部内容编辑；守卫模块只在 T004–T007 创作一次，其余行只读调用。

## Definition of Done (DoD)

- DoD-1: 所有任务行 `[X]`（无 `[ ]` / `[>]`）；如有 `[~]`，该任务行 MUST 带行内标记 `<!-- deferred: reason -->`（`reason` 非空）且理由同时记录在 `.specify/specs/134-skill-delegation/verification.md` 的 `deferred_tasks=`；可复算检查：`grep -cE '^- \[~\]' .specify/specs/134-skill-delegation/tasks.md` 等于 `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/134-skill-delegation/tasks.md`
- DoD-2: 单一概念 owner `shared/definitions/skill-delegation-definitions.md`（框架源）与 `.specify/shared/definitions/skill-delegation-definitions.md` 镜像逐字节一致且客户端中性；含所有权声明、定义与责任主体、12 行相邻概念边界表、superagent–subagent 关系、两形态与选择判据（含等价/差异矩阵）、输入/输出契约边界、递归/嵌套与反嵌套规则、声明语义与动态触发、只读检查规则、后处理归属与接线面；既有 owner 只读面逐字节未改（C-01…C-06, C-11）
- DoD-3: 最小声明事实 `shared/declarations/facts/skill-delegation.yaml`（`kind: mapping`；`statement` 恰 5 键：`finding_labels` / `declaration_grammar` / `driver_loop_targets` / `execution_context_verbs` / `audit_exclusion_markers`）经 `declaration_reader.py` 可读，`shared/declarations/contract.yaml` 末尾 append-only 登记 `skill-delegation: shared/declarations/facts/skill-delegation.yaml`；只读确定性检查器 `scripts/python/skill-delegation-check.py`（+镜像）落盘：`--action check [--repo <root>] [--format text|json]`、退出码 0/1/2、零写盘、确定性、仅标准库、零网络、7 类 finding 标签与无自动误报边界齐备（C-36…C-45, C-54, C-57）
- DoD-4: 8 个既有技能按 A-11 清单完成 `## Delegation Declaration` 回填（11 条委派边，统一在 `## Wrap-up` 之前）；`templates/skills-template.md` 与 `scripts/bash/create-new-skill.sh` 以安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md` 指针登记可选声明且脚手架缺省无活动声明节；`create-skills`（SKILL.md + 质量清单）/ `improve-skills` / `run-skills` / `run-agent` 接入面与 `.specify/skills.md`、`docs/reference/skills/specification.md`、`framework-map.md` +3 行指针落地；回填后对真实树运行检查器 exit 0 / verdict=pass / findings=[]（C-07, C-08, C-32…C-35, C-44, C-46…C-48, C-60）
- DoD-5: 反嵌套最小修订（A-08 additive）：`shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation 原三禁逐字保留 + 有界 allowance 句；`skills/internal/run-agent/SKILL.md` anti-nesting 块同步同一句；`superagent-definitions.md` 未改写；driver/loop roster 机器读单一真源为 fact `driver_loop_targets`（初值仅 `sdd-loop-driver`；owner 页只留含义与指针）；嵌套 SDD 调用保持正交（C-30, C-31）
- DoD-6: 后处理归属（FR-027…FR-031）：owner 文档按指针声明逐单元 `(unit_id, run_id)` 自记、共享 run id、`--feature`/`--feature-id`、同键去重 `duplicate: true`/`simple-unit`、只读阶段三步记账唯一写面与 `WRAPUP-DEFERRED: <原因>` 继承、STATE-SYNC 原样保留、probe/closeout/observer/evidence/mirror 单 owner 不新增第二套；`feedback-utils.py` / `run-determination.py` / `exec-quant.py` schema、值域与去重键零改动（C-49…C-53）
- DoD-7: 4 个新守卫模块（`tests/contract/test_skill_delegation_owner_contract.py`、`tests/contract/test_skill_delegation_validator_contract.py`、`tests/contract/test_skill_delegation_surfaces_contract.py`、`tests/integration/test_skill_delegation_postprocessing.py`）经唯一入口 `scripts/bash/run-tests.sh` 先红后绿并最终全绿；6 个既有钉值测试同趟重钉/扩展且不削弱断言；两项变异演练实际红跑并复原；全量相关套件相对 implement 入口冻结失败名基线 `comm -13` 为空（C-55, C-56）
- DoD-8: 60 条款（C-01…C-60）逐条由任务行 `[green:]` 认领且互不重复、行序不回退；`account-clause-coverage.py` 报 claimed clauses 60、FR 34/34、uncovered-beyond-baseline 0、status ok
- DoD-9: `.specify/specs/134-skill-delegation/verification.md` 以 `SC-001`…`SC-010` 逐条记录状态/值/备注（final-path SC-001…SC-006 为 `pass`）并含三键 smoke 记录、GATE-5 红跑记录块与 mutation drill 记录；范围闭合按 SC-010 包含性声明判定：允许差异集之外路径数 0、禁止项扫描 0、131 owner 逐字节未改、不 push、既有脏文件未提交/未还原
- DoD-10: Feature 134 两载体（`.specify/features/134-skill-delegation.md`、`.specify/features.md` 134 行）按 owner 状态机同步实现读数（tasks 阶段不改 Status；`Total Features` 127 不变）；不新增技能、`/speckit.*` 命令、第二套机制/存储/注册表/运行时/调度器/队列/依赖

**DoD Status**: satisfied (2026-12-21 review-repair-r3) — 3 review 回归已修（I1/I2 声明式 allowance 更新、I3 owner 页词面规避 + checker case-rule 多候选 failure）；r3 全量套件相对冻结 286 名失败基线 `LC_ALL=C comm -13` 为空（0 新失败，证据 `test-evidence/review-repair-r3-full.txt`、`review-repair-new-failures-r3.txt`）；DoD-1…DoD-10 逐项满足（SC-010 supporting 保留 `partial` 与 3 条 disclosed driver/framework 路径，feature-authored violation 0；证据 `verification.md`、`test-evidence/review-repair-r1.md`）

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_sdd_loop_driver_skill.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_project_setup_skill.py tests/contract/test_sdd_house_keeping_skill.py tests/contract/test_declaration_facts.py tests/contract/test_structure_review_declarations.py --names-out <current>` and `LC_ALL=C comm -13 <baseline> <current>` is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each of the 10 Mirror Obligations rows (`shared/definitions/skill-delegation-definitions.md`, `shared/declarations/facts/skill-delegation.yaml`, `shared/declarations/contract.yaml`, `shared/definitions/subagent-definitions.md`, `shared/definitions/framework-map.md`, `scripts/python/skill-delegation-check.py`, `scripts/bash/create-new-skill.sh`, `templates/skills-template.md`, `templates/skills.md` ↔ `.specify/templates/skills.md` and `.specify/skills.md`, and the 13 touched `skills/**` source files ↔ `.specify/skills/**`)

## Plan-Derived Coverage

*Every affected pinned test and every expected-artifact-set member maps to at least one owning task row. This map consumes exactly the plan's two declarations — the `## Fact Impact Sweep` affected entries (6 files / 7 hit entries, F-7/F-8/F-9) and the `### Expected Artifact Set` 69 members — and introduces no third enumeration.*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/134-skill-delegation/plan.md` | verify | T001, T073 | plan-stage artifact landed (`896b3f05d`); baseline and allowed-delta derive from it |
| 2 | expected-artifact | `.specify/specs/134-skill-delegation/research.md` | verify | T001 | M-01…M-10 / R-01…R-12 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/134-skill-delegation/data-model.md` | verify | T004, T067, T068, T069, T070, T071 | E-01…E-13 / I-01…I-14 / V-01…V-20 drive fixture and guard assertions |
| 4 | expected-artifact | `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md` | verify | T004, T010, T011, T012, T013, T014, T040, T041, T046, T073, T084, T087 | C-01…C-12 green-point partition |
| 5 | expected-artifact | `.specify/specs/134-skill-delegation/contracts/forms-and-contracts.contract.md` | verify | T004, T016, T017, T018, T019, T021, T022, T023, T024, T025, T026, T027 | C-13…C-24 green-point partition |
| 6 | expected-artifact | `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md` | verify | T005, T029, T030, T031, T032, T033, T034, T035, T037, T038, T039, T042, T043, T044, T045, T046, T047, T048, T049, T059, T065 | C-25…C-45 green-point partition |
| 7 | expected-artifact | `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md` | verify | T006, T007, T050, T059, T064, T067, T068, T069, T070, T071, T073, T081, T082, T083, T085, T086, T087 | C-46…C-60 green-point partition |
| 8 | expected-artifact | `.specify/specs/134-skill-delegation/quickstart.md` | verify | T088 | S-2…S-11 rehearsal writes `notes/quickstart-run.md` |
| 9 | expected-artifact | `.specify/specs/134-skill-delegation/feature-ref.md` | verify | T001, T085 | delivery roots / mirror mapping / FR→clause / SC→evidence mapping |
| 10 | expected-artifact | `.specify/specs/134-skill-delegation/tasks.md` | verify | T001, T091 | tasks-stage artifact; consumed and state-updated by implement |
| 11 | expected-artifact | `.specify/specs/134-skill-delegation/verification.md` | produce | T008, T089, T091 | red-run records, SC status blocks, smoke record, gate readings |
| 12 | expected-artifact | `shared/definitions/skill-delegation-definitions.md` | produce | T010, T011, T012, T016, T017, T018, T019, T021, T022, T024, T025, T026, T027, T029, T030, T031, T032, T033, T035, T037, T039, T067, T068, T069, T070, T071 | concept single owner (framework source) |
| 13 | expected-artifact | `.specify/shared/definitions/skill-delegation-definitions.md` | produce | T010, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 14 | expected-artifact | `shared/declarations/facts/skill-delegation.yaml` | produce | T046 | minimal declaration fact (framework source) |
| 15 | expected-artifact | `.specify/shared/declarations/facts/skill-delegation.yaml` | produce | T046, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 16 | expected-artifact | `shared/declarations/contract.yaml` | update | T046 | append-only registration line at end |
| 17 | expected-artifact | `.specify/shared/declarations/contract.yaml` | update | T046, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 18 | expected-artifact | `scripts/python/skill-delegation-check.py` | produce | T038, T042, T043, T044, T045, T047, T048, T049 | read-only deterministic checker (framework source) |
| 19 | expected-artifact | `.specify/scripts/python/skill-delegation-check.py` | produce | T065, T083 | strict mirror generated by `sync-mirrors.py --write` |
| 20 | expected-artifact | `shared/definitions/subagent-definitions.md` | update | T034 | § Dispatch-Time Governance Obligation additive allowance sentence only |
| 21 | expected-artifact | `.specify/shared/definitions/subagent-definitions.md` | update | T034, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 22 | expected-artifact | `shared/definitions/framework-map.md` | update | T040 | +3 registration rows, client-neutral |
| 23 | expected-artifact | `.specify/shared/definitions/framework-map.md` | update | T040, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 24 | expected-artifact | `templates/skills-template.md` | update | T050 | comment pointer for optional declaration; no active H2 |
| 25 | expected-artifact | `.specify/templates/skills-template.md` | update | T050, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 26 | expected-artifact | `scripts/bash/create-new-skill.sh` | update | T050 | header comment pointer; scaffold default no declaration |
| 27 | expected-artifact | `.specify/scripts/bash/create-new-skill.sh` | update | T050, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 28 | expected-artifact | `templates/skills.md` | update | T041 | +1 pointer sentence in `## Creating & improving` |
| 29 | expected-artifact | `.specify/templates/skills.md` | update | T041, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 30 | expected-artifact | `.specify/skills.md` | update | T041, T083 | manual dual-write copy, byte-identical with `templates/skills.md` |
| 31 | expected-artifact | `docs/reference/skills/specification.md` | update | T041 | +1 pointer paragraph in `## How this project uses the format` |
| 32 | expected-artifact | `skills/external/create-skills/SKILL.md` | update | T060 | creation workflow declaration pointer |
| 33 | expected-artifact | `.specify/skills/create-skills/SKILL.md` | update | T060, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 34 | expected-artifact | `skills/external/create-skills/references/skill-creation-quality-checklist.md` | update | T060 | quality checklist declaration judgment item |
| 35 | expected-artifact | `.specify/skills/create-skills/references/skill-creation-quality-checklist.md` | update | T060, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 36 | expected-artifact | `skills/external/improve-skills/SKILL.md` | update | T061 | same-batch declaration update pointer on delegation change |
| 37 | expected-artifact | `.specify/skills/improve-skills/SKILL.md` | update | T061, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 38 | expected-artifact | `skills/internal/run-skills/SKILL.md` | update | T062 | runtime contract pointer; preserves anomaly / STATE-SYNC lines |
| 39 | expected-artifact | `.specify/skills/internal/run-skills/SKILL.md` | update | T062, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 40 | expected-artifact | `skills/internal/run-agent/SKILL.md` | update | T034, T063 | anti-nesting allowance sentence + dispatch governance acceptance |
| 41 | expected-artifact | `.specify/skills/internal/run-agent/SKILL.md` | update | T034, T063, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 42 | expected-artifact | `skills/internal/manage-instructions/SKILL.md` | update | T051 | backfill `## Delegation Declaration` (memory-recall / memory-record) |
| 43 | expected-artifact | `.specify/skills/internal/manage-instructions/SKILL.md` | update | T051, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 44 | expected-artifact | `skills/internal/manage-todo/SKILL.md` | update | T052 | backfill `## Delegation Declaration` (memory-recall / memory-record) |
| 45 | expected-artifact | `.specify/skills/internal/manage-todo/SKILL.md` | update | T052, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 46 | expected-artifact | `skills/internal/research-feature/SKILL.md` | update | T053 | backfill `## Delegation Declaration` (study-code) |
| 47 | expected-artifact | `.specify/skills/internal/research-feature/SKILL.md` | update | T053, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 48 | expected-artifact | `skills/external/sdd-loop-driver/SKILL.md` | update | T054 | backfill `## Delegation Declaration` (create-agent / run-agent) |
| 49 | expected-artifact | `.specify/skills/sdd-loop-driver/SKILL.md` | update | T054, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 50 | expected-artifact | `skills/external/sdd-project-setup/SKILL.md` | update | T055 | backfill `## Delegation Declaration` (run-agent) |
| 51 | expected-artifact | `.specify/skills/sdd-project-setup/SKILL.md` | update | T055, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 52 | expected-artifact | `skills/external/sdd-house-keeping/SKILL.md` | update | T056 | backfill `## Delegation Declaration` (run-agent) |
| 53 | expected-artifact | `.specify/skills/sdd-house-keeping/SKILL.md` | update | T056, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 54 | expected-artifact | `skills/external/humanize-conclusion/SKILL.md` | update | T057 | backfill `## Delegation Declaration` (run-agent) |
| 55 | expected-artifact | `.specify/skills/humanize-conclusion/SKILL.md` | update | T057, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 56 | expected-artifact | `skills/external/coaching-skills/SKILL.md` | update | T058 | backfill `## Delegation Declaration` (improve-skills) |
| 57 | expected-artifact | `.specify/skills/coaching-skills/SKILL.md` | update | T058, T065, T083 | mirror generated by `sync-mirrors.py --write` |
| 58 | expected-artifact | `tests/contract/test_skill_delegation_owner_contract.py` | produce | T004 | new guard: owner page / boundaries / forms / contracts / recursion / wiring / neutrality / 131 untouched |
| 59 | expected-artifact | `tests/contract/test_skill_delegation_validator_contract.py` | produce | T005 | new guard: declaration parse / check / audit / exit codes / fact / zero write / backfill zero findings |
| 60 | expected-artifact | `tests/contract/test_skill_delegation_surfaces_contract.py` | produce | T006 | new guard: template / scaffold / integration pointers / mirrors / fact registration / 8-skill exact entries / re-pin guards |
| 61 | expected-artifact | `tests/integration/test_skill_delegation_postprocessing.py` | produce | T007 | new guard: existing engines per-unit records / duplicate / simple-unit / feature flags / WRAPUP-DEFERRED / STATE-SYNC pointers |
| 62 | expected-artifact | `tests/contract/test_sdd_loop_driver_skill.py` | update | T074 | same-trip re-pin: PINNED_H2_SECTIONS + Delegation Declaration |
| 63 | expected-artifact | `tests/contract/test_non_regression_070.py` | update | T075 | same-trip re-pin: expected H2 list |
| 64 | expected-artifact | `tests/contract/test_sdd_project_setup_skill.py` | update | T076 | same-trip re-pin: PINNED_H2 |
| 65 | expected-artifact | `tests/contract/test_sdd_house_keeping_skill.py` | update | T077 | same-trip re-pin: PINNED_H2 |
| 66 | expected-artifact | `tests/contract/test_declaration_facts.py` | update | T078 | POST_134_FACT_KEYS union into exact key-set assertion |
| 67 | expected-artifact | `tests/contract/test_structure_review_declarations.py` | update | T079 | registration last line + allowed_post_baseline union |
| 68 | expected-artifact | `.specify/features/134-skill-delegation.md` | update | T090 | Feature 134 detail: status tracking implement row, key changes, related files, last updated |
| 69 | expected-artifact | `.specify/features.md` | update | T090 | 134 row: implementation readings + Last Updated; table header and data row in same trip; `Total Features` 127 unchanged |
| 70 | affected-pinned-test | `tests/contract/test_sdd_loop_driver_skill.py::PINNED_H2_SECTIONS (F-7 line 28)` | execute re-pin | T074 | insert `Delegation Declaration` before `Wrap-up`; other lines unchanged |
| 71 | affected-pinned-test | `tests/contract/test_non_regression_070.py::PREDECESSOR_H2_SECTIONS (F-7 line 285) + test_skill_sections_are_additive_only (lines 306/317-326)` | execute re-pin | T075 | insert `["Delegation Declaration"]` before `PREDECESSOR_H2_SECTIONS[-1:]` |
| 72 | affected-pinned-test | `tests/contract/test_sdd_project_setup_skill.py::PINNED_H2 (F-7 line 22 / assertion line 97)` | execute re-pin | T076 | insert `Delegation Declaration` before `Wrap-up` |
| 73 | affected-pinned-test | `tests/contract/test_sdd_house_keeping_skill.py::PINNED_H2 (F-7 line 13 / assertion line 84)` | execute re-pin | T077 | insert `Delegation Declaration` before `Wrap-up` |
| 74 | affected-pinned-test | `tests/contract/test_declaration_facts.py::exact-key-set union (F-8 line 478)` | execute re-pin | T078 | add `POST_134_FACT_KEYS = {"skill-delegation"}` after POST_132 and union it; keep `POST_110_FACT_KEYS | POST_131_FACT_KEYS` adjacency |
| 75 | affected-pinned-test | `tests/contract/test_structure_review_declarations.py::allowed_post_baseline (F-8 line 287)` | execute re-pin | T079 | union `"skill-delegation"` into the exact set; assertion strength unchanged |
| 76 | affected-pinned-test | `tests/contract/test_structure_review_declarations.py::last registration line (F-9 line 275)` | execute re-pin | T079 | new last line is `skill-delegation: shared/declarations/facts/skill-delegation.yaml`; keep 131 line present and baseline loop intact |

- **Sources**: exactly the plan's `## Fact Impact Sweep` affected entries (F-7 ×4, F-8 ×2, F-9 ×1) and the plan's `### Expected Artifact Set` 69 members. No row names an entry the plan does not carry.
- **Actions**: `produce` the artifact, `update` it, or `execute re-pin` for an affected pinned test; `verify` is used only for standard-spec-stage members produced by an earlier stage (plan/requirements/tasks precedent).
- Every affected entry and every member is claimed by at least one row whose owning task performs that action.
- **Fact Impact Sweep**: F-1…F-4 zero-hit; F-5/F-6/F-10…F-16 coincidental (no re-pin); the 6 affected pinned test files (7 hit entries) are owned by T074–T079.

## Format

`- [ ] T001 [P?] [USn?] description with file path [blockedBy: T001,T002] [green: contracts/<file>#<C-NN>]`，单行（含文件路径），任务 ID 顺序执行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用 `[blockedBy: T001,T002]` 形态的标签（括号形态归模板 § Format）；故事标签 `[USn]` 仅出现于用户故事阶段行（Setup / Foundational / Polish 为零）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有唯一测试入口 `scripts/bash/run-tests.sh` + 本地 git CLI），故无 Environment Prerequisites 节。

**双身份与镜像纪律**：框架源在 `shared/`、`skills/`、`scripts/`、`templates/`；`.specify/` 下为运行时投影，只由 `scripts/python/sync-mirrors.py --write` 生成（禁止手改镜像）；`templates/skills.md` 的手动双写副本 `.specify/skills.md` 与镜像 `.specify/templates/skills.md` 三者逐字节一致。读面：`requirements.md` / `plan.md` / `research.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md` 只读消费（PLAN CONSTRAINT：任何 plan-owned 改动只允许 minor 并以 `PLAN-EDIT:` 声明）；规格子树证据落 `.specify/specs/134-skill-delegation/`（`test-evidence/`、`notes/`、`coverage-baseline.txt`、`verification.md`）。

**测试唯一入口**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <路径/参数>`（缺省 xdist 形态 `-n <effective> --dist load`，路径与其余参数原样转交）；本阶段为文档型阶段（无测试/实现面路径变更），E3 `stage-status` 行记 `status=not-run-docs-only`（`test-evidence/tasks.jsonl`）；红跑、守卫与变异演练在 implement 阶段经该入口执行。

**Gitignore Discipline（宪法 XXVI；owner：`.specify/shared/guidelines/gitignore-discipline.md`）两检查点**：① 首次写入仓库内 scratch/运行期路径前运行 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>`，`ignored` 才可写；`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/`（`notes/`、`test-evidence/` 属意图交付物/dated record，按其类目放行）；② 每次 staging/commit 前运行 `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>` 门控候选路径（调用点接线 `.specify/shared/workflow/artifact-commit-step.md`），被拒候选 MUST NOT 暂存或提交。

## Premise Verification (generation-time measurements, 2026-12-21)

```text
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/134-skill-delegation/requirements.md
34
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/134-skill-delegation/requirements.md
10
$ grep -cE '^- \*\*C-[0-9]+\*\*:' .specify/specs/134-skill-delegation/contracts/*.md
.specify/specs/134-skill-delegation/contracts/forms-and-contracts.contract.md:12
.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:12
.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:15
.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:21
# 60 clauses = 12 + 12 + 15 + 21 (C-01…C-60); naive `grep -oE 'C-[0-9]+' contracts/*.md`
# would over-count prose references, so clause_extract.py / definition-line count is the denominator.
$ awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' .specify/specs/134-skill-delegation/plan.md | grep -c '^| `'
69
$ ls -d skills/external/*/ | wc -l && ls -d skills/internal/*/ | wc -l
18
43
$ find skills/external skills/internal -maxdepth 2 -name SKILL.md | wc -l
61
$ ls shared/declarations/facts/*.yaml | wc -l; wc -l shared/declarations/contract.yaml; tail -1 shared/declarations/contract.yaml
51
120 shared/declarations/contract.yaml
pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml
$ for f in shared/definitions/skill-delegation-definitions.md scripts/python/skill-delegation-check.py shared/declarations/facts/skill-delegation.yaml tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py; do test -e "$f" && echo "exists $f" || echo "absent $f"; done
absent shared/definitions/skill-delegation-definitions.md
absent scripts/python/skill-delegation-check.py
absent shared/declarations/facts/skill-delegation.yaml
absent tests/contract/test_skill_delegation_owner_contract.py
absent tests/contract/test_skill_delegation_validator_contract.py
absent tests/contract/test_skill_delegation_surfaces_contract.py
absent tests/integration/test_skill_delegation_postprocessing.py
$ for f in tests/contract/test_sdd_loop_driver_skill.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_project_setup_skill.py tests/contract/test_sdd_house_keeping_skill.py tests/contract/test_declaration_facts.py tests/contract/test_structure_review_declarations.py; do printf '%s lines=%s def_test=%s\n' "$f" "$(wc -l < $f)" "$(grep -c '^def test_' $f)"; done
tests/contract/test_sdd_loop_driver_skill.py lines=660 def_test=26
tests/contract/test_non_regression_070.py lines=402 def_test=10
tests/contract/test_sdd_project_setup_skill.py lines=267 def_test=18
tests/contract/test_sdd_house_keeping_skill.py lines=205 def_test=13
tests/contract/test_declaration_facts.py lines=517 def_test=10
tests/contract/test_structure_review_declarations.py lines=456 def_test=10
# def_test counts are `^def test_` definitions; parametrized case counts are larger and are not the denominator.
$ wc -l shared/definitions/subagent-definitions.md shared/definitions/framework-map.md templates/skills-template.md scripts/bash/create-new-skill.sh templates/skills.md .specify/skills.md docs/reference/skills/specification.md
  224 shared/definitions/subagent-definitions.md
   78 shared/definitions/framework-map.md
   84 templates/skills-template.md
  484 scripts/bash/create-new-skill.sh
   32 templates/skills.md
   32 .specify/skills.md
   66 docs/reference/skills/specification.md
 1000 total
$ grep -c 'Delegation Declaration' skills/internal/manage-instructions/SKILL.md skills/internal/manage-todo/SKILL.md skills/internal/research-feature/SKILL.md skills/external/sdd-loop-driver/SKILL.md skills/external/sdd-project-setup/SKILL.md skills/external/sdd-house-keeping/SKILL.md skills/external/humanize-conclusion/SKILL.md skills/external/coaching-skills/SKILL.md
# 0 in each of the 8 backfill skills (pre-backfill reading; naive case-insensitive counts also 0)
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (144 files, byte-identical)
ok    shared/ == .specify/shared/ (148 files, byte-identical)
exit=0
$ grep -n 'Dispatch-Time Governance Obligation\|MUST NOT reference any driver/loop skill\|MUST NOT instruct the subagent to load any skill\|MUST NOT contain loop logic' shared/definitions/subagent-definitions.md
187:## Dispatch-Time Governance Obligation
195:**Anti-nesting obligation (反嵌套)**: the dispatching prompt MUST NOT reference any driver/loop skill (e.g. `sdd-loop-driver`), MUST NOT instruct the subagent to load any skill, and MUST NOT contain loop logic — the loader of a driver manual is the driver; a subagent that receives the manual becomes a second driver and the hierarchy escapes.
$ grep -n 'Anti-nesting obligation\|Pre-dispatch probe' skills/internal/run-agent/SKILL.md
299:**Anti-nesting obligation (反嵌套，派发前拦截)**: the outgoing prompt MUST NOT reference any
310:**Pre-dispatch probe (fail-closed)**: the probe resolves the two declared halves by calling the
$ git rev-parse HEAD
5e2d87eb3bfab124acd219027c2de91df4bf2d4d
# INPUT verbatim length measured 278 chars (FR-001 / SC-010); feature base 8dd79206e5d987b89496f2b2e22330daf2b7f5a6.
# Task rows in this file: 91 (T001…T091 inclusive); ceiling 160 (FR 34 ≤ 120). Naive `grep -oE 'T[0-9]{3}'`
# would also count [blockedBy:] and prose task references, not the 91 row definitions.
```

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线、条款覆盖基线与委托逐字复核就绪；三条 Setup 行写目标互不相交。

- [x] T001 [P] Create `.specify/specs/134-skill-delegation/notes/` and record pre-change measurements in `.specify/specs/134-skill-delegation/notes/pre-change-measurements.md`: re-derive `wc -l` for the 8 backfill skills and key owner docs (subagent-definitions 224 / framework-map 78 / skills-template 84 / create-new-skill.sh 484 / skills.md 32 / docs specification 66), skill census 61 (18 external + 43 internal), facts 51, `shared/declarations/contract.yaml` 120 lines last line `pre-action-structure-review: …`, `sync-mirrors.py --check` rc 0, absence of owner doc / fact / checker / 4 guard modules; record each command + full output + date; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated); record the Gitignore Discipline check-ignore reading for the notes/ path — 承载 FR-032, FR-033
- [x] T002 [P] Freeze clause coverage baseline `.specify/specs/134-skill-delegation/coverage-baseline.txt` via `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/134-skill-delegation --freeze > .specify/specs/134-skill-delegation/coverage-baseline.txt` and record the claim-time accounting run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/134-skill-delegation` into `.specify/specs/134-skill-delegation/test-evidence/coverage-accounting.txt`; confirm claimed clauses 60 (C-01…C-60 over the four contracts), FR 34/34, uncovered-beyond-baseline 0, status ok — 承载 FR-033
- [x] T003 [P] Re-verify the commission `**Input**` payload of `.specify/specs/134-skill-delegation/requirements.md` byte-for-byte against the persistent canonical reference (278 Unicode chars; UTF-8 704 bytes; SHA-256 `26290ce8e07e938a55aa59f216bdda39b0c57bef9254cc61790f0e9bbf9030ad`; committed snapshot `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`; window = payload between `User description: "` prefix and final closing quote, prefix/quotes excluded) and, when present, against dispatch brief §1.1; original language/punctuation/double spaces/quotes preserved; record the comparison in `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`; requirements.md stays read-only unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001, SC-010

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 4 个新守卫模块与其红跑是一切内容编辑的阻塞前提（先红后绿；守卫对尚未存在的 owner 文档、声明事实、检查器、回填与接线判红）。

**⚠️ CRITICAL**: 任何 owner 文档 / 声明事实 / 检查器 / 技能回填 / 接线内容编辑（T010 起）MUST NOT 先于 T008 的红跑发生。

- [x] T004 [P] Author guard module `tests/contract/test_skill_delegation_owner_contract.py` with the 11 pinned test functions of C-55: `test_owner_doc_exists_sections_and_single_definition_point`, `test_boundary_table_rows_and_owner_pointers`, `test_existing_owner_docs_untouched_and_no_second_definition`, `test_form_selection_matrix_rows_pinned`, `test_inline_reason_closed_set_and_illegal_rejection`, `test_input_payload_fields_map_to_existing_envelopes`, `test_return_required_fields_and_incomplete_refusal`, `test_failure_propagation_and_inline_preservation`, `test_chain_rules_and_depth_cap`, `test_anti_nesting_additive_boundary_and_sync`, `test_nested_sdd_orthogonality_and_untouched_superagent`; assertions read the owner doc and existing owners (see `shared/definitions/skill-delegation-definitions.md`, see `shared/definitions/subagent-definitions.md`, see `shared/definitions/superagent-definitions.md`, see `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md`); `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify any existing test — 承载 FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-027, FR-031, FR-032, FR-034
- [x] T005 [P] Author guard module `tests/contract/test_skill_delegation_validator_contract.py` with the 12 pinned test functions of C-55: `test_checker_help_version_and_unknown_option`, `test_checker_repo_tree_pass_and_exit_zero`, `test_checker_missing_and_malformed_fact_exit_two`, `test_checker_zero_write_and_deterministic_output`, `test_declaration_grammar_valid_and_malformed_fixtures`, `test_each_finding_label_has_a_red_fixture`, `test_self_and_static_cycle_findings`, `test_duplicate_and_driver_target_findings`, `test_undeclared_execution_reference_is_flagged`, `test_audit_exclusions_a_to_g_never_flag`, `test_references_files_are_out_of_audit_scope`, `test_backfilled_tree_has_zero_findings`; fixtures build temporary trees in `tmp_path` and exercise the checker (see `scripts/python/skill-delegation-check.py`, see `shared/declarations/facts/skill-delegation.yaml`, see `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md`); `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify any existing test — 承载 FR-023, FR-024, FR-025, FR-032, FR-033
- [x] T006 [P] Author guard module `tests/contract/test_skill_delegation_surfaces_contract.py` with the 4 pinned test functions of C-55: `test_eight_skill_declaration_sections_exact`, `test_template_and_scaffold_default_no_declaration`, `test_authoring_and_runtime_integration_pointers`, `test_mirrors_and_contract_registration`; assert the 8 backfilled declaration sections (C-47 exact entries), template/scaffold default no active declaration, integration pointers (shipped template/scaffold/guide/integration pointers use install-state path `.specify/shared/definitions/skill-delegation-definitions.md` per C-08/C-46/C-48), consumer exact-one reference guards and mirror parity (see `templates/skills-template.md`, see `scripts/bash/create-new-skill.sh`, see `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md`); `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify any existing test — 承载 FR-026, FR-032, FR-033, FR-034
- [x] T007 [P] Author integration guard module `tests/integration/test_skill_delegation_postprocessing.py` with the 4 pinned test functions of C-55: `test_per_unit_records_share_run_id_and_distinct_unit_ids`, `test_duplicate_and_simple_unit_semantics`, `test_feature_flags_and_readonly_deferred_pointer`, `test_state_sync_and_single_owner_pointers`; drive existing engines in isolated temporary stores (`feedback-utils.py` / `run-determination.py` / `exec-quant.py` via see `scripts/bash/run-tests.sh` subprocesses or module calls) and assert documentation pointers (see `shared/workflow/feedback-step.md`, see `skills/external/sdd-loop-driver/references/stage-prompts.md`, see `shared/definitions/stateful-skill-definitions.md`); `pytestmark = pytest.mark.integration`; MUST NOT modify engine schema/values/dedupe keys — 承载 FR-027, FR-028, FR-029, FR-030, FR-031
- [x] T008 [blockedBy: T004,T005,T006,T007] Red run before any implementation edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py` on the pre-implementation tree, capture command + full output + exit status once into `.specify/specs/134-skill-delegation/test-evidence/red-first-2026-12-21.txt`; verify every failure reason is missing subject (never import/syntax/fixture error); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/134-skill-delegation/verification.md` (seed from `.specify/templates/verification-log-template.md`) and the same run record into `.specify/specs/134-skill-delegation/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-033, SC-008
- [x] T009 [blockedBy: T008] Capture the implement-entry failure-name baseline: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_sdd_loop_driver_skill.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_project_setup_skill.py tests/contract/test_sdd_house_keeping_skill.py tests/contract/test_declaration_facts.py tests/contract/test_structure_review_declarations.py --names-out .specify/specs/134-skill-delegation/test-evidence/baseline-failed-implement.txt`; baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-033, SC-008

---

## Phase 3: User Story 1 - 委派语义有唯一定义点，相邻概念可判定地划清 (Priority: P1) 🎯 MVP 成员

**Goal**: 单一概念 owner `shared/definitions/skill-delegation-definitions.md` 成文：所有权声明与事实组列表、技能委派定义与调用者/被委派者/根会话责任、12 行相邻概念边界表、与 superagent–subagent 结构的关系；既有 owner 只读面逐字节未动；客户端中性。

**Independent Test**: 运行 `tests/contract/test_skill_delegation_owner_contract.py` 的 `test_owner_doc_exists_sections_and_single_definition_point` / `test_boundary_table_rows_and_owner_pointers` / `test_existing_owner_docs_untouched_and_no_second_definition`；diff 既有 owner 相对 feature base 为空；全仓无第二定义点。

- [x] T010 [US1] [blockedBy: T008] Author `shared/definitions/skill-delegation-definitions.md` ownership header + definition/responsibility section (lists owned fact groups and non-owned pointers; caller decides/consumes/aggregates/own wrap-up, delegatee own execution/output/wrap-up, root executor owns user-visible output; client-neutral), then run `python3 scripts/python/sync-mirrors.py --write --only shared/definitions/skill-delegation-definitions.md` and `cmp` source with mirror — 承载 FR-002, FR-003, SC-001 [green: contracts/owner-and-boundaries.contract.md#C-01] [green: contracts/owner-and-boundaries.contract.md#C-02]
- [x] T011 [US1] [blockedBy: T010] Author the 12-row adjacent-concept boundary table in `shared/definitions/skill-delegation-definitions.md` (command→skill; superagent↔subagent role edge; `isolated-subagent`; `inline-session`; reading pointer; team/agent seat dispatch incl. calling `run-agent` skill workflow; soft handoff; `run-skills`/command-face fallback; same-author detection; nested SDD; plain pointer; 131 structure-review reading vs per-unit wrap-up record classes) with decidable criterion + existing owner pointer per row, without altering those owners — 承载 FR-004, SC-001 [green: contracts/owner-and-boundaries.contract.md#C-03]
- [x] T012 [US1] [blockedBy: T011] Author the superagent–subagent relation section in `shared/definitions/skill-delegation-definitions.md` (isolated-subagent = exactly one role edge, seven downlink fields / uplink / termination / role depth by pointer to `superagent-definitions.md`; inline-session forms no dispatch edge but carries chain identity; no new role values, fourth layer, entity type or second protocol) — 承载 FR-005, SC-001 [green: contracts/owner-and-boundaries.contract.md#C-04]
- [x] T013 [US1] [blockedBy: T010] Verify the existing owner read-only boundary: run `git diff --exit-code 8dd79206e5d987b89496f2b2e22330daf2b7f5a6 -- shared/definitions/superagent-definitions.md shared/definitions/skill-reference-definitions.md shared/definitions/surface-interface-definitions.md shared/definitions/stateful-skill-definitions.md shared/definitions/agent-definitions.md shared/workflow/feedback-step.md shared/workflow/artifact-commit-step.md skills/external/sdd-loop-driver/references/stage-prompts.md` and grep the owner doc for a second definition point (zero hits); record command + output in `.specify/specs/134-skill-delegation/test-evidence/existing-owners-untouched.txt` — 承载 FR-002, FR-032, SC-001 [green: contracts/owner-and-boundaries.contract.md#C-05]
- [x] T014 [US1] [blockedBy: T010] Verify the pre-action-structure-review owner is byte-identical to feature base (`git diff --exit-code 8dd79206e5d987b89496f2b2e22330daf2b7f5a6 -- shared/definitions/pre-action-structure-review-definitions.md`) and that owner doc, checker, tests and contracts never cite the un-landed `delegation-reuse carrier` as an existing mechanism (only negative/gap wording, or absent); record reading in `.specify/specs/134-skill-delegation/test-evidence/pre-action-owner-untouched.txt` — 承载 FR-032, FR-034, SC-001 [green: contracts/owner-and-boundaries.contract.md#C-06]
- [x] T015 [US1] [blockedBy: T010,T011,T012,T013,T014] Verify US1 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py::test_owner_doc_exists_sections_and_single_definition_point tests/contract/test_skill_delegation_owner_contract.py::test_boundary_table_rows_and_owner_pointers tests/contract/test_skill_delegation_owner_contract.py::test_existing_owner_docs_untouched_and_no_second_definition`; record output in `.specify/specs/134-skill-delegation/test-evidence/us1-guards.txt` — 承载 SC-001

**Checkpoint**: US1 独立可验——owner 页可定位、边界表 12 行可判定、既有 owner 未改且无第二定义点。

---

## Phase 4: User Story 2 - 两种委派实现形态有封闭取值与可判定选择判据 (Priority: P1) 🎯 MVP 成员

**Goal**: owner 页成文两形态闭集（`isolated-subagent` 默认 / `inline-session` 特殊）与选择判据、三封闭内联理由码与非法理由拒绝、等价面/差异面矩阵，取值大小写敏感且不得由技能或配置扩展。

**Independent Test**: 运行 `test_form_selection_matrix_rows_pinned` 与 `test_inline_reason_closed_set_and_illegal_rejection`；对照 owner 页断言闭集、拒绝语义与矩阵 7 维差异。

- [x] T016 [US2] [blockedBy: T010] Author delegation forms section in `shared/definitions/skill-delegation-definitions.md`: closed two-value set `isolated-subagent` (usual; independent isolated-context Agent Execution with target `SKILL.md` as sole bounded task authority, existing dispatch carriers / seven fields / four injections / workdir harness triple, Termination settlement; no new dispatch mechanism) and `inline-session` base meaning, case-sensitive and non-extensible — 承载 FR-006, FR-007, SC-002 [green: contracts/forms-and-contracts.contract.md#C-13] [green: contracts/forms-and-contracts.contract.md#C-14]
- [x] T017 [US2] [blockedBy: T016] Author the decidable form-selection rule in `shared/definitions/skill-delegation-definitions.md`: bounded payload + legal isolated carrier MUST choose `isolated-subagent`; inline only when a closed reason holds and recorded; 「省事 / 更快 / 简单 / 成本」, no reason or out-of-set reason rejected by name as illegal inline reason without silent downgrade; `no-isolated-carrier` requires carrier-probe/host reading evidence — 承载 FR-008, SC-002 [green: contracts/forms-and-contracts.contract.md#C-15]
- [x] T018 [US2] [blockedBy: T017] Author inline-session closed reason set and constraints in `shared/definitions/skill-delegation-definitions.md`: `session-bound-context` / `no-isolated-carrier` / `interactive-continuity`, synchronous in-session execution, no independent context, strict serial never counted as concurrency carrier, MUST NOT host N≥2 or SDD run, MUST NOT fabricate dispatch edge / settlement / harness receipt, re-decidable — 承载 FR-009, SC-002 [green: contracts/forms-and-contracts.contract.md#C-16]
- [x] T019 [US2] [blockedBy: T018] Author the equivalence/difference matrix in `shared/definitions/skill-delegation-definitions.md` (six equivalence faces; seven difference dimensions: context inheritance, permissions/write scope, visibility, failure return channel, accounting identity, concurrency, nesting constraint) pointer-only for consumers — 承载 FR-010, SC-002 [green: contracts/forms-and-contracts.contract.md#C-17]
- [x] T020 [US2] [blockedBy: T016,T017,T018,T019] Verify US2 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py::test_form_selection_matrix_rows_pinned tests/contract/test_skill_delegation_owner_contract.py::test_inline_reason_closed_set_and_illegal_rejection`; record output in `.specify/specs/134-skill-delegation/test-evidence/us2-guards.txt` — 承载 SC-002

**Checkpoint**: US2 独立可验——两形态闭集、默认选择、封闭理由与非法拒绝、等价/差异矩阵逐项可判定。

---

## Phase 5: User Story 3 - 委派输入与输出有统一契约且复用既有信封 (Priority: P1) 🎯 MVP 成员

**Goal**: owner 页成文输入载荷字段表（全部映射既有信封，无第二载荷 schema）、持久化落点规则、结构化回传必填项与不完整拒绝、失败/异常传播、内联保留义务与记账身份等价面。

**Independent Test**: 运行 `test_input_payload_fields_map_to_existing_envelopes` / `test_return_required_fields_and_incomplete_refusal` / `test_failure_propagation_and_inline_preservation`；变更集扫描无新 schema 文件或第二载荷定义。

- [x] T021 [US3] [blockedBy: T010] Author input payload field table in `shared/definitions/skill-delegation-definitions.md` (target skill reference normalized; bounded responsibility; authoritative docs/brief; params/context; caller+chain identity; write-line/write-domain+concurrency declaration; return contract; applicable decision block; fast-fail clause + four injections; isolated-only workdir harness triple) with an existing-envelope owner pointer per row; no second payload schema; missing required field blocks dispatch — 承载 FR-011, SC-003 [green: contracts/forms-and-contracts.contract.md#C-18]
- [x] T022 [US3] [blockedBy: T021] Author persistence/temp-file landing rules section in `shared/definitions/skill-delegation-definitions.md` (target workdir, spec dir, evidence dir, sanctioned temp root; no new storage root/second state surface/state in skill package; temp directory + gitignore discipline; stateful/policy boundary pointers) — 承载 FR-012, SC-003 [green: contracts/forms-and-contracts.contract.md#C-19]
- [x] T023 [US3] [blockedBy: T022] Verify the no-second-payload-schema predicate: assert every input field row of `shared/definitions/skill-delegation-definitions.md` carries an existing-envelope owner pointer and scan the change set for any new schema file or second envelope (zero hits); record reading in `.specify/specs/134-skill-delegation/test-evidence/no-second-payload-schema.txt` — 承载 FR-011, FR-032, SC-003 [green: contracts/forms-and-contracts.contract.md#C-20]
- [x] T024 [US3] [blockedBy: T023] Author the delegation return contract in `shared/definitions/skill-delegation-definitions.md` (required: result/deliverable path, evidence pointer, explicit anomaly line incl. 「未发现异常」, concurrency triple with `not_evaluated` instead of 0/estimate, returner identity; isolated-only: `harness=<path>`|`harness=absent` receipt + Termination settlement evidence; missing item = incomplete, parent MUST NOT consume/fill) — 承载 FR-013, SC-003 [green: contracts/forms-and-contracts.contract.md#C-21]
- [x] T025 [US3] [blockedBy: T024] Author failure/anomaly propagation rules in `shared/definitions/skill-delegation-definitions.md` (fast-fail binary triage + `ANOMALY: <one-line fact>`; confirmation gates unchanged; Termination closed seven-value set by pointer, no new values; propagate verbatim layer by layer, no fake success / silent retry / silent repair; report/retry/stop by existing rules) — 承载 FR-014, SC-003 [green: contracts/forms-and-contracts.contract.md#C-22]
- [x] T026 [US3] [blockedBy: T025] Author inline-session input/output preservation obligations in `shared/definitions/skill-delegation-definitions.md` (same semantic contract minus dispatch-only fields; preserve anomaly line and STATE-SYNC notice verbatim; fail-closed; MUST NOT fabricate dispatch edge, settlement value or harness receipt) — 承载 FR-015, SC-003 [green: contracts/forms-and-contracts.contract.md#C-23]
- [x] T027 [US3] [blockedBy: T026] Author accounting identity equivalence in `shared/definitions/skill-delegation-definitions.md`: inline and isolated delegated skill share the same unit identity `skill:<name>` and shared run identity, inline creates no new unit type, chain identity still carried (C-25); consistent with `feedback-step.md` § Nesting rule four-unit precedent — 承载 FR-005, FR-010, FR-027, SC-002, SC-003 [green: contracts/forms-and-contracts.contract.md#C-24]
- [x] T028 [US3] [blockedBy: T021,T022,T023,T024,T025,T026,T027] Verify US3 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py::test_input_payload_fields_map_to_existing_envelopes tests/contract/test_skill_delegation_owner_contract.py::test_return_required_fields_and_incomplete_refusal tests/contract/test_skill_delegation_owner_contract.py::test_failure_propagation_and_inline_preservation`; record output in `.specify/specs/134-skill-delegation/test-evidence/us3-guards.txt` — 承载 SC-003

**Checkpoint**: US3 独立可验——输入字段映射既有信封、回传缺项拒绝、失败逐层传播、内联保留义务成立。

---

## Phase 6: User Story 5 - 递归与嵌套委派受循环、深度、预算、写域与反嵌套边界约束 (Priority: P1) 🎯 MVP 成员

**Goal**: owner 页成文链身份与逐子项聚合、循环/自委派拒绝 `delegation-cycle`、深度上限 2 条委派边 `delegation-depth-exceeded`、槽位/预算不放大、写域/territory 规则、嵌套 SDD 正交；`shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation 仅追加 A-08 有界 allowance 句（原三禁逐字保留）并同步 `skills/internal/run-agent/SKILL.md` anti-nesting 块；`superagent-definitions.md` 不改写。本相位排在 US4 之前：同一 recursion-and-declaration 契约上 C-25…C-31 的 `[green:]` 认领先于 C-32…C-45。

**Independent Test**: 运行 `test_chain_rules_and_depth_cap` / `test_anti_nesting_additive_boundary_and_sync` / `test_nested_sdd_orthogonality_and_untouched_superagent`；diff 断言三原禁逐字保留、allowance 句两处一致、`superagent-definitions.md` 零改动。

- [x] T029 [US5] [blockedBy: T010] Author delegation-chain identity and aggregation rules in `shared/definitions/skill-delegation-definitions.md` (parent identity, child identity — dispatch label isolated / target skill identity + chain record inline, shared run identity, chain root, depth 0 root incrementing per layer, feature context when present; per-child result/evidence/failure/anomaly retained; aggregate never replaces child evidence; layer-by-layer drill-down) — 承载 FR-016, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-25]
- [x] T030 [US5] [blockedBy: T029] Author cycle/self-delegation refusal rules in `shared/definitions/skill-delegation-definitions.md`: no skill may delegate to itself or any ancestor/active skill in the chain; refusal named `delegation-cycle` with no second execution; `run-skills` self-invocation stays runner recursion per boundary table — 承载 FR-017, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-26]
- [x] T031 [US5] [blockedBy: T030] Author the closed depth cap in `shared/definitions/skill-delegation-definitions.md`: at most 2 delegation edges from chain root (depth 0; depth 1 and 2 allowed), over-cap refused named `delegation-depth-exceeded`; no skill or configuration may raise it; SDD permitted chain depth 2 stays independent (no config option; static checker does not emit depth-exceeded) — 承载 FR-018, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-27]
- [x] T032 [US5] [blockedBy: T031] Author budget/slot non-amplification rules in `shared/definitions/skill-delegation-definitions.md`: delegation consumes only caller's existing slots, verifier reserve and unit budget caps; no new slot pool nor raised `concurrency-slot-and-reserve.yaml` / `unit_count_ceiling` / per-run cap; N≥2 concurrent delegated units only on legal process carriers (fork/subprocess); inline never counts; missing concurrency interval recorded `not_evaluated`, never 0/estimate — 承载 FR-019, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-28]
- [x] T033 [US5] [blockedBy: T032] Author write-domain/territory rules in `shared/definitions/skill-delegation-definitions.md`: each delegation declares write domain; concurrent delegated units' file-level write domains disjoint else existing single-writer / line-registry / worktree-per-write-line / ownership mechanism serializes or refuses (no silent parallel write, no second lock); isolated works inside declared workdir; inline shares caller scope and MUST NOT write outside it — 承载 FR-020, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-29]
- [x] T034 [US5] [blockedBy: T033] Edit `shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation (line 187; anti-nesting sentence line 195) with an additive bounded allowance sentence only — the three original bans (`MUST NOT reference any driver/loop skill`, `MUST NOT instruct the subagent to load any skill`, `MUST NOT contain loop logic`) stay verbatim; append the allowance for a skill-initiated `isolated-subagent` delegation naming exactly one declared non-driver/loop target skill as bounded leaf task authority (no dispatch_duty grant, leaf stays leaf, depth/cycle bounds) — and sync the identical sentence into the `skills/internal/run-agent/SKILL.md` anti-nesting block (lines 299–310, keep `**Pre-dispatch probe` boundary and existing guard literals); record in the owner doc only the driver/loop target roster meaning + pointer to fact `driver_loop_targets` (single machine-readable source; initial value only `sdd-loop-driver`, created in T046); run `sync-mirrors.py --write --only shared/definitions/subagent-definitions.md --only skills/internal/run-agent/SKILL.md` and `cmp` — 承载 FR-021, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-30]
- [x] T035 [US5] [blockedBy: T034] Author nested-SDD orthogonality section in `shared/definitions/skill-delegation-definitions.md`: nested SDD runs via `skills/external/sdd-loop-driver/references/nested-invocation.md` are not skill delegation; delegation MUST NOT start/host/replace nested SDD runs and a delegated skill MUST NOT become a driver host; authorization predicate, six entry checks and handoff contract unchanged — 承载 FR-022, SC-005 [green: contracts/recursion-and-declaration.contract.md#C-31]
- [x] T036 [US5] [blockedBy: T034,T035] Verify US5 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py::test_chain_rules_and_depth_cap tests/contract/test_skill_delegation_owner_contract.py::test_anti_nesting_additive_boundary_and_sync tests/contract/test_skill_delegation_owner_contract.py::test_nested_sdd_orthogonality_and_untouched_superagent`; record the `subagent-definitions.md` / `run-agent/SKILL.md` additive diff and output in `.specify/specs/134-skill-delegation/test-evidence/anti-nesting-diff.txt` — 承载 FR-021, SC-005

**Checkpoint**: US5 独立可验——链身份/循环/深度/预算/写域规则成文；反嵌套 additive 边界与 run-agent 同步成立；nested SDD 正交且 superagent 未改。

---

## Phase 7: User Story 4 - 技能内委派声明与动态触发可机械校验 (Priority: P1) 🎯 MVP 成员

**Goal**: `## Delegation Declaration` 声明面语义与动态触发成文；最小声明事实 `shared/declarations/facts/skill-delegation.yaml` 与 `contract.yaml` 登记落地；只读确定性检查器 `scripts/python/skill-delegation-check.py` 实现 CLI/输出/退出码/7 类 finding/未声明审计与排除边界；8 个既有技能回填声明；模板/脚手架/create-skills/improve-skills/run-skills/run-agent/指南/文档指针接入；回填后真实树检查器 exit 0 零 finding。

**Independent Test**: 运行 `tests/contract/test_skill_delegation_validator_contract.py` 12 个函数与 `tests/contract/test_skill_delegation_surfaces_contract.py` 4 个函数；真实树 `python3 scripts/python/skill-delegation-check.py --action check --repo . --format json` → `verdict=pass`、`findings=[]`、exit 0。

### Declaration semantics and checker

- [x] T037 [US4] [blockedBy: T008] Author declaration semantics section in `shared/definitions/skill-delegation-definitions.md`: at most one H2 `## Delegation Declaration` section in a skill's `SKILL.md` body; absent or empty/comment-only = no delegation; each non-empty non-comment line is `- \`<target>\` — <condition>` (U+2014 separator, single target per line, non-empty condition); declaration carries target reference + trigger condition only and never copies target rules or becomes a second source of truth; undeclared execution of another skill is defect `undeclared-delegation-target`; command template `## Skill Delegation` is not this surface — 承载 FR-023, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-32] [green: contracts/recursion-and-declaration.contract.md#C-33]
- [x] T038 [US4] [blockedBy: T037] Implement target normalization and finding-trigger judgment in `scripts/python/skill-delegation-check.py`: skill-reference acceptance forms + NP-2…NP-8 (invocation context; `/name` not forced to command-surface); outcome must be `skill` else `unresolvable-delegation-target`; duplicate normalized target → `duplicate-delegation-target`; target in fact `driver_loop_targets` → `forbidden-delegation-target`; empty condition → `empty-delegation-condition`; malformed line → `malformed-delegation-declaration`; self/static declaration-graph ancestor/cycle → `delegation-cycle`; finding priority order per C-34 — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-34]
- [x] T039 [US4] [blockedBy: T038] Author the dynamic-trigger rules section in `shared/definitions/skill-delegation-definitions.md`: declaration is a potential set; runtime delegates only targets whose trigger condition holds now (never static full invocation); condition is free text judged by caller at runtime; triggered delegations (target, form, reason code or condition basis) recorded in caller's existing result/report/return carrier (no new storage); untriggered declaration is not a defect — 承载 FR-024, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-35]
- [x] T040 [US4] [blockedBy: T008] Edit `shared/definitions/framework-map.md` with three parseable client-neutral registration rows (owner doc `shared/definitions/skill-delegation-definitions.md`; declaration fact `shared/declarations/facts/skill-delegation.yaml`; read-only checker `scripts/python/skill-delegation-check.py`), keeping all existing rows intact; run `sync-mirrors.py --write --only shared/definitions/framework-map.md` and `cmp` — 承载 FR-032, SC-009 [green: contracts/owner-and-boundaries.contract.md#C-07]
- [x] T041 [US4] [blockedBy: T008] Edit `templates/skills.md` (`## Creating & improving`) with one pointer sentence to the skill-delegation owner doc and optional `## Delegation Declaration` using install-state path `.specify/shared/definitions/skill-delegation-definitions.md`; manual dual-write `.specify/skills.md` byte-identically; add one pointer paragraph in `docs/reference/skills/specification.md` `## How this project uses the format` (owner doc, declaration surface, checker `scripts/python/skill-delegation-check.py`); run `sync-mirrors.py --write --only templates/skills.md` and verify `cmp` for `templates/skills.md`, `.specify/templates/skills.md`, `.specify/skills.md` — 承载 FR-026, FR-032, SC-009 [green: contracts/owner-and-boundaries.contract.md#C-08]
- [x] T042 [US4] [blockedBy: T038] Implement checker CLI and tree-mode detection in `scripts/python/skill-delegation-check.py`: single action `--action check`; options `--repo <root>` (default via `declaration_reader.find_repo`-style three-copy resolution) and `--format text|json` (default text); tree mode `framework-source` if `skills/external` or `skills/internal` exists else `client-install` if `.specify/skills` exists else exit 2; scan all skills in both layers; stdlib only; no new registry/index/second store — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-36]
- [x] T043 [US4] [blockedBy: T042] Implement checker output envelope, deterministic ordering and exit codes in `scripts/python/skill-delegation-check.py`: JSON object `{"schema_version": 1, "action": "check", "tree_mode": ..., "verdict": "pass"|"fail", "skills_checked": <int>, "findings": [...], "fact": "skill-delegation"}`; finding keys exactly `code`/`skill`/`path`/`line`/`detail`; sort `(path, line, code, skill)`; text line `<path>:<line>: <code>: <detail>` plus summary `skill-delegation-check: verdict=<pass|fail> skills=<N> findings=<M>`; exit 0 pass / 1 fail / 2 input error with stderr diagnostics and no guessed pass envelope — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-37]
- [x] T044 [US4] [blockedBy: T043] Implement closed finding-label emission in `scripts/python/skill-delegation-check.py`: the 7 labels may be emitted only from fact `finding_labels` (`delegation-cycle`, `undeclared-delegation-target`, `unresolvable-delegation-target`, `duplicate-delegation-target`, `forbidden-delegation-target`, `empty-delegation-condition`, `malformed-delegation-declaration`), verbatim equal to Shared Strings [[STR-007]]/[[STR-009]]/[[STR-011]]…[[STR-015]]; never emit labels outside the fact list — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-38]
- [x] T045 [US4] [blockedBy: T044] Implement undeclared execution-reference audit recognizer in `scripts/python/skill-delegation-check.py`: scan surface = each skill's `SKILL.md` body excluding frontmatter, fenced code, HTML comments, the `## Delegation Declaration` and `## Programmatic Contract` sections; candidate = single-backtick inline span normalizing to `skill` result and not self / not `run-skills` / not placeholder; sentence-level execution cue from fact `execution_context_verbs` (English whole-word, Chinese substring); undeclared normalized target → `undeclared-delegation-target`; `references/**/*.md` out of scope; verbs and markers read from fact via `declaration_reader.load_fact`, no embedded second literal copy — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-39]
- [x] T046 [US4] [blockedBy: T045] Create `shared/declarations/facts/skill-delegation.yaml` (`fact: skill-delegation`, `kind: mapping`, mandatory keys `fact`/`kind`/`statement`/`consumers`/`former_carriers`; `consumers` lists `scripts/python/skill-delegation-check.py` and `tests/contract/test_skill_delegation_validator_contract.py` (read-only consumer path); `former_carriers: []`; `statement` exactly five keys in order `finding_labels` (7 labels), `declaration_grammar` (`heading` `## Delegation Declaration`, `item_prefix` `- `, `separator` space+U+2014+space, `target_delimiter` backtick), `driver_loop_targets` (initial only `sdd-loop-driver`), `execution_context_verbs` (25-member closed list per C-40), `audit_exclusion_markers` (five groups per C-41)); append `skill-delegation: shared/declarations/facts/skill-delegation.yaml` as the new last line of `shared/declarations/contract.yaml` preserving all existing lines/keys; sync mirrors (`--only shared/declarations/facts/skill-delegation.yaml --only shared/declarations/contract.yaml`), verify via `declaration_reader.py` — 承载 FR-025, FR-032, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-40] [green: contracts/owner-and-boundaries.contract.md#C-09]
- [x] T047 [US4] [blockedBy: T046] Implement audit exclusion groups in `scripts/python/skill-delegation-check.py` from fact `audit_exclusion_markers` (pointer / handoff / inbound / negation / runner, members verbatim per C-41; any group hit voids the sentence), including `run-skills`/command-face fallback, passive/inbound and negative sentences; no false positives for reading pointers, soft handoff, self, declaration section, fenced code or placeholder paths — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-41]
- [x] T048 [US4] [blockedBy: T047] Implement checker read-only, determinism and script-interface contract in `scripts/python/skill-delegation-check.py`: zero disk writes (bytecode disabled, no cache/index/lock/temp/git write/network), identical input yields byte-identical stdout, `-h`/`--help` zero side effects with usage/options/side-effects/exit-codes info via `script_interface_cli.py` (`configure_parser`/`VersionAction` or equivalent), `--version` single line `<script-name> <version>` exit 0, undeclared options rejected non-zero before any action, missing/corrupt fact → `declaration_reader` degradation label on stderr and exit 2 with no pass envelope — 承载 FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-42]
- [x] T049 [US4] [blockedBy: T048] Implement static-validation boundary rules in `scripts/python/skill-delegation-check.py`: self-delegation, declaration-graph ancestors and static declaration cycles emit `delegation-cycle` (one finding per cycle edge, no execution); condition free text is never truth-tested statically; depth-exceeded is not a static finding; absent/empty declarations emit no finding — 承载 FR-017, FR-018, FR-025, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-43]
- [x] T050 [US4] [blockedBy: T008] Edit `templates/skills-template.md` (comment-area HTML pointer registering optional `## Delegation Declaration` and pointing at install-state path `.specify/shared/definitions/skill-delegation-definitions.md`, with NO active `## Delegation Declaration` H2 line) and `scripts/bash/create-new-skill.sh` (header comment carrying the same install-state-path pointer registration, no `stateful` wording, `--help`/`--json` output contract unchanged; rendered scaffold has no active declaration section); run `sync-mirrors.py --write --only templates/skills-template.md --only scripts/bash/create-new-skill.sh` and `cmp` — 承载 FR-026, SC-004, SC-009 [green: contracts/postprocessing-and-delivery.contract.md#C-46]

### Eight-skill declaration backfill (A-11: 8 skills / 11 delegation edges)

- [x] T051 [P] [US4] [blockedBy: T037] Backfill `skills/internal/manage-instructions/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`memory-recall\` — <non-empty trigger condition: pre-Action-4 memory recall>` and `- \`memory-record\` — <non-empty trigger condition: Action 8 close-out record>`; bare skill names only; no other body change — 承载 FR-026, SC-004
- [x] T052 [P] [US4] [blockedBy: T037] Backfill `skills/internal/manage-todo/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`memory-recall\` — <Collection-time recall condition>` and `- \`memory-record\` — <non-trivial run close-out record condition>`; bare skill names only; no other body change — 承载 FR-026, SC-004
- [x] T053 [P] [US4] [blockedBy: T037] Backfill `skills/internal/research-feature/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`study-code\` — <condition: project-context study or its report needed>`; bare skill name only; no other body change — 承载 FR-026, SC-004
- [x] T054 [P] [US4] [blockedBy: T037] Backfill `skills/external/sdd-loop-driver/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`create-agent\` — <condition: stage/observer instance must be instantiated>` and `- \`run-agent\` — <condition: stage/observer execution dispatched by topology>`; bare skill names only; no other body change — 承载 FR-026, SC-004
- [x] T055 [P] [US4] [blockedBy: T037] Backfill `skills/external/sdd-project-setup/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`run-agent\` — <condition: remote topology dispatches bootstrap command through external subagent>`; bare skill name only; no other body change — 承载 FR-026, SC-004
- [x] T056 [P] [US4] [blockedBy: T037] Backfill `skills/external/sdd-house-keeping/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`run-agent\` — <condition: remote topology dispatches H2/H3 command through external subagent>`; bare skill name only; no other body change — 承载 FR-026, SC-004
- [x] T057 [P] [US4] [blockedBy: T037] Backfill `skills/external/humanize-conclusion/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`run-agent\` — <condition: run mode dispatches a single executor through run-agent Run Mode>`; bare skill name only; no other body change — 承载 FR-026, SC-004
- [x] T058 [P] [US4] [blockedBy: T037] Backfill `skills/external/coaching-skills/SKILL.md` with `## Delegation Declaration` immediately before `## Wrap-up`: `- \`improve-skills\` — <condition: plan applied through the existing improve-skills entry after execution>`; bare skill name only; no other body change — 承载 FR-026, SC-004
- [x] T059 [US4] [blockedBy: T051,T052,T053,T054,T055,T056,T057,T058] Complete and verify the 8-skill backfill: assert each `## Delegation Declaration` section has the exact A-11 entries (11 edges) before `## Wrap-up`; then run `tests/contract/test_skill_delegation_surfaces_contract.py::test_eight_skill_declaration_sections_exact` and run `tests/contract/test_skill_delegation_validator_contract.py::test_backfilled_tree_has_zero_findings` via the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`; run `python3 scripts/python/skill-delegation-check.py --action check --repo . --format json` and confirm `verdict=pass`, `skills_checked=61`, `findings=[]`, exit 0; record output in `.specify/specs/134-skill-delegation/test-evidence/backfill-zero-findings.txt` — 承载 FR-023, FR-025, FR-026, SC-004 [green: contracts/recursion-and-declaration.contract.md#C-44] [green: contracts/postprocessing-and-delivery.contract.md#C-47]

### Authoring/runtime integration surfaces

- [x] T060 [P] [US4] [blockedBy: T008] Edit `skills/external/create-skills/SKILL.md` (creation workflow pointer: decide and register optional declaration per see install-state path `.specify/shared/definitions/skill-delegation-definitions.md`; keep existing stateful pointers and step anchors) and `skills/external/create-skills/references/skill-creation-quality-checklist.md` (one declaration-judgment item); do not add another reference to the skill-reference owner path or copy `NP-*`/failure-class literals — 承载 FR-026, SC-004
- [x] T061 [P] [US4] [blockedBy: T008] Edit `skills/external/improve-skills/SKILL.md` (Workflow and `## Quality Checklist` pointer: when delegation relations change, update the `## Delegation Declaration` in the same batch; do not migrate skill status; keep existing stateful pointers) — 承载 FR-026, SC-004
- [x] T062 [P] [US4] [blockedBy: T008] Edit `skills/internal/run-skills/SKILL.md` (Workflow/Boundaries pointer: execute a declared-delegating target per the skill-delegation contract and preserve returned anomaly and STATE-SYNC lines verbatim; keep existing "保留/吞掉/伪造" wording and resolution/runtime-mode obligations) — 承载 FR-015, FR-026, SC-004
- [x] T063 [US4] [blockedBy: T034] Edit `skills/internal/run-agent/SKILL.md` dispatch governance section to accept the `isolated-subagent` delegation payload boundary (single declared non-driver/loop target as bounded leaf task authority; keep the additive sentence synced at T034 and all existing anti-nesting / probe guard literals unchanged); run `sync-mirrors.py --write --only skills/internal/run-agent/SKILL.md` and `cmp` — 承载 FR-021, FR-026, SC-004
- [x] T064 [US4] [blockedBy: T060,T061,T062,T063] Verify integration surfaces: run `tests/contract/test_skill_delegation_surfaces_contract.py::test_authoring_and_runtime_integration_pointers`, run `tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration`, and run `tests/contract/test_skill_reference_consumers.py` via the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`, and confirm the four consumer skills still each contain exactly one skill-reference owner path reference with no `NP-*`/failure-class literal added; record output in `.specify/specs/134-skill-delegation/test-evidence/integration-surfaces.txt` — 承载 FR-021, FR-026, SC-004, SC-009 [green: contracts/postprocessing-and-delivery.contract.md#C-48]
- [x] T065 [US4] [blockedBy: T040,T041,T046,T050,T051,T052,T053,T054,T055,T056,T057,T058,T060,T061,T062,T063] Mirror-parity sync for everything touched in the framework source: run `python3 scripts/python/sync-mirrors.py --write` for the touched pairs (`shared`, `scripts`, `templates`, `skills/external`, `skills/internal` scoped via `--only` for the edited files / trees as needed), then `python3 scripts/python/sync-mirrors.py --check --only shared --only scripts --only templates --only skills/external --only skills/internal` and `cmp` each source↔mirror pair; confirm no projection exceptions were added; record readings in `.specify/specs/134-skill-delegation/test-evidence/us4-mirrors.txt` — 承载 FR-032, SC-007, SC-009 [green: contracts/recursion-and-declaration.contract.md#C-45]
- [x] T066 [US4] [blockedBy: T059,T064,T065] Verify US4 validator and surfaces guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py`; record full output and pass/fail counts in `.specify/specs/134-skill-delegation/test-evidence/us4-guards.txt` — 承载 FR-025, FR-026, SC-004

**Checkpoint**: US4 独立可验——声明面语义与动态触发、最小事实与登记、只读检查器（CLI/输出/7 类 finding/排除边界）、8 技能回填、模板/脚手架与接入面全部落地，真实树检查器零 finding。

---

## Phase 8: User Story 6 - 委派链中各单元各自完成框架后处理，不双重记账也不漏记 (Priority: P1) 🎯 MVP 成员

**Goal**: owner 页成文后处理归属映射（逐单元自身 `(unit_id, run_id)` 记账；共享 run id、unit_id 互异；`--feature`/`--feature-id`；duplicate/`simple-unit`；只读阶段例外与 `WRAPUP-DEFERRED` 继承；STATE-SYNC 保留；probe/closeout/observer/evidence/mirror 单 owner；131 记录类区分且不依赖未落地载体）；既有引擎 schema/值域/去重键零改动。

**Independent Test**: 运行 `tests/integration/test_skill_delegation_postprocessing.py` 4 个函数；确认三引擎在隔离临时 store 的读数（共享 run id / 异 unit_id / `duplicate: true` / `simple-unit` / `--feature` / `--feature-id`）与文档指针断言通过。

- [x] T067 [US6] [blockedBy: T010] Author the post-processing ownership section in `shared/definitions/skill-delegation-definitions.md`: each runtime-reachable qualifying unit (command and skill identities) records its own Run Determination / Exec Quant / Feedback Record via its compiled `## Wrap-up` keyed by its own `(unit_id, run_id)`; identity forms `/speckit.<cmd>`, `skill:<name>` (inline and isolated same), `custom:<owner>/<name>`; caller MUST NOT suppress/backfill/record-on-behalf, child MUST NOT write parent records; pointers to `feedback-step.md` § Nesting rule and `review.md` four-unit precedent; no new mechanism/store/record type — 承载 FR-027, SC-006 [green: contracts/postprocessing-and-delivery.contract.md#C-49]
- [x] T068 [US6] [blockedBy: T067] Author shared-run/dedupe ownership rules in `shared/definitions/skill-delegation-definitions.md`: shared run identity with distinct unit ids; `--feature <requirement-key>` and `--feature-id <ID>` when registered; `(unit_id, run_id)` dedupe semantics (feedback-utils and run-determination return `duplicate: true` without a second record; exec-quant prints duplicate and writes no second record); same skill delegated twice in one run → at most one record; `simple-unit` skip and `duplicate` both count toward accounting verification; missing source params recorded honestly — 承载 FR-028, SC-006 [green: contracts/postprocessing-and-delivery.contract.md#C-50]
- [x] T069 [US6] [blockedBy: T068] Author per-unit Run Determination / Exec Quant semantics in `shared/definitions/skill-delegation-definitions.md`: `--complexity simple` returns `{"skipped": "simple-unit"}` and writes no determination record; non-simple records land in existing session store with `run-determination` tag, absence degrades per existing owner and is never fabricated; Exec Quant keeps existing `command`/`skill`/`custom-unit`/`agent` types and store; threshold prompt rule unchanged; parent MUST NOT sum/copy child records as its own; engine schema/values/dedupe keys zero change — 承载 FR-029, SC-006 [green: contracts/postprocessing-and-delivery.contract.md#C-51]
- [x] T070 [US6] [blockedBy: T069] Author read-only-stage accounting exception inheritance in `shared/definitions/skill-delegation-definitions.md` by pointer (three-step accounting is the only permitted write surface and delegated units still run their three steps; when truly unable to write, last line `WRAPUP-DEFERRED: <reason>` replacing silent skip and not a completion signal; existing owner reruns three steps before release/consumption and writes the pointer; release without rerun is incomplete; do not copy `stage-prompts.md` text) — 承载 FR-030, SC-006 [green: contracts/postprocessing-and-delivery.contract.md#C-52]
- [x] T071 [US6] [blockedBy: T070] Author single-owner boundaries for other post-processing in `shared/definitions/skill-delegation-definitions.md`: STATE-SYNC notice line preserved verbatim on delegated stateful write points; probe attribution by existing `unit_id → probe object` (no new probe class); closeout/artifact commit by producing unit per `artifact-commit-step.md` (no second receipt/commit path); observer/journal unchanged (no second observer/journal); evidence in existing paths within caller's test budget; mirrors only via `sync-mirrors.py`; 131 pre-action structure-review reading records are a different record class — never write a second structure-assessment record nor depend on the un-landed `delegation-reuse carrier` — 承载 FR-031, SC-006 [green: contracts/postprocessing-and-delivery.contract.md#C-53]
- [x] T072 [US6] [blockedBy: T067,T068,T069,T070,T071] Verify post-processing integration guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_skill_delegation_postprocessing.py`; confirm `git diff --exit-code 8dd79206e5d987b89496f2b2e22330daf2b7f5a6 -- scripts/python/feedback-utils.py scripts/python/run-determination.py scripts/python/exec-quant.py` is empty (zero schema/value/dedupe key change) and record readings in `.specify/specs/134-skill-delegation/test-evidence/postprocessing-guards.txt` — 承载 FR-027, FR-028, FR-029, FR-030, FR-031, SC-006

**Checkpoint**: US6 独立可验——既有引擎 per-unit 记录、去重与 `simple-unit`、feature flags、只读阶段与 STATE-SYNC 指针逐项成立且引擎零改动。

---

## Phase 9: User Story 7 - 复用-first 落点、确定性守卫与范围闭合 (Priority: P2)

**Goal**: 复用-first 落点闭集与无第二机制可判定；4 个新守卫模块全绿并完成两项变异演练；6 个既有钉值测试同趟重钉且断言不削弱；失败名相对基线零新增；镜像零新增漂移；客户端中性；范围闭合、委托保真与不 push 按包含性声明判定。

**Independent Test**: 运行 `validate-tasks`/`decomposition`/`pre-analyze` 之外的 implement 侧守卫：新守卫 4 模块、既有 6 钉值文件、`sync-mirrors.py --check`、`test_shipped_surface_client_neutrality.py`、`comm -13` 失败名差集与范围归类读数。

- [x] T073 [US7] [blockedBy: T065] Landing closed-set audit: verify exactly three new shared-root deliverables (`shared/definitions/skill-delegation-definitions.md`, `shared/declarations/facts/skill-delegation.yaml`, `scripts/python/skill-delegation-check.py`), no new skill or `/speckit.*` command, no second store/registry/runtime/scheduler/queue/payload schema, and no new runtime dependency; confirm engine schema/values untouched, 131 owner byte-identical, and 133-and-earlier spec dirs byte-identical to feature base; record readings in `.specify/specs/134-skill-delegation/test-evidence/landing-closure.txt` — 承载 FR-032, FR-034, SC-007 [green: contracts/owner-and-boundaries.contract.md#C-10] [green: contracts/postprocessing-and-delivery.contract.md#C-54]
- [x] T074 [P] [US7] [blockedBy: T054] Re-pin `tests/contract/test_sdd_loop_driver_skill.py` `PINNED_H2_SECTIONS` (line 28): insert `"Delegation Declaration"` immediately before `"Wrap-up"`, leaving every other entry and order unchanged; add an additive pin-update comment only; assertion strength unchanged — 承载 FR-033, SC-008
- [x] T075 [P] [US7] [blockedBy: T054] Re-pin `tests/contract/test_non_regression_070.py` expected H2 list (`PREDECESSOR_H2_SECTIONS` line 285 / `test_skill_sections_are_additive_only` lines 306, 317-326): insert `["Delegation Declaration"]` before `PREDECESSOR_H2_SECTIONS[-1:]` while keeping the relative order of all earlier H2s; assertion strength unchanged — 承载 FR-033, SC-008
- [x] T076 [P] [US7] [blockedBy: T055] Re-pin `tests/contract/test_sdd_project_setup_skill.py` `PINNED_H2` (line 22 / assertion line 97): insert `"Delegation Declaration"` immediately before `"Wrap-up"`; assertion strength unchanged — 承载 FR-033, SC-008
- [x] T077 [P] [US7] [blockedBy: T056] Re-pin `tests/contract/test_sdd_house_keeping_skill.py` `PINNED_H2` (line 13 / assertion line 84): insert `"Delegation Declaration"` immediately before `"Wrap-up"`; assertion strength unchanged — 承载 FR-033, SC-008
- [x] T078 [P] [US7] [blockedBy: T046] Same-trip extend `tests/contract/test_declaration_facts.py`: add `POST_134_FACT_KEYS = {"skill-delegation"}` after `POST_132_FACT_KEYS` and union it into the exact allowed-key assertion at line 478 preserving the `POST_110_FACT_KEYS | POST_131_FACT_KEYS` adjacency; existing keys and `registered_facts` assertion unchanged — 承载 FR-033, SC-008
- [x] T079 [P] [US7] [blockedBy: T046] Same-trip re-pin `tests/contract/test_structure_review_declarations.py` (lines 275, 287-294): update the last-line expectation to the new `skill-delegation` registration, keep the 131 registration present before it, and union `"skill-delegation"` into `allowed_post_baseline`; keep the baseline-key invariance loop and exact-set assertion strength unchanged — 承载 FR-033, SC-008
- [x] T080 [US7] [blockedBy: T008,T015,T020,T028,T036,T059,T064,T065,T066,T072] Run the 4 new guard modules green via the unique entry: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py`; confirm all 31 test functions pass (each with red/green fixtures and counterexamples) and record full output + pass/fail counts in `.specify/specs/134-skill-delegation/test-evidence/guard-suite.txt` — 承载 FR-033, SC-008
- [x] T081 [US7] [blockedBy: T080] Two mutation drills, actually red-run then restored: ① remove the `forbidden-delegation-target` judgment from `scripts/python/skill-delegation-check.py` → validator guard must turn red; ② delete the `run-agent` declaration entry from `skills/external/sdd-loop-driver/SKILL.md` → backfill zero-finding guard must turn red; restore each file byte-identically after each drill and confirm green; record commands, red outputs and restore proof in `.specify/specs/134-skill-delegation/test-evidence/mutation-drills.txt` — 承载 FR-033, SC-008 [green: contracts/postprocessing-and-delivery.contract.md#C-55]
- [x] T082 [US7] [blockedBy: T074,T075,T076,T077,T078,T079,T080] Verify the 6 re-pinned tests green with assertions not weakened, then compare the related guard suite failure names against the implement-entry baseline (`LC_ALL=C comm -13 .specify/specs/134-skill-delegation/test-evidence/baseline-failed-implement.txt <current>` empty); record outputs in `.specify/specs/134-skill-delegation/test-evidence/pinned-tests.txt` — 承载 FR-033, SC-008 [green: contracts/postprocessing-and-delivery.contract.md#C-56]
- [x] T083 [US7] [blockedBy: T040,T041,T046,T050,T065,T074,T075,T076,T077,T078,T079,T081] Mirror-proofread all obligations: run `python3 scripts/python/sync-mirrors.py --check` (no NEW drift vs T001 baseline); `cmp` every source↔mirror pair listed in GATE-2 (owner doc, fact, contract.yaml, subagent-definitions, framework-map, checker, create-new-skill.sh, skills-template, skills.md triple, and the 13 touched skill source files); record readings in `.specify/specs/134-skill-delegation/test-evidence/mirror-proof.txt` — 承载 FR-032, SC-007, SC-009 [green: contracts/postprocessing-and-delivery.contract.md#C-57]
- [x] T084 [US7] [blockedBy: T010,T034,T040,T041,T046,T050,T060,T061,T062,T063] Client-neutrality and shipped-surface guards: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_shipped_surface_client_neutrality.py`; confirm all touched shipped roots (`shared/`, `skills/`, `templates/`) carry no forbidden framework-spec/Feature patterns and existing shipped guards (skill/feedback/surface/stateful/skill-reference) are not weakened; record output in `.specify/specs/134-skill-delegation/test-evidence/client-neutrality.txt` — 承载 FR-032, FR-033, SC-007, SC-008 [green: contracts/owner-and-boundaries.contract.md#C-11]
- [x] T085 [US7] [blockedBy: T080,T083,T084] Scope-closure inclusive claim (SC-010 five elements, closed-set-claims owner): compute the change set from feature base `8dd79206e5d987b89496f2b2e22330daf2b7f5a6` (`git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6` union `git ls-files --others --exclude-standard`; worktree-inclusive) and classify every path as EAS snapshot member (`test-evidence/eas-snapshot-896b3f05d.txt`; includes the two lifecycle-target registration carriers) / spec-subtree evidence class / stage wrap-up record class / violation; assert allowed-delta-outside count 0 and prohibited-item scan 0; compare against dirty-file baseline `test-evidence/dirty-file-baseline.txt`; include the Gitignore Discipline classify reading for the staging candidate set; record readings in `.specify/specs/134-skill-delegation/test-evidence/scope-closure.txt` — 承载 FR-034, SC-010 [green: contracts/postprocessing-and-delivery.contract.md#C-58]
- [x] T086 [US7] [blockedBy: T085] Non-goals and exclusions audit: confirm no new skill / `/speckit.*` command / daemon / scheduler / queue / registry / second store / second payload schema / second report renderer / new runtime dependency; confirm `feedback-utils.py`, `run-determination.py`, `exec-quant.py` schema/values/storage/threshold/dedupe keys unchanged; confirm 133-and-earlier spec dirs untouched, existing dirty files neither committed nor restored (compare against baseline `.specify/specs/134-skill-delegation/test-evidence/dirty-file-baseline.txt`), no push (no upstream for `134-skill-delegation`; `git for-each-ref 'refs/remotes/*/134-skill-delegation'` empty); record readings in `.specify/specs/134-skill-delegation/test-evidence/non-goals-audit.txt` — 承载 FR-034, SC-007, SC-010 [green: contracts/postprocessing-and-delivery.contract.md#C-59]
- [x] T087 [US7] [blockedBy: T085] Commission-fidelity and docs/dual-identity consistency: re-verify the `**Input**` payload in the pinned window (`User description: "` prefix to final closing quote, prefix/quotes excluded) byte-equals the persistent canonical reference (278 chars; UTF-8 704 bytes; SHA-256 `26290ce8e07e938a55aa59f216bdda39b0c57bef9254cc61790f0e9bbf9030ad`; committed snapshot `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`) and record in `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`; verify `framework-map.md` new rows parse, `templates/skills.md` / `.specify/skills.md` / `.specify/templates/skills.md` byte-identical with the install-state pointer `.specify/shared/definitions/skill-delegation-definitions.md`, `docs/reference/skills/specification.md` pointer locatable, `subagent-definitions.md` source/mirror identical, template/scaffold register the optional declaration with the same install-state pointer and without an active section, and no new resident `instructions` section was added; record readings in `.specify/specs/134-skill-delegation/test-evidence/docs-consistency.txt` — 承载 FR-001, FR-026, FR-032, SC-009, SC-010 [green: contracts/postprocessing-and-delivery.contract.md#C-60] [green: contracts/owner-and-boundaries.contract.md#C-12]

**Checkpoint**: US7 独立可验——落点闭集、守卫与变异演练、钉值重钉与基线零新增失败、镜像与中性、范围闭合与委托保真逐项成立。

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 实录、`verification.md` 逐 SC 证据收口、registry 两载体同步与 Completion Gate 终态复验。本相位不携带故事标签。

- [x] T088 [P] [blockedBy: T080,T082,T083,T087] Quickstart run: execute the applicable planned scenarios of `.specify/specs/134-skill-delegation/quickstart.md` — S-2 owner/boundary assertions, S-3/S-4/S-5 guard fixtures, S-6 checker CLI and exit codes (including `--help`/`--version`/unknown flag), S-7/S-8 declaration/finding/audit fixtures, S-9 backfilled tree zero findings, S-10 post-processing engine readings, S-11 mutation/mirror checks — and write real command outputs plus teardown (none) into `.specify/specs/134-skill-delegation/notes/quickstart-run.md` — 承载 FR-025, FR-033, SC-004
- [x] T089 [blockedBy: T088] Close `.specify/specs/134-skill-delegation/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owned by `.specify/templates/verification-log-template.md`; final-path criteria SC-001…SC-006 must read `status=pass`; supporting path per measured readings); execute the feature smoke command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py`, capture raw output and exit status into `.specify/specs/134-skill-delegation/test-evidence/smoke-2026-12-21.txt`, and write exactly one three-key smoke record into `verification.md` (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`) per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary — 承载 FR-001, FR-033, SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010
- [x] T090 [blockedBy: T089] Sync the two lifecycle carriers: update `.specify/features/134-skill-delegation.md` (Status Tracking implement row, Key Changes, Related Files, Last Updated) and the 134 row of `.specify/features.md` (implementation readings + Last Updated; table header and data row edited in the same trip; `Total Features` stays 127; status transition per `.specify/shared/workflow/feature-integration.md` § Status State Machine, never pre-claiming a state owned by another stage) — 承载 FR-032, FR-034
- [x] T091 [blockedBy: T088,T089,T090] Completion Gate final re-validation: run GATE-1…GATE-6 check commands from this file's § Completion Gate against the current tree and record readings in `.specify/specs/134-skill-delegation/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings — 承载 FR-001, FR-033, SC-008, SC-010

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 Setup (T001–T003)**: no dependencies; three rows write disjoint paths and may run in parallel.
- **Phase 2 Foundational (T004–T009)**: T004–T007 may run in parallel (four distinct test modules); T008 depends on T004–T007; T009 depends on T008. BLOCKS all content edits from T010 onward.
- **Phase 3 US1 (T010–T015)**: depends on T008; owns owner-doc core sections and existing-owner verification.
- **Phase 4 US2 (T016–T020)**: depends on T010 (owner doc exists).
- **Phase 5 US3 (T021–T028)**: depends on T010; T023 depends on T022.
- **Phase 6 US5 (T029–T036)**: depends on T010; T034 depends on T033 (owner doc sections) and edits `subagent-definitions.md` + `run-agent/SKILL.md`. Runs BEFORE US4 so recursion-contract clause claims (C-25…C-31) stay monotonic against C-32…C-45.
- **Phase 7 US4 (T037–T066)**: depends on T008 and on US1/US5 sections; checker code rows are sequential in one file; T051–T058 (8-skill backfill) are parallel across distinct files and depend on T037; T059 completes them; T063 depends on T034 (same file `run-agent/SKILL.md`); T065 mirrors everything; T066 verifies.
- **Phase 8 US6 (T067–T072)**: depends on T010; extends the owner doc with the post-processing ownership section; T072 verifies engine readings and zero engine diff.
- **Phase 9 US7 (T073–T087)**: depends on all prior story phases; T074–T079 touched pinned tests are parallel across distinct files and depend on the corresponding content rows; T080–T087 are sequential verification/closure rows in the declared claim order.
- **Phase 10 Polish (T088–T091)**: depends on US7 and all story phases; T089–T091 sequential.

### User Story Dependencies

- **US1 (P1)**: foundation for all other stories (owner doc core).
- **US2 / US3 (P1)**: depend on US1 sections, otherwise independent of each other.
- **US5 (P1)**: depends on US1; independent of US2/US3 content; runs before US4 for clause-claim monotonicity.
- **US4 (P1)**: depends on US1/US5 and Foundational guards; delivers declaration surface, fact, checker and wiring.
- **US6 (P1)**: depends on US1; verifies existing-engine post-processing; independent of US4 edits.
- **US7 (P2)**: cross-cutting closure over every prior story's deliverables.

### Within Each User Story

- Tests authored first in Foundational (T004–T007) and red-run (T008) before any content edit; new guard modules are never rewritten in story rows.
- Author-section → mirror-parity (`sync-mirrors.py --write` + `cmp`) → guard-verify.
- Pinned-test re-pins (T074–T079) land in the same feature change as the edits that caused them; assertion strength never weakened.
- Story complete before moving to next priority.

### Parallel Opportunities

- Setup: T001, T002, T003 in parallel.
- Foundational: T004, T005, T006, T007 in parallel (four distinct test modules).
- US4 backfill: T051–T058 in parallel (eight distinct `SKILL.md` files), then T059.
- US4 integration: T060, T061, T062 in parallel (distinct skill files; T063 waits on T034).
- US7 pinned tests: T074–T079 in parallel (distinct test files).

---

## Parallel Example: Foundational and the Backfill Wave

```bash
# Foundational (after T004–T007 authored): four guard modules in parallel
Task: "Author tests/contract/test_skill_delegation_owner_contract.py"
Task: "Author tests/contract/test_skill_delegation_validator_contract.py"
Task: "Author tests/contract/test_skill_delegation_surfaces_contract.py"
Task: "Author tests/integration/test_skill_delegation_postprocessing.py"

# US4 backfill wave: eight skills in parallel, then completion verification
Task: "Backfill skills/internal/manage-instructions/SKILL.md"
Task: "Backfill skills/internal/manage-todo/SKILL.md"
Task: "Backfill skills/internal/research-feature/SKILL.md"
Task: "Backfill skills/external/sdd-loop-driver/SKILL.md"
Task: "Backfill skills/external/sdd-project-setup/SKILL.md"
Task: "Backfill skills/external/sdd-house-keeping/SKILL.md"
Task: "Backfill skills/external/humanize-conclusion/SKILL.md"
Task: "Backfill skills/external/coaching-skills/SKILL.md"
```

---

## Implementation Strategy

### MVP First

**MVP scope rule**: the MVP is the smallest set of same-priority user stories whose checkpoints are each independently testable. Here all six P1 stories (US1–US6) form the minimum valuable increment — definition/boundaries (US1), forms/selection (US2), input/output contract (US3), recursion/nesting (US5), declaration/checker/backfill (US4), and post-processing ownership (US6) only together produce a usable, guard-verifiable skill-delegation capability. US7 (P2) closes reuse-first landing, mutation drills and scope closure.

1. Complete Phase 1 Setup and Phase 2 Foundational (red run + baseline).
2. Complete the P1 story set in the phase order above (US1 → US2 → US3 → US5 → US4 → US6).
3. **STOP and VALIDATE**: each story's checkpoint is independently testable via the named guard functions.
4. Complete US7 and Polish; run Completion Gate GATE-1…GATE-6.

### Incremental Delivery

1. Setup + Foundational → red-first evidence and failure-name baseline recorded.
2. US1 + US2 + US3 → owner doc definition, forms and contracts green.
3. US5 → recursion/nesting and additive anti-nesting boundary green.
4. US4 → declaration surface, fact, checker, backfill and integration surfaces green; real tree exit 0.
5. US6 → post-processing ownership and engine regression green.
6. US7 + Polish → mutation drills, pinned-test re-pins, mirrors, scope closure, verification.md and Completion Gate.

---

## Notes

- `[P]` 仅表示可并行；带 `[blockedBy:]` 的行必须在被列任务全部 `[X]` 后开始；`[green:]` 认领每条恰好一次且不随行序回退（validate-tasks 零 warning 校验）。
- Tasks Mode ON：4 个新守卫模块与 6 个既有钉值测试经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行；红跑记录写 `notes/red-first-evidence.md` 并在 `verification.md` 以 GATE-5 格式成块。
- 既有 6 个钉值测试只允许按 C-56 同趟扩展/重钉且不削弱断言：`tests/contract/test_sdd_loop_driver_skill.py`、`tests/contract/test_non_regression_070.py`、`tests/contract/test_sdd_project_setup_skill.py`、`tests/contract/test_sdd_house_keeping_skill.py`、`tests/contract/test_declaration_facts.py`、`tests/contract/test_structure_review_declarations.py`。
- 既有 owner 只读边界：`superagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md`、131 owner `pre-action-structure-review-definitions.md` 逐字节未改；不改 `feedback-utils.py` / `run-determination.py` / `exec-quant.py` schema、值域与去重键。
- 单一新概念 owner + 单一最小事实 + 单一只读检查器；不新增第二套机制/存储/注册表/运行时/调度器/队列/载荷 schema/依赖/技能/命令。
- `.specify/` 镜像仅由 `scripts/python/sync-mirrors.py --write` 生成，禁止手改；`templates/skills.md` 与 `.specify/skills.md`、`.specify/templates/skills.md` 三者逐字节一致。
- `.specify/specs/134-skill-delegation/` 是证据落点（`test-evidence/`、`notes/`、`coverage-baseline.txt`、`verification.md`）；`test-evidence/` 是驱动侧证据通道；不写第二份收据或第二条提交路径。
- 不 push、不提交既有脏文件、不还原既有脏文件（对照基线 `test-evidence/dirty-file-baseline.txt`）、不修改 133 及更早 spec 目录；临时探针只落受制裁根 `<worktree>/.specify/.tmp/` 并在结束前清理（Gitignore Discipline 两检查点见 § Format）。
- 文档型阶段（tasks）测试预算 `status=not-run-docs-only`（六项缩减字段，`test-evidence/tasks.jsonl`）；pytest、变异演练与基线比较留待 implement。
- `pre-analyze-check --stage tasks` 的 `missing-path` advisory 在实现前属预期（新增交付与测试模块尚未创建）；`error` 必须为 0。








- GATE-3: No `[ ]` or `[>]` task rows remain, and every `[~]` deferred row carries the inline marker `<!-- deferred: reason -->` — check: `grep -cE '^- \[[ >]\]' .specify/specs/134-skill-delegation/tasks.md` returns 0, and `grep -cE '^- \[~\]' .specify/specs/134-skill-delegation/tasks.md` equals `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/134-skill-delegation/tasks.md` (a `[~]` row without the inline marker fails this gate; `deferred_tasks=` remains parallel accounting)
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/134-skill-delegation/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005 / SC-006) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/134-skill-delegation/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/134-skill-delegation/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/134-skill-delegation/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/134-skill-delegation/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/134-skill-delegation/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/134-skill-delegation/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/134-skill-delegation/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/134-skill-delegation/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/134-skill-delegation/verification.md`; then RUN→READ: confirm the names/count agreement (or the `none reported:` sentinel with its basis) and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary
- GATE-6: Gitignore Discipline two checkpoints recorded — check: the T001 pre-write reading and the T085 scope-closure record contain a `python3 .specify/scripts/python/gitignore-gate.py check-ignore` verdict for each first-written scratch/runtime path (or intended-deliverable classification for `notes/`/`test-evidence/`) and a `python3 .specify/scripts/python/gitignore-gate.py classify` reading for every staging/commit candidate set (denied candidates not staged); evidence: `.specify/specs/134-skill-delegation/test-evidence/scope-closure.txt` and implementation evidence; condition-set owner: `.specify/shared/guidelines/gitignore-discipline.md`
