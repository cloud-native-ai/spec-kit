# Tasks: Requirements SC Acceptance（需求模板与 SC 验收门）

**Requirement ID**: 128
**Requirement Key**: 128-requirements-sc-acceptance
**Related Feature**: 128 Requirements SC Acceptance (需求模板与 SC 验收门)
**Input**: Design documents from `.specify/specs/128-requirements-sc-acceptance/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 34 clauses: C-101…C-109 / C-201…C-206 / C-301…C-309 / C-401…C-410), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `6b04258ce`（Expected Artifact Set standard：77 成员 = standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2，另列证据落点类；Mirror Obligations 10 source rows + 1 no-mirror row；Fact Impact Sweep 10 facts / affected 4 test files + 7 fixture files）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求 Write or update tests BEFORE implementing new behavior（Red-Green-Refactor）；本特性交付可执行行为（`validate-requirements.py` 新标签 `assumptions-required`、`pre-analyze-check.py` 新门禁 `sc-acceptance-coverage`）与模板 / 规则 owner / 技能的 structural contract，属 doc-feature 形态（author-section → mirror-parity → guard-verify → refresh-verify），测试形态为 4 个结构契约模块 `tests/contract/test_requirements_sections_contract.py` / `tests/contract/test_tech_agnostic_exception_contract.py` / `tests/contract/test_sc_acceptance_gate_contract.py` / `tests/contract/test_requirements_sc_scope_contract.py`，经唯一入口 `scripts/bash/run-tests.sh` 运行、红先于实现；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T007），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US1…US6，P1 → P2）；每个故事按 doc-feature 形态推进：author-section（模板 / owner 页 / 技能 / 引擎）→ mirror-parity（既有 `sync-mirrors.py` 扇出并逐对核对）→ guard-verify（经唯一入口跑契约守卫转绿）→ refresh-verify（终态复采）。4 个契约模块与 26 个新 fixture 在 Foundational 先红并阻塞全部内容编辑；共享守卫模块先红，各故事行按条款序认领绿点。

**Evidence sink**: runtime evidence lands under `.specify/specs/128-requirements-sc-acceptance/test-evidence/`（= plan 声明的证据落点类路径族；`notes/` 子树不在 plan 声明范围内，故 `pre-change-measurements.md` / `red-first-evidence.md` / `quickstart-run.md` 均落 `test-evidence/`）；`coverage-baseline.txt` 为 tasks 阶段固定冻结基线（spec 根）。`verification.md` 是 red-run record / SC 证据 / smoke record / Completion Gate readings 的唯一承载文件。

## Definition of Done (DoD)

- DoD-1: 三节契约落地：`templates/requirements-template.md`（+ 镜像）含 `[[STR-001]]` / `[[STR-002]]` / `[[STR-003]]` 三节与指引；`validate-requirements.py` 新标签 `assumptions-required`（声明类作用域、legacy 豁免）与 `LABELS` / docstring / `REQUIREMENTS_CHECKS` pin / `G-req-clarity` 行同趟更新；Open Questions 非阻塞规则与 Architecture 需求级归属写入 owner 与清单
- DoD-2: technology-agnostic 类作用域例外在唯一 owner `shared/guidelines/requirements-guidelines.md`（+ 镜像）声明（expression 严格 / execution 验收面技术载体 + 三边界条件 + 类开关只读声明行）；全部消费面无未限定矛盾绝对表述、只含类作用域措辞或 owner 指针
- DoD-3: SC→acceptance scenario 计划门落地：`templates/plan-template.md` 末位 H2 `## Success Criteria Acceptance Coverage`；`pre-analyze-check.py --stage plan` 实现 `sc-acceptance-coverage` 检查并经 `driver-gate-roster.yaml` 声明（blocking、非 strict_exempt、无新算子行）；覆盖语义唯一 owner `shared/workflow/acceptance-hardening.md`；fixture 兼容补齐
- DoD-4: 4 个新契约模块 + 26 个新 fixture + 4 个既有受钉测试同趟重钉 / 7 个既有 fixture 补齐，经唯一入口 `scripts/bash/run-tests.sh` 先红后绿，既有断言不削弱，失败名相对冻结基线零新增
- DoD-5: 框架源改动经 `sync-mirrors.py` 投影到 `.specify/` 镜像（byte-identical、无新增漂移）并经 `specify init` 分发；相邻四点 owner 段落零改动；每条新规则定义点计数 = 1；零新机制与确认门控扫描基线 30/0 不变
- DoD-6: 范围闭合（变更集 ⊆ Expected Artifact Set ∪ 证据落点类，基线 `3152eaa21`；含 `coverage-baseline.txt` 冻结基线）；`.specify/features/128-requirements-sc-acceptance.md` / `.specify/features.md` 两载体同步；`verification.md` 逐 SC 证据 + smoke 记录 + Completion Gate 读数收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py tests/contract/test_expected_artifact_set_contract.py tests/contract/test_requirements_checker.py tests/contract/test_checker_form.py tests/contract/test_expression_gate_wiring.py tests/contract/test_expression_gates_doc.py tests/contract/test_acceptance_premises.py tests/contract/test_requirements_convention_entry_points.py tests/contract/test_flow_class_spec_declaration.py tests/contract/test_acceptance_state_machine.py tests/contract/test_decision_tension_contract.py tests/contract/test_plan_fact_impact_contract.py tests/contract/test_acceptance_schema_ownership.py tests/integration/test_expression_line_pilot.py -q` and the `comm -13` name-level diff against the implement-entry frozen baseline is empty (baseline path / baseline-slot full-suite scope / comparison form owner: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2; `--names-out` capture run form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/128-requirements-sc-acceptance/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/128-requirements-sc-acceptance/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/128-requirements-sc-acceptance/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/128-requirements-sc-acceptance/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/128-requirements-sc-acceptance/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/128-requirements-sc-acceptance/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/128-requirements-sc-acceptance/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/128-requirements-sc-acceptance/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/128-requirements-sc-acceptance/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/128-requirements-sc-acceptance/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/128-requirements-sc-acceptance/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（4 test files + 7 fixture files）+ `### Expected Artifact Set` 的 77 成员 + 证据落点类（族类一行，非 EAS 第 78 成员）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/requirements.md` | verify | T002 | verbatim re-check (read-only unless mismatch) |
| 2 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/plan.md` | verify | T001 | plan baseline; allowed-delta derives from it |
| 3 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/research.md` | verify | T001 | M-1..M-12 / D-1..D-8 / R-1..R-3 design input |
| 4 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/data-model.md` | verify | T001 | E-1..E-10 / V-1..V-5 / I-1..I-9 drive fixtures and assertions |
| 5 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md` | verify | T008, T009, T010, T011, T014, T031 | C-101..C-109 green-point partition |
| 6 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md` | verify | T015, T016, T018 | C-201..C-206 green-point partition |
| 7 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md` | verify | T019, T020, T021, T022, T023, T024, T026, T027, T028 | C-301..C-309 green-point partition |
| 8 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md` | verify | T002, T029, T030, T032, T033, T034, T035, T036, T037, T038 | C-401..C-410 green-point partition |
| 9 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/quickstart.md` | verify | T039 | Scenarios 1-5 rehearsal writes test-evidence/quickstart-run.md |
| 10 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/feature-ref.md` | verify | T003, T008, T026 | FR->clause and SC->evidence map |
| 11 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/tasks.md` | verify | T042, T044 | tasks-stage artifact; consumed and state-updated by implement |
| 12 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/verification.md` | produce | T007, T043, T044 | red-run record, SC blocks, smoke record, Completion Gate readings |
| 13 | expected-artifact | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` | update | T040 | checklist notes refreshed with implement gate readings |
| 14 | expected-artifact | `templates/requirements-template.md` | update | T008, T016, T024 | three sections; class-scoped SC comment; SC citation guidance |
| 15 | expected-artifact | `.specify/templates/requirements-template.md` | update | T013, T017 | mirror generated by sync-mirrors.py --write |
| 16 | expected-artifact | `templates/plan-template.md` | update | T021 | new trailing H2 Success Criteria Acceptance Coverage |
| 17 | expected-artifact | `.specify/templates/plan-template.md` | update | T025 | mirror generated by sync-mirrors.py --write |
| 18 | expected-artifact | `shared/guidelines/requirements-guidelines.md` | update | T010, T015, T016, T024 | Section Contract; exception owner section; consumer wording; SC citation rule |
| 19 | expected-artifact | `.specify/shared/guidelines/requirements-guidelines.md` | update | T013, T017 | mirror generated by sync-mirrors.py --write |
| 20 | expected-artifact | `shared/workflow/acceptance-hardening.md` | update | T019 | Success Criteria Acceptance Coverage semantics owner |
| 21 | expected-artifact | `.specify/shared/workflow/acceptance-hardening.md` | update | T025 | mirror generated by sync-mirrors.py --write |
| 22 | expected-artifact | `shared/workflow/expression-gates.md` | update | T009, T022 | G-req-clarity seven labels; G-plan-fact pointer |
| 23 | expected-artifact | `.specify/shared/workflow/expression-gates.md` | update | T013, T025 | mirror generated by sync-mirrors.py --write |
| 24 | expected-artifact | `shared/declarations/facts/driver-gate-roster.yaml` | update | T022 | checks += sc-acceptance-coverage (not strict_exempt) |
| 25 | expected-artifact | `.specify/shared/declarations/facts/driver-gate-roster.yaml` | update | T025 | mirror generated by sync-mirrors.py --write |
| 26 | expected-artifact | `skills/internal/create-requirements/SKILL.md` | update | T011, T016 | three-section wiring; step 11 class-scoped wording |
| 27 | expected-artifact | `.specify/skills/internal/create-requirements/SKILL.md` | update | T013, T017 | mirror generated by sync-mirrors.py --write |
| 28 | expected-artifact | `skills/internal/create-plan/SKILL.md` | update | T023 | Step 5 finalization: coverage section + plan gate run |
| 29 | expected-artifact | `.specify/skills/internal/create-plan/SKILL.md` | update | T025 | mirror generated by sync-mirrors.py --write |
| 30 | expected-artifact | `docs/reference/commands/requirements.md` | update | T011, T016 | section list; class-scoped SC wording |
| 31 | expected-artifact | `scripts/python/validate-requirements.py` | update | T009 | assumptions-required label (seventh) |
| 32 | expected-artifact | `.specify/scripts/python/validate-requirements.py` | update | T013 | mirror generated by sync-mirrors.py --write |
| 33 | expected-artifact | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | update | T020 | sc-acceptance-coverage plan-stage check |
| 34 | expected-artifact | `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` | update | T025 | mirror generated by sync-mirrors.py --write |
| 35 | expected-artifact | `tests/contract/test_requirements_sections_contract.py` | produce | T003 | new contract module (sections/validator/wiring) |
| 36 | expected-artifact | `tests/contract/test_tech_agnostic_exception_contract.py` | produce | T004 | new contract module (exception/consumer/samples) |
| 37 | expected-artifact | `tests/contract/test_sc_acceptance_gate_contract.py` | produce | T005 | new contract module (gate matrix + wiring) |
| 38 | expected-artifact | `tests/contract/test_requirements_sc_scope_contract.py` | produce | T006 | new contract module (scope/adjacent/owner/distribution) |
| 39 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md` | produce | T003 | new validator fixture |
| 40 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md` | produce | T003 | new validator fixture |
| 41 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md` | produce | T003 | new validator fixture |
| 42 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md` | produce | T003 | new validator fixture |
| 43 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md` | produce | T003 | new validator fixture |
| 44 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md` | produce | T003 | new validator fixture |
| 45 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/requirements.md` | produce | T005 | new gate fixture pair member |
| 46 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/plan.md` | produce | T005 | new gate fixture pair member |
| 47 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/requirements.md` | produce | T005 | new gate fixture pair member |
| 48 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/plan.md` | produce | T005 | new gate fixture pair member |
| 49 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/missing-sc/requirements.md` | produce | T005 | new gate fixture pair member |
| 50 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/missing-sc/plan.md` | produce | T005 | new gate fixture pair member |
| 51 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/requirements.md` | produce | T005 | new gate fixture pair member |
| 52 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/plan.md` | produce | T005 | new gate fixture pair member |
| 53 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/requirements.md` | produce | T005 | new gate fixture pair member |
| 54 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/plan.md` | produce | T005 | new gate fixture pair member |
| 55 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/requirements.md` | produce | T005 | new gate fixture pair member |
| 56 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/plan.md` | produce | T005 | new gate fixture pair member |
| 57 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/requirements.md` | produce | T005 | new gate fixture pair member |
| 58 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/plan.md` | produce | T005 | new gate fixture pair member |
| 59 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/prose-only/requirements.md` | produce | T005 | new gate fixture pair member |
| 60 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/prose-only/plan.md` | produce | T005 | new gate fixture pair member |
| 61 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/no-sc/requirements.md` | produce | T005 | new gate fixture pair member |
| 62 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/gate/no-sc/plan.md` | produce | T005 | new gate fixture pair member |
| 63 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md` | produce | T004 | new class sample fixture |
| 64 | expected-artifact | `tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md` | produce | T004 | new class sample fixture |
| 65 | expected-artifact | `tests/fixtures/acceptance-hardening/positive/plan.md` | update | T027 | append valid coverage section |
| 66 | expected-artifact | `tests/fixtures/acceptance-hardening/inherited-clean/plan.md` | update | T027 | append valid coverage section |
| 67 | expected-artifact | `tests/fixtures/acceptance-hardening/inherited-mutation/plan.md` | update | T027 | append valid coverage section |
| 68 | expected-artifact | `tests/fixtures/acceptance-hardening/premise-mutation/plan.md` | update | T027 | append valid coverage section |
| 69 | expected-artifact | `tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md` | update | T027 | append valid coverage section |
| 70 | expected-artifact | `tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md` | update | T027 | append valid coverage section |
| 71 | expected-artifact | `tests/fixtures/expression_line/requirements.md` | update | T012 | add non-empty Assumptions section |
| 72 | affected-pinned-test | `tests/contract/test_expected_artifact_set_contract.py` | execute re-pin | T033 | F7/F7b: PLAN_H2_SEQUENCE 11 -> 12 |
| 73 | affected-pinned-test | `tests/contract/test_requirements_checker.py` | execute re-pin | T033 | F5/F6/F9: REQUIREMENTS_CHECKS + 053 exemption + inline fixtures |
| 74 | affected-pinned-test | `tests/contract/test_checker_form.py` | execute re-pin | T033 | F6: 053 label exemption set adds assumptions-required |
| 75 | affected-pinned-test | `tests/contract/test_expression_gate_wiring.py` | execute re-pin | T027 | F10: _wired_fixture adds coverage link; strength unchanged |
| 76 | expected-artifact | `.specify/features/128-requirements-sc-acceptance.md` | update | T045 | lifecycle carrier synced; tasks note landed at tasks stage |
| 77 | expected-artifact | `.specify/features.md` | update | T045 | 128 row synced; tasks note landed at tasks stage |
| 78 | evidence-sink (class) | `.specify/specs/128-requirements-sc-acceptance/test-evidence/` 路径族（+ spec 根 `coverage-baseline.txt`、`baseline-failed.txt`） | produce | T001, T002, T007, T012, T014, T018, T026, T028, T029, T030, T031, T032, T034, T035, T036, T037, T038, T039, T040, T041, T042, T043, T044 | plan 证据落点类：不属 EAS 成员；`coverage-baseline.txt` 为 tasks 阶段固定冻结基线；`baseline-failed.txt` 为 FR-019 冻结基线 / 两槽位测试预算名单（efficiency-model §2） |

- **Fact Impact Sweep**: 4 个 affected 测试文件与 7 个 fixture 更新已全部映射到 T012 / T027 / T033 的对应行；其余 coincidental 命中不改动。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 tasks/plan 阶段已落盘、implement 只消费或复验的成员（与 125 先例同形的窄扩展）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NNN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-16)

```text
$ grep -c "^## " templates/requirements-template.md
6
$ grep -c "^## " templates/plan-template.md
11
$ grep -n "^LABELS" -A 1 scripts/python/validate-requirements.py
79:LABELS = ("id-contiguous", "doc-order", "ref-resolvable", "marker-count", "dup-id",
80-          "path-marker")
$ python3 -c "import re;t=open('shared/declarations/facts/driver-gate-roster.yaml').read();print(len(re.findall(r'^    - ', t.split('severities:')[0], re.M)))"
7
$ grep -n "^PLAN_H2_SEQUENCE = \[" tests/contract/test_expected_artifact_set_contract.py
31:PLAN_H2_SEQUENCE = [
$ grep -n "^REQUIREMENTS_CHECKS = {" tests/contract/test_requirements_checker.py
47:REQUIREMENTS_CHECKS = {
$ python3 - <<'PY'  # pin entry counts
PLAN_H2_SEQUENCE entries: 11
REQUIREMENTS_CHECKS entries: 6
PY
$ grep -rn "\"path-marker\"}" tests/contract/test_requirements_checker.py tests/contract/test_checker_form.py
tests/contract/test_requirements_checker.py:59:REQUIREMENTS_CHECKS_053 = REQUIREMENTS_CHECKS - {"path-marker"}
tests/contract/test_checker_form.py:313:    for label in VR_CHECKS - {"path-marker"}:
$ grep -n "SC-001" tests/contract/test_expression_gate_wiring.py | head -3
504:        "- **SC-001**: first criterion.\n"
$ python3 - <<'PY'  # declared-class Assumptions census (strip HTML comments + fences; H2/H3 heading)
declared=49 with_non_empty_assumptions=49 missing=[] empty=[]
PY
$ python3 scripts/python/sync-mirrors.py --check | tail -n 1
ok    shared/ == .specify/shared/ (140 files, byte-identical)
$ python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance
unit_id: spec:128-requirements-sc-acceptance
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
```

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 编辑前冻结基线、委托原文复验与证据落点就绪；两条 Setup 行读写互不相交（写目标各异）。

- [X] T001 [P] Record edit-before baseline measurements in `.specify/specs/128-requirements-sc-acceptance/test-evidence/pre-change-measurements.md`: re-run and paste command + full output + 2026-12-16 date for template H2 counts (`grep -c '^## ' templates/requirements-template.md` -> 6; `templates/plan-template.md` -> 11), validator `LABELS` six labels (lines 79-80), roster checks seven, `PLAN_H2_SEQUENCE` 11 entries (line 31), `REQUIREMENTS_CHECKS` six labels (line 47), exemption pins (`test_requirements_checker.py:59`, `test_checker_form.py:313`), inline wired fixture `SC-001` line (`test_expression_gate_wiring.py:504`), declared-class corpus census (`declared=49 with_non_empty_assumptions=49 missing=[] empty=[]`), `python3 scripts/python/sync-mirrors.py --check` zero drift, `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 30 blocking gates / 0 violations, and `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance` -> execution / declaration; the failure-name baseline path, baseline-slot full-suite scope and name-level comparison form stay owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2, and the `--names-out` capture run form stays owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-019、FR-022; 验证：file exists with commands, outputs and 2026-12-16 date
- [X] T002 [P] Re-verify the commission Input verbatim against the dispatch brief §1 and record the character-level comparison in `.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check-implement.txt` (user authorization 60 chars + backlog 390 211 chars + backlog 385 306 chars; assert all present, rc 0); `.specify/specs/128-requirements-sc-acceptance/requirements.md` is read-only unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001、SC-006，[green: contracts/scope-and-containment.contract.md#C-401]

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 4 个契约守卫模块与 26 个新 fixture 是全部内容编辑的阻塞前提（先红后绿；守卫对尚未存在的模板三节、owner 节、validator 标签与 plan 门禁判红）。

**⚠️ CRITICAL**: 任何实现或内容编辑（T008 起）MUST NOT 先于 T007 的红跑发生。

- [X] T003 [P] Author the new contract module `tests/contract/test_requirements_sections_contract.py` and its fixture tree `tests/fixtures/requirements-sc-acceptance/sections/` (valid-declared.md, missing-assumptions.md, empty-assumptions.md, none-assumptions.md, h3-assumptions.md, legacy-undeclared.md): deterministic, CPython >=3.8 stdlib only, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/requirements-template-sections.contract.md C-101…C-109 — template carries the three sections between `## Success Criteria` and `## Shared Strings` in order STR-001 / STR-002 / STR-003 with author-guidance comments and mirror parity (assert against `templates/requirements-template.md` read-only and `.specify/templates/requirements-template.md` read-only), validator red/green on declared-class fixtures (missing/empty fail naming the section; valid/None/H3 pass; legacy undeclared exempt), `LABELS`/docstring/`REQUIREMENTS_CHECKS` pin consistency, Open Questions and Architecture checklist/guideline assertions, `skills/internal/create-requirements/SKILL.md` (read-only assertion target) and `docs/reference/commands/requirements.md` (read-only assertion target) wiring assertions, declared-class corpus re-run helper; MUST NOT modify or weaken existing tests — 承载 FR-002、FR-003、FR-004、FR-005、FR-006、FR-007; 验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_requirements_sections_contract.py` (rc 0)
- [X] T004 [P] Author the new contract module `tests/contract/test_tech_agnostic_exception_contract.py` and its two sample fixtures `tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md` and `tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/tech-agnostic-exception.contract.md C-201…C-206 — owner section `## Technology-Agnostic Exception (类作用域例外)` exists in `shared/guidelines/requirements-guidelines.md` (read-only assertion target) with class scope (expression strict; execution MAY name technical carriers only on the machine-observable acceptance surface and MUST still state a measurable result) and three boundary conditions, mirror byte-identical, consumer surfaces (`templates/requirements-template.md` read-only, `skills/internal/create-requirements/SKILL.md` read-only, `docs/reference/commands/requirements.md` read-only, guidelines checklist / Quick Rules / For AI Generation / Success Criteria Guidelines) carry class-scoped wording or resolvable owner pointers with no unconditional contradiction, sample judgments recorded (execution sample passes, expression sample fails per checklist), class lookup via `scripts/python/flow-class-check.py --action lookup` reads the declaration line only; MUST NOT modify or weaken existing tests — 承载 FR-008、FR-009、FR-010; 验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_tech_agnostic_exception_contract.py` (rc 0)
- [X] T005 [P] Author the new contract module `tests/contract/test_sc_acceptance_gate_contract.py` and its 9 gate fixture pairs under `tests/fixtures/requirements-sc-acceptance/gate/` (covered-source-b, covered-source-a, missing-sc, unknown-sc, empty-scenario, empty-evidence, duplicate-invalid, prose-only, no-sc — each pair: `requirements.md` read-only, `plan.md` read-only): deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/sc-acceptance-coverage-gate.contract.md C-301…C-309 — full-coverage pass via source (a) and source (b) (source (b) scenario cell carrying a valid locator: `US<n> 场景 <m>` resolving to an existing `### User Story <n>` heading, or a plan-level Given/When/Then scenario with `Given`, `When`, `Then` in order), missing SC fails naming that SC id, undefined SC reference fails, empty scenario cell and empty verification/evidence cell fail naming the SC, non-empty scenario cell not pointing to a valid acceptance scenario fails naming the SC (proved by the `duplicate-invalid` fixture: one valid row beside a row whose non-empty scenario cell carries no valid locator), duplicate rows with one invalid row fail, prose-only mention not a link, no-SC definitions pass with zero uncovered, repeated-run determinism, execution and expression plans both judged, template section/columns/position assertions against `templates/plan-template.md` (read-only), roster and operator-row assertions against `shared/declarations/facts/driver-gate-roster.yaml` (read-only) and `shared/workflow/expression-gates.md` (read-only), `skills/internal/create-plan/SKILL.md` (read-only) Step 5 assertion and § Phase 1 zero-change assertion, gate invocation form `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir tests/fixtures/requirements-sc-acceptance/gate/<case> --stage plan --repo .`; MUST NOT modify or weaken existing tests — 承载 FR-011、FR-012、FR-013、FR-014、FR-015、FR-016; 验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_sc_acceptance_gate_contract.py` (rc 0)
- [X] T006 [P] Author the new contract module `tests/contract/test_requirements_sc_scope_contract.py`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/scope-and-containment.contract.md C-401…C-410 — verbatim Input comparison helper, adjacent four points zero-change anchors (`skills/internal/create-plan/SKILL.md` read-only § Phase 1, `skills/internal/analyze-artifacts/SKILL.md` read-only line 43 + `references/validation-and-report.md` read-only, `shared/constants/clarify-taxonomy.md` read-only line 95, `skills/internal/manage-constitution/SKILL.md` read-only § Step 4), single-owner definition-point count = 1 and pointer resolution, mirror/`sync-mirrors.py` and `run-tests.sh` invocation-form interface assertions (against each script's own `--help`), fresh-init template distribution assertion shape, zero-new-mechanism structural search, existing owner body zero-rewrite assertions (exceptions: designated added sections, pointer additions, and the C-205 designated consumer-surface line rewrites limited to FR-009 listed files and lines), closed-set-claim five elements on `plan.md` (read-only); MUST NOT modify or weaken existing tests — 承载 FR-016、FR-017、FR-018、FR-019、FR-020、FR-021、FR-022; 验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_requirements_sc_scope_contract.py` (rc 0)
- [X] T007 [blockedBy: T003,T004,T005,T006] Red run before any implementation or content edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py` on the tree where the templates, owner sections, validator label and plan gate check are still absent, capture command + complete output + exit status once into `.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/128-requirements-sc-acceptance/verification.md` and the same run record into `.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-evidence.md` pointing at the capture file — 承载 FR-007、FR-010、FR-015、FR-019

---

## Phase 3: User Story 1 - requirements 模板补齐三节并在工作流/校验中定地位 (Priority: P1) 🎯 MVP

**Goal**: `templates/requirements-template.md` 新增 `[[STR-001]]` / `[[STR-002]]` / `[[STR-003]]` 三节与作者指引；`validate-requirements.py` 新标签 `assumptions-required` 判定声明类 spec 的必填假设（legacy 豁免）；owner 页 / 清单 / 技能 / 文档接线到单一定义点。

**Independent Test**: 模板与镜像含三节与指引/顺序；对 sections fixtures 运行 `validate-requirements.py` 缺/空判红点名、合规与 `None` 与 H3 判绿、legacy 豁免；契约模块转绿。

- [X] T008 [US1] [blockedBy: T007] Author the three missing sections in `templates/requirements-template.md`: insert `## Assumptions` ([[STR-001]]), `## Open Questions` ([[STR-002]]), `## Architecture` ([[STR-003]]) in that order between `## Success Criteria` and `## Shared Strings`; each section carries a directly-following author-guidance HTML comment stating status (Assumptions mandatory for declared-class specs; Open Questions optional non-blocking; Architecture optional requirement-level context), item form (Assumptions: at least one non-empty item or explicit `None`; Open Questions: stable `Q-NN` id + disposition `deferred` with owner/timing or `resolved` pointing to `## Clarifications`; Architecture: actors/components/boundaries/interfaces/data flow/constraints, MUST NOT define or duplicate FR/SC, detailed design belongs to plan) and relation to existing sections; no real content prefilled; existing section headings and order byte-preserved; guidance comments contain no criteria table or how-to-decide wording (see `tests/contract/test_flow_class_spec_declaration.py` read-only template assertions) — 承载 FR-002、FR-003、FR-004、FR-005，[green: contracts/requirements-template-sections.contract.md#C-101] [green: contracts/requirements-template-sections.contract.md#C-102]
- [X] T009 [US1] [blockedBy: T007] Extend `scripts/python/validate-requirements.py` with the seventh deterministic label `assumptions-required`: append it to `LABELS` and the module docstring label enumeration (keep the existing two-space indent shape); detect a section at H2 or H3 whose heading text starts with `Assumptions`, body running to the next same-or-higher heading; strip HTML comments and fenced code blocks; pass when an explicit `None` (optionally list-prefixed) or any non-empty content line remains, fail with a finding naming the section when missing/empty/no content without `None`; scope the judgement to specs whose header declares `**Flow Class**` (same declaration predicate as `path-marker`, declaration line only; undeclared legacy specs exempt); existing six checks unchanged; update `shared/workflow/expression-gates.md` `G-req-clarity` row to seven structural checks naming the new label (no other owner-table edits); docstring and see `tests/contract/test_requirements_checker.py` read-only pin maintained in same trip at T033 — 承载 FR-003、FR-007、FR-021，[green: contracts/requirements-template-sections.contract.md#C-103] [green: contracts/requirements-template-sections.contract.md#C-104]
- [X] T010 [US1] [blockedBy: T008] Author the three-section rules owner section and checklist items in `shared/guidelines/requirements-guidelines.md`: add `## Section Contract (三节契约)` as the single rule-body owner for the three sections (status, body rule, deterministic label mapping: Assumptions mandatory with `assumptions-required`; Open Questions optional non-blocking only with `Q-NN` + disposition and blocking ambiguity keeping the `[NEEDS CLARIFICATION:` marker, no new validator label; Architecture optional requirement-level context, MUST NOT define or duplicate FR/SC, detailed design belongs to plan, no validator label); wire Section Requirements / Create Spec Quality Checklist (add checklist item: Open Questions carries no blocking item and every entry has a disposition; add Architecture item: every assertion traces to an FR, SC or explicit constraint and plan references rather than repeats) / Quick Rules / For AI Generation to reflect the three sections with pointers only (no rule-body duplication elsewhere; preserve existing pinned step phrases) — 承载 FR-004、FR-005、FR-006、FR-017，[green: contracts/requirements-template-sections.contract.md#C-105] [green: contracts/requirements-template-sections.contract.md#C-106]
- [X] T011 [US1] [blockedBy: T008,T010] Wire the three sections into workflow and docs: `skills/internal/create-requirements/SKILL.md` generation and validation steps reflect the three sections and point to the owner section (preserve pinned assertions: see `tests/contract/test_requirements_convention_entry_points.py` read-only, see `tests/contract/test_flow_class_spec_declaration.py` read-only and see `tests/contract/test_acceptance_state_machine.py` read-only); `docs/reference/commands/requirements.md` section list adds Assumptions / Open Questions / Architecture with status and owner pointer; pointer-not-copy (no rule tables or boundary lists duplicated) — 承载 FR-006、FR-017，[green: contracts/requirements-template-sections.contract.md#C-107]
- [X] T012 [US1] [blockedBy: T009] Fixture compatibility for the new validator label: add a non-empty `## Assumptions` section to `tests/fixtures/expression_line/requirements.md` (declares `**Flow Class**: expression`) so `tests/integration/test_expression_line_pilot.py` S2 stays green without weakening assertions; no other existing fixture requirements.md changed — 承载 FR-003、FR-022
- [X] T013 [US1] [blockedBy: T008,T009,T010,T011,T012] Generate US1 mirrors with `python3 scripts/python/sync-mirrors.py --write --only templates --only shared --only skills/internal --only scripts` covering the sources edited in US1 (`templates/requirements-template.md`, `shared/guidelines/requirements-guidelines.md`, `shared/workflow/expression-gates.md`, `skills/internal/create-requirements/SKILL.md`, `scripts/python/validate-requirements.py`) — 承载 FR-018
- [X] T014 [US1] [blockedBy: T013] Verify US1 green: run `python3 scripts/python/sync-mirrors.py --check` (no NEW drift against T001 baseline) and `cmp` byte-identical for mirror obligations rows 1, 3, 7, 10 (`templates/requirements-template.md` against `.specify/templates/requirements-template.md`, `shared/guidelines/requirements-guidelines.md` against `.specify/shared/guidelines/requirements-guidelines.md`, `skills/internal/create-requirements/SKILL.md` against `.specify/skills/internal/create-requirements/SKILL.md`, `scripts/python/validate-requirements.py` against `.specify/scripts/python/validate-requirements.py`); run `tests/contract/test_requirements_sections_contract.py` via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py -q` and confirm validator red/green fixtures, template structure, pin and wiring assertions pass; record output in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us1-guard-run.txt` — 承载 FR-002、FR-003、FR-004、FR-005、FR-006、FR-007、SC-001，[green: contracts/requirements-template-sections.contract.md#C-108]

**Checkpoint**: US1 独立可验——模板三节与 validator 标签在位、consumer 接线成立、契约模块转绿。

---

## Phase 4: User Story 2 - technology-agnostic 例外按类声明且消费面一致 (Priority: P1)

**Goal**: 唯一 owner `shared/guidelines/requirements-guidelines.md` 新增 `## Technology-Agnostic Exception (类作用域例外)` 与三边界条件；全部消费面无未限定矛盾绝对表述、以类作用域措辞或 owner 指针表达。

**Independent Test**: owner 例外节含类作用域与三边界条件；消费面文本/指针断言通过；execution 样例通过、expression 样例不通过；class lookup 只读声明行。

- [X] T015 [US2] [blockedBy: T007,T010] Author the technology-agnostic exception owner section in `shared/guidelines/requirements-guidelines.md`: add `## Technology-Agnostic Exception (类作用域例外)` as the single rule-body definition point; state class scope — `expression` strictly technology-agnostic (FR/SC MUST NOT name languages, frameworks, databases, internal APIs or other implementation details); `execution` MAY name technical carriers (path, script/command, protocol/schema, tool/version, reproducible command) only when the carrier belongs to the machine-observable acceptance surface and removing it makes the criterion undecidable, and execution MUST still state a measurable result; state the three boundary conditions (1) resolved class is `execution`, (2) the technical token belongs to the acceptance surface not internal implementation design (data model/algorithms/module internals belong to plan), (3) the token is necessary for decidability; class switch reads only the header `**Flow Class**` declaration via `scripts/python/flow-class-check.py --action lookup` and `shared/definitions/flow-class-definitions.md` (undeclared defaults to `execution` with the existing marker; never inferred from content; declaration change re-baselines requirements gates); pointer-not-copy — 承载 FR-008、FR-017，[green: contracts/tech-agnostic-exception.contract.md#C-201] [green: contracts/tech-agnostic-exception.contract.md#C-202] [green: contracts/tech-agnostic-exception.contract.md#C-203] [green: contracts/tech-agnostic-exception.contract.md#C-204]
- [X] T016 [US2] [blockedBy: T008,T015] Remove unconditional technology-agnostic contradictions at the designated consumer surfaces, rewriting to class-scoped wording plus owner pointer (no copying of the three boundary conditions): `templates/requirements-template.md` Success Criteria comment (line 138), `skills/internal/create-requirements/SKILL.md` step 11 (line 119), `shared/guidelines/requirements-guidelines.md` checklist three lines (22 / 33 / 44) and Quick Rules / For AI Generation / Success Criteria Guidelines (lines 134-150), `docs/reference/commands/requirements.md` (lines 39 / 70); no unconditional "all SC technology-agnostic" sentence remains; pointers resolve to the owner exception section; preserve existing pinned assertions — 承载 FR-009、FR-022，[green: contracts/tech-agnostic-exception.contract.md#C-205]
- [X] T017 [US2] [blockedBy: T015,T016] Generate US2 mirrors with `python3 scripts/python/sync-mirrors.py --write --only templates --only shared --only skills/internal` covering the re-edited sources (`templates/requirements-template.md`, `shared/guidelines/requirements-guidelines.md`, `skills/internal/create-requirements/SKILL.md`) — 承载 FR-018
- [X] T018 [US2] [blockedBy: T017] Verify US2 green: `python3 scripts/python/sync-mirrors.py --check` no NEW drift and `cmp` byte-identical for mirror obligations rows 1, 3, 7; run `tests/contract/test_tech_agnostic_exception_contract.py` via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_tech_agnostic_exception_contract.py -q`; confirm owner section class scope + three boundary conditions, consumer surfaces carry no unconditional contradiction and resolvable pointers, execution sample passes and expression sample fails per the checklist judgment record, and class lookup reads the declaration via `python3 scripts/python/flow-class-check.py --action lookup` (never content inference); record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us2-guard-run.txt` — 承载 FR-008、FR-009、FR-010、SC-002，[green: contracts/tech-agnostic-exception.contract.md#C-206]

**Checkpoint**: US2 独立可验——例外 owner 节与三边界在位、消费面一致、两类样例判定成立、契约模块转绿。

---

## Phase 5: User Story 3 - SC→acceptance scenario 计划门 (Priority: P1)

**Goal**: `templates/plan-template.md` 新增末位 `## Success Criteria Acceptance Coverage`；`pre-analyze-check.py --stage plan` 实现 `sc-acceptance-coverage` 检查并经 roster 声明；语义 owner 与 requirements 侧支持就位；既有 plan 阶段 fixture 同趟补齐。

**Independent Test**: 对 gate fixture 矩阵运行 plan 门禁——全/缺/未定义/空场景/空证据/重复/仅散文/无 SC 判决与点名正确；同输入同判决；两类 plan 均判；契约模块转绿。

- [X] T019 [US3] [blockedBy: T007] Author the coverage semantics owner section in `shared/workflow/acceptance-hardening.md`: add `## Success Criteria Acceptance Coverage` as the single semantics owner — every `SC-NNN` defined in `requirements.md` needs at least one coverage link: source (a) a scenario item line inside a requirements `**Acceptance Scenarios**` block that explicitly references the `SC-NNN`, or source (b) a valid row of the plan `## Success Criteria Acceptance Coverage` table naming the `SC-NNN` with a valid scenario cell and a non-empty verification path/evidence cell; a scenario cell is valid when non-empty and it points to a valid acceptance scenario, decidably defined as either (i) a requirements scenario locator matching `US(\d+)\s*场景\s*\d+` whose `US<n>` resolves to an existing `### User Story <n>` heading in requirements.md, or (ii) a plan-level Given/When/Then scenario containing the three whole-word markers `Given`, `When`, `Then` in order (case-insensitive); an empty cell or a non-empty cell matching neither form is an invalid row; prose-only mention is not a link; duplicate rows for one SC are all judged and one invalid row fails; no SC definitions yields zero uncovered items; deterministic, rerunnable, no network, no model judgement, class-neutral (execution and expression alike) — 承载 FR-011、FR-017，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-301]
- [X] T020 [US3] [blockedBy: T019] Implement the deterministic `sc-acceptance-coverage` check in the existing `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` at the plan stage (`--stage plan`, existing `G-plan-fact` call point; no new operator row, command, service or second gate script): parse requirements `SC-NNN` definition rows (`^- \*\*SC-(\d{3})\*\*:`), collect source (a) scenario item lines inside `**Acceptance Scenarios**` blocks and source (b) rows of the first table in the plan `## Success Criteria Acceptance Coverage` section with positional columns SC / Acceptance scenario / Verification path / evidence; a row is valid only for a defined SC with a valid scenario cell and a non-empty verification/evidence cell (blank cell set `""`, `-`, `--`, `—`, `–`); a scenario cell is valid only when non-empty and pointing to a valid acceptance scenario — matching `US(\d+)\s*场景\s*\d+` with each `US<n>` resolving to a `### User Story <n>` heading in requirements.md, or containing the whole-word markers `Given`, `When`, `Then` in order (case-insensitive); any uncovered SC, undefined SC reference, empty scenario cell, non-empty scenario cell failing the valid-scenario-locator predicate, or empty verification/evidence cell is a blocking error finding naming the specific SC id; no `flow_class` branch; existing checks unchanged — 承载 FR-011、FR-012、FR-015，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-302]
- [X] T021 [US3] [blockedBy: T007] Add the mandatory mapping section to `templates/plan-template.md`: append exactly one H2 `## Success Criteria Acceptance Coverage` as the last H2 after `## Phase 1: Design Artifacts Summary` (protect existing adjacency pins Constitution Check -> Decision Tensions -> Project Structure -> Fact Impact Sweep); table header columns exactly `SC` / `Acceptance scenario` / `Verification path / evidence`; guidance states the mapping derives from the requirements SC definitions, MUST NOT redefine SCs, states the scenario cell MUST point to a valid acceptance scenario (requirements scenario locator `US<n> 场景 <m>` or plan-level Given/When/Then, predicate per C-301), MUST be filled before plan finalization and judged by the gate, and requires running `pre-analyze-check.py --stage plan` before finalization with the reading reported; template text carries no owner-exported distinctive domain literal (`in-scope` / `verified` / `resolved` etc.) — 承载 FR-012、FR-014、FR-017，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-303]
- [X] T022 [US3] [blockedBy: T020,T021] Extend the declaration roster and operator owner row: append `sc-acceptance-coverage` to `statement.checks` in `shared/declarations/facts/driver-gate-roster.yaml` (blocking; MUST NOT enter `strict_exempt`; `stages` and `severities` unchanged); update the `G-plan-fact` row of `shared/workflow/expression-gates.md` with a pointer to the coverage semantics owner (`shared/workflow/acceptance-hardening.md` § Success Criteria Acceptance Coverage) and to the check-name roster, without copying the check-name list and without adding a stage operator row — 承载 FR-014、FR-017，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-304]
- [X] T023 [US3] [blockedBy: T021] Update `skills/internal/create-plan/SKILL.md` Step 5 finalization checklist: require filling `## Success Criteria Acceptance Coverage` and running `pre-analyze-check.py --stage plan` before finalization and reporting the reading; the edit MUST land in the existing Step 5 finalization text and MUST NOT modify the `§ Phase 1` paragraphs (adjacent point 1 zero change) — 承载 FR-014、FR-016，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-305]
- [X] T024 [US3] [blockedBy: T008,T010] Requirements-side SC citation support: update the `## User Scenarios & Testing` / Acceptance Scenarios guidance in `templates/requirements-template.md` and the matching rule in `shared/guidelines/requirements-guidelines.md` to require scenario lines to explicitly reference the covered `SC-NNN` (criterion carrier) while keeping Given/When/Then structure and to explain how the plan coverage gate consumes these links; confirm existing `validate-requirements.py` `ref-resolvable` continues to cover SC references in scenarios (no code change; assertion in guard test) — 承载 FR-013、FR-017，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-306]
- [X] T025 [US3] [blockedBy: T019,T020,T021,T022,T023,T024] Generate US3 mirrors with `python3 scripts/python/sync-mirrors.py --write --only templates --only shared --only skills/internal --only skills/external` covering `templates/plan-template.md`, `shared/workflow/acceptance-hardening.md`, `shared/workflow/expression-gates.md`, `shared/declarations/facts/driver-gate-roster.yaml`, `skills/internal/create-plan/SKILL.md`, `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` (plus re-touched US1/US2 sources through templates / shared / skills-internal) — 承载 FR-018
- [X] T026 [US3] [blockedBy: T025] Verify US3 green: `python3 scripts/python/sync-mirrors.py --check` no NEW drift and `cmp` byte-identical for mirror obligations rows 2, 4, 5, 6, 8, 9 (`templates/plan-template.md`, `shared/workflow/acceptance-hardening.md`, `shared/workflow/expression-gates.md`, `shared/declarations/facts/driver-gate-roster.yaml`, `skills/internal/create-plan/SKILL.md`, `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` against their mirrors); run `tests/contract/test_sc_acceptance_gate_contract.py` via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_sc_acceptance_gate_contract.py -q`; confirm the gate matrix through `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir tests/fixtures/requirements-sc-acceptance/gate/<case> --stage plan --repo .` — covered via source (a) and (b) pass, missing SC names it, undefined SC fails, empty scenario and empty evidence fail naming the SC, non-empty scenario cell with no valid scenario locator fails naming the SC (the `duplicate-invalid` invalid row), duplicate invalid row fails, prose-only mention fails, no-SC passes, repeat runs identical, execution and expression plans both judged; record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-guard-run.txt` — 承载 FR-011、FR-012、FR-013、FR-014、FR-015、SC-003，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-307]
- [X] T027 [US3] [blockedBy: T026] Fixture compatibility for existing plan-stage tests: append a valid `## Success Criteria Acceptance Coverage` section (covering both `SC-001` and `SC-002`, placed at file end away from `## Execution Premises` / `## Inherited Blockers` skeleton blocks) to `tests/fixtures/acceptance-hardening/positive/plan.md`, `tests/fixtures/acceptance-hardening/inherited-clean/plan.md`, `tests/fixtures/acceptance-hardening/inherited-mutation/plan.md`, `tests/fixtures/acceptance-hardening/premise-mutation/plan.md`, `tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md`, `tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md`; add a coverage link to the inline `_wired_fixture` requirements/plan text in `tests/contract/test_expression_gate_wiring.py` (assertion strength unchanged); old closed specs MUST NOT be rewritten — 承载 FR-015、FR-019、FR-022，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-308]
- [X] T028 [US3] [blockedBy: T027] Verify non-retroactive boundary: confirm the gate is active only for plan stages after this feature and that existing closed plan/spec directories under `.specify/specs/` (other than this feature's own spec subtree) carry zero edits — check `git diff --name-only 3152eaa21..HEAD -- .specify/specs` shows only `.specify/specs/128-requirements-sc-acceptance/`; record reading in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-non-retroactive.txt` — 承载 FR-014、FR-022，[green: contracts/sc-acceptance-coverage-gate.contract.md#C-309]

**Checkpoint**: US3 独立可验——门禁接入既有 plan 入口、fixture 矩阵与点名判决成立、既有 fixture 兼容、非追溯边界成立。

---

## Phase 6: User Story 4 - 相邻点划界、单一 owner 与零新机制 (Priority: P2)

**Goal**: 四条相邻点 owner 段落零改动；每条新规则单一 owner 定义点计数 = 1，消费面只引用指针；既有 owner 正文（除指定新增节、指针加法与 FR-009/C-205 指定的消费面行改写，逐行限于 FR-009 所列文件与行）零改写。

**Independent Test**: 相对 feature base 的四段 owner 区域 diff 为空；定义点检索计数 = 1 且指针可解析；变更集检查支持。

- [X] T029 [US4] [blockedBy: T028] Verify the four adjacent points are untouched: compare against feature base `3152eaa21` the four owner regions — `skills/internal/create-plan/SKILL.md` § Phase 1, `skills/internal/analyze-artifacts/SKILL.md` line 43 plus its `references/validation-and-report.md` rerun delta, `shared/constants/clarify-taxonomy.md` line 95, `skills/internal/manage-constitution/SKILL.md` § Step 4 — via `git diff 3152eaa21 -- <paths>` (must be empty) and section byte comparison; record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-scope-readings.txt` — 承载 FR-016、SC-004、SC-007，[green: contracts/scope-and-containment.contract.md#C-402]
- [X] T030 [US4] [blockedBy: T022,T024,T029] Verify single-owner and pointer-not-copy: for each new rule definition point (three-section contract + exception -> `shared/guidelines/requirements-guidelines.md`; coverage semantics -> `shared/workflow/acceptance-hardening.md`; gate operator/call point -> `shared/workflow/expression-gates.md`; check names -> `shared/declarations/facts/driver-gate-roster.yaml`) run definition-point search count = 1, confirm templates carry skeleton + pointer only and skills/commands/checklists/docs reference owner paths without copying rule tables or enumerations, and existing owner body is byte-unchanged except designated added sections, pointer additions, and the C-205 designated consumer-surface line rewrites (line-limited to the FR-009 listed files and lines; the sole rewrite surface); record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-osot-check.txt` — 承载 FR-017、FR-021、SC-004、SC-009，[green: contracts/scope-and-containment.contract.md#C-403]

**Checkpoint**: US4 独立可验——四条相邻点零改动、单一定义点与指针面成立。

---

## Phase 7: User Story 5 - 存量安全、受钉测试与分发 (Priority: P2)

**Goal**: 新强制假设校验对 49 份声明类 spec 零新增失败、legacy 豁免；受影响既有 pin 同趟重钉且断言不削弱；框架源镜像零新增漂移并经 `specify init` 抵达下游；零新机制与确认门控基线不变。

**Independent Test**: 49 份声明类 spec 复跑零新增失败；镜像 `--check` 零新增漂移 + `cmp`；fresh init fixture 收到两份模板；重钉后相关守卫通过；扫描基线 30/0 不变。

- [X] T031 [US5] [blockedBy: T014,T020,T024] Corpus safety re-run: run the new `python3 scripts/python/validate-requirements.py` over every declared-class spec in `.specify/specs/*/requirements.md` (all 49, including this feature) and confirm zero `assumptions-required` failures; sample an undeclared legacy requirements file to confirm no `assumptions-required` finding; confirm no existing spec directory rewritten; record command + output in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-corpus-safety.txt` — 承载 FR-003、FR-022、SC-010，[green: contracts/requirements-template-sections.contract.md#C-109]
- [X] T032 [US5] [blockedBy: T025,T031] Framework-source mirror and distribution verification: run `python3 scripts/python/sync-mirrors.py --check` (no NEW drift against T001 baseline) and `cmp` byte-identical for all touched source/mirror pairs (mirror obligations rows 1-10: templates requirements/plan templates, shared guidelines/workflows/declaration, skills internal create-requirements/create-plan, skills external pre-analyze-check, scripts validate-requirements); run a fresh `specify init` fixture in a sanctioned temp root (`.specify/.tmp/`) and confirm the updated `templates/requirements-template.md` and `templates/plan-template.md` arrive through `copy_local_templates`; record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-parity-final.txt` and `.specify/specs/128-requirements-sc-acceptance/test-evidence/distribution-check.txt` — 承载 FR-018、SC-005，[green: contracts/scope-and-containment.contract.md#C-404]
- [X] T033 [US5] [blockedBy: T014,T026] Re-pin affected existing tests in the same trip without weakening assertions: in `tests/contract/test_expected_artifact_set_contract.py` append `"## Success Criteria Acceptance Coverage",` as the 12th entry of `PLAN_H2_SEQUENCE`; in `tests/contract/test_requirements_checker.py` add `"assumptions-required"` to `REQUIREMENTS_CHECKS`, change `REQUIREMENTS_CHECKS_053 = REQUIREMENTS_CHECKS - {"path-marker", "assumptions-required"}`, and add a valid `## Assumptions` section to the inline `DECLARED_HEADER` and clean expression fixture; in `tests/contract/test_checker_form.py` change the exemption loop to `VR_CHECKS - {"path-marker", "assumptions-required"}` with a named exemption reason comment (053 artifacts not rewritten); inline fixture coverage link owned by T027 (see `tests/contract/test_expression_gate_wiring.py` read-only); keep all existing assertion strength — 承载 FR-019、FR-007、SC-005，[green: contracts/scope-and-containment.contract.md#C-405]
- [X] T034 [US5] [blockedBy: T033] Zero-new-mechanism and confirmation-gate baseline verification: structured search confirms no new daemon/service/linter/second classification data file/registry system/new `/speckit.*` command and that the gate reuses the existing plan entry and declaration layer; run `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` and confirm 30 blocking gates / 0 violations unchanged (zero new blocking patterns from added/modified text; no non-destructive blocking confirmation); record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/zero-new-mechanism.txt` — 承载 FR-020、FR-021、SC-008，[green: contracts/scope-and-containment.contract.md#C-406]

**Checkpoint**: US5 独立可验——存量零回退、镜像与分发到达下游、重钉完成、零新机制基线不变。

---

## Phase 8: User Story 6 - 委托保真、范围闭合与写作合规 (Priority: P2)

**Goal**: 委托原文逐字保留（T002 认领）；变更集相对基线只在声明的 Expected Artifact Set 与证据落点类内变化；新增规范正文与声明遵守写作与 Closed-Set Claims 纪律；plan 阶段边界成立。

**Independent Test**: 变更集逐路径归类违规计数 = 0；SC-007 五要件成立；写作扫描与占位符/标记状态合规；plan 阶段提交只含设计制品与证据。

- [X] T035 [US6] [blockedBy: T034] Writing and declaration compliance audit: verify added/modified normative text satisfies bilingual expression, user-facing comprehension, Grounded Naming, Closed-Set Claims five elements, temporary-directory and gitignore discipline (no unignored scratch); confirm no unexpanded placeholders and no active `[NEEDS CLARIFICATION:` markers (`validate-requirements.py` marker-count pass; placeholder scan), and zero undefined aggregate phrases; record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-writing-compliance.txt` — 承载 FR-021、SC-008、SC-009，[green: contracts/scope-and-containment.contract.md#C-407]
- [X] T036 [US6] [blockedBy: T032,T033,T035] Scope closure audit (closed-set-claims): compute the change set from feature base `3152eaa216f281b881e5df14ca68180fac3e142c` (`git diff --name-only 3152eaa21..HEAD` union untracked via `git status --porcelain`), classify every path as Expected Artifact Set member / evidence sink class (`.specify/specs/128-requirements-sc-acceptance/test-evidence/` path family plus spec-root `coverage-baseline.txt` and `baseline-failed.txt`) / violation; assert violation count = 0, existing spec directories, existing owner body (beyond designated added sections, pointer additions and the C-205 designated consumer-surface line rewrites limited to FR-009 listed files and lines) and repository dirty files untouched, legacy exempt and old plans not rewritten; write classification into `.specify/specs/128-requirements-sc-acceptance/test-evidence/scope-closure.txt` — 承载 FR-016、FR-022、SC-007，[green: contracts/scope-and-containment.contract.md#C-408]
- [X] T037 [US6] [blockedBy: T036] Closed-set claim five-element audit (SC-007): verify the containment claim names the baseline referent (feature base `3152eaa216f281b881e5df14ca68180fac3e142c`), the comparison unit (Expected Artifact Set product classes + evidence-sink class), a derivable allowed-delta set (named members plus mirror projections pinned by the drift guard), byte-identical complement outside the allowed set with structural invariants inside (syntax, no unexpanded placeholders, existing section sequence and headings kept), zero undefined aggregates and violation count = 0; record SC-007 evidence readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-closed-set-claim.txt` — 承载 FR-021、FR-022、SC-007，[green: contracts/scope-and-containment.contract.md#C-409]
- [X] T038 [US6] [blockedBy: T037] Plan-stage boundary verification: confirm the plan-stage commits (`297151456..29636b966`, including design commit `6b04258ce`) touch only design artifacts and evidence under `.specify/specs/128-requirements-sc-acceptance/` plus `.specify/features/128-requirements-sc-acceptance.md` and `.specify/features.md` carriers — zero `templates/`, `shared/`, `skills/`, `scripts/`, `tests/` implementation changes at plan stage; no push; isolation items untouched; record reading in `.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-plan-boundary.txt` — 承载 FR-022，[green: contracts/scope-and-containment.contract.md#C-410]

**Checkpoint**: US6 独立可验——委托保真、范围闭合、写作合规与 plan 边界逐项成立。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 复跑、镜像终态复采、受影响套件失败名差、verification.md 收口、Completion Gate 终验与 registry 同步。本相位不携带故事标签（校验规则）。

- [X] T039 [P] [blockedBy: T032,T033] Quickstart rehearsal: execute the applicable scenarios of `.specify/specs/128-requirements-sc-acceptance/quickstart.md` (Scenarios 1-5 plus Scenario 0 baseline re-run) and write the real command outputs plus teardown (none) into `.specify/specs/128-requirements-sc-acceptance/test-evidence/quickstart-run.md` — 承载 FR-002、FR-003、FR-011、FR-018、FR-019
- [X] T040 [P] [blockedBy: T034] Refresh `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` notes with post-implementation gate readings (`validate-requirements` status, gate fixture matrix, mirror zero drift, corpus 49/49, scanner 30/0) — 承载 FR-021
- [X] T041 [blockedBy: T032,T033,T034,T037] Final mirror refresh-verify: re-run `python3 scripts/python/sync-mirrors.py --check` (zero drift, repeatable) and `cmp` each touched source/mirror pair byte-identical; record readings in `.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-refresh-verify.txt` — 承载 FR-018、FR-019
- [X] T042 [blockedBy: T014,T018,T026,T032,T033,T038,T041] Targeted affected-suite regression run through the single test entry: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py tests/contract/test_expected_artifact_set_contract.py tests/contract/test_requirements_checker.py tests/contract/test_checker_form.py tests/contract/test_expression_gate_wiring.py tests/contract/test_expression_gates_doc.py tests/contract/test_acceptance_premises.py tests/contract/test_requirements_convention_entry_points.py tests/contract/test_flow_class_spec_declaration.py tests/contract/test_acceptance_state_machine.py tests/contract/test_decision_tension_contract.py tests/contract/test_plan_fact_impact_contract.py tests/contract/test_acceptance_schema_ownership.py tests/integration/test_expression_line_pilot.py -q`; compare failure-name sets with the implement-entry frozen baseline via `comm -13` (must be empty; baseline path/baseline-slot full-suite/comparison owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2, `--names-out` capture run form owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs); record output in `.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-run.txt` — 承载 FR-007、FR-015、FR-019、SC-005
- [X] T043 [blockedBy: T042] Close `.specify/specs/128-requirements-sc-acceptance/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`; status vocabulary owner `.specify/templates/verification-log-template.md`; final-path criteria SC-001 / SC-002 / SC-003 read `pass`) with named evidence pointers, quote the SC-006 evidence pointer and the SC-007 change-set list; execute the feature smoke command (`bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py -q`), capture raw output and exit status into `.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt`, and write exactly one three-key smoke record into `verification.md` — `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt` (existing non-empty file; condition-set owner `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary) — 承载 FR-001…FR-022
- [X] T044 [blockedBy: T043] Completion Gate final re-validation: run the GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/128-requirements-sc-acceptance/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings
- [X] T045 [blockedBy: T044] Sync the two lifecycle carriers: update `.specify/features/128-requirements-sc-acceptance.md` (Status Tracking add implement row, Key Changes, Last Updated) and the 128 row of `.specify/features.md` (implementation readings + Last Updated; status per implement closure reading) — 承载 FR-021

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（T001 与 T002 写不同证据文件）
- **Foundational (Phase 2)**: T003–T006 可并行；T007 红跑依赖 T003–T006，阻塞全部内容编辑（T008 起 MUST NOT 先于 T007）
- **US1 (Phase 3)**: 依赖 T007；模板 / validator / owner 页 / 接线 → 镜像写入 T013 → 验证 T014
- **US2 (Phase 4)**: 依赖 T007 与 US1 的 owner 页落位（T010）；例外 owner 节 → 消费面改写 → 镜像 → 验证
- **US3 (Phase 5)**: 依赖 T007；owner 语义 → 门禁实现 → 模板 → roster/算子行 → 技能 → requirements 侧支持 → 镜像 → 验证 → fixture 兼容 → 非追溯边界
- **US4 (Phase 6)**: 依赖 US3 与 US2 的 owner 编辑完成（T022、T024、T028）；两种只读审计
- **US5 (Phase 7)**: 依赖 US1/US3 的实现与配置（T014、T020、T024、T026）；存量复跑、镜像/分发、重钉、零新机制
- **US6 (Phase 8)**: 依赖 US5 的终态（T032–T035）；写作、范围闭合、Closed-Set Claims、plan 边界
- **Polish (Phase 9)**: 依赖全部故事完成后的终态；quickstart / checklist / 镜像终采 / 受影响套件 / verification.md / Completion Gate / registry

### User Story Dependencies

- US1、US2、US3（P1）共享同一组模板/规则/门禁面，按故事顺序推进；US2 的 owner 节追加在 US1 编辑过的 `shared/guidelines/requirements-guidelines.md` 之后（T015 blockedBy T010），US3 的 requirements 侧支持（T024）依赖 US1 的模板与 owner 页
- US4（P2）只读审计 US1–US3 的落位结果；US5（P2）收敛存量安全、镜像分发与受钉重钉；US6（P2）收敛委托保真、范围闭合与写作合规
- 各故事均可在其前置故事完成后按 Checkpoint 验证

### Parallel Opportunities

- Phase 1：T001 与 T002 写不同证据文件，可并行
- Phase 2：T003–T006 写互不相交的契约模块与 fixture 子树，可并行
- Phase 9：T039（quickstart-run）与 T040（checklists/requirements.md）写不同文件，可并行
- 其余行共享同一源文件、同一镜像写任务或同一证据汇 → 串行（write-conflict 缺省）

### Within Each Story

守卫模块已存在（Foundational，红先）→ author-section → mirror-parity（仅触达生成器的阶段）→ 经唯一入口运行该故事的契约测试 → 认领绿点 → 下一故事；重钉行在对应源编辑之后同趟更新。

---

## Parallel Example: Setup & Foundational

```bash
# Phase 1: baseline and verbatim re-check write disjoint evidence files
T001: test-evidence/pre-change-measurements.md
T002: test-evidence/verbatim-check-implement.txt

# Phase 2: four contract modules and disjoint fixture subtrees
T003: tests/contract/test_requirements_sections_contract.py + sections/ fixtures
T004: tests/contract/test_tech_agnostic_exception_contract.py + class/ fixtures
T005: tests/contract/test_sc_acceptance_gate_contract.py + gate/ fixtures
T006: tests/contract/test_requirements_sc_scope_contract.py
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3（三个 P1 故事的并集——requirements 模板三节与 Assumptions 校验、technology-agnostic 类作用域例外、SC→acceptance scenario 计划门；三者在同一组模板/规则/门禁面上互相牵引，单独一个不能成为完整增量）。US4 / US5 / US6 为 P2 增量（划界与单一 owner、存量安全/分发/重钉、范围闭合与写作合规）。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（4 个契约模块 + 红跑，阻塞任何内容编辑）
3. 完成 US1 + US2 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4 / US5 / US6（划界、存量安全与分发、范围闭合）
5. 完成 Polish（quickstart、镜像终采、受影响套件、verification.md、Completion Gate、registry）

### Incremental Delivery

- US1：requirements 模板三节 + `assumptions-required` 标签 + 工作流/清单接线 → validator red/green 可验证
- US2：technology-agnostic 例外 owner 节 + 消费面类作用域措辞 → 两类样例判定可验证
- US3：SC 覆盖语义 owner + `sc-acceptance-coverage` 门禁 + plan 模板映射节 → fixture 矩阵可复跑
- US4 / US5 / US6：相邻点零改动、单一定义点、存量 49/49、镜像分发、重钉、零新机制、范围闭合
- Polish：受影响套件失败名差、verification.md 逐 SC 证据与 smoke、Completion Gate 终验、registry 同步

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或互不相交的契约模块 / fixture 子树
- `[green:]` 34 个条款各恰认领一次（34 条款 / 34 认领），同契约内按条款序递增；4 个新契约模块各仅 T003–T006 一个写者
- 红先义务与红跑门：T007 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 证据落点：runtime evidence 落 `.specify/specs/128-requirements-sc-acceptance/test-evidence/`（plan 声明的证据落点类路径族；`notes/` 不在 plan 范围内，三个固定 runtime-evidence 文件按此落点）；`coverage-baseline.txt` 为 spec 根冻结基线
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
- 安全边界：只读确定性校验器与门禁无网络、零写盘；本特性不新增服务、命令、分类数据或登记系统
