# Implementation Plan: Plan Fact Impact Sweep & Expected Artifact Set — 计划期事实影响清扫与预期制品集

**Branch**: `117-plan-fact-impact` | **Date**: 2026-11-30 | **Spec**: `.specify/specs/117-plan-fact-impact/requirements.md`
**Requirement → Feature**: `117-plan-fact-impact` → Feature 117 Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）
**Input**: The 12-FR / 6-SC spec, its evidence anchors (ai-harness `090`/`099`/`100` reviews; Feature 114 introspection coverage rows 37/38), and the owner surfaces it names: `templates/plan-template.md`, `templates/tasks-template.md`, `templates/feature-details-template.md`, `skills/internal/create-plan/SKILL.md`, plus `shared/workflow/acceptance-hardening.md` § Review Composition as the untouched derivation owner.

## Summary

Two plan-period declarations become mandatory, additive obligations: a **fact-impact sweep** in the plan (every changed fact class with its pattern, executed command, complete hits and `affected`/`coincidental` classification, with expected re-pin lines) and an **expected artifact set** finalized inside `## Project Structure` before the plan checkpoint. The tasks template consumes both through `## Plan-Derived Coverage`; the feature-details template projects them as two pointer lines. Changes are template/skill prose plus their mirrors, four new contract test modules, and one fixture tree under `tests/fixtures/plan-fact-impact/`. Zero script changes, zero new gates, zero new stores; the confirmation-gate scanner's total stays at its measured baseline (EP-003; `test-evidence/plan-baseline-scanner.txt`) and its patterns/exemptions are untouched.

## Technical Context

**Language/Version**: Markdown for the three templates and the skill; CPython `>=3.8` for the contract tests (stdlib only, `from __future__ import annotations` guard)
**Primary Dependencies**: the existing test entry `scripts/bash/run-tests.sh`; existing validators `scripts/python/validate-requirements.py`, `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`, `scripts/python/scan-confirmation-gates.py`, `scripts/python/sync-mirrors.py` — all consumed, none modified
**Storage**: no store — fixture data lives under `tests/fixtures/plan-fact-impact/`; plan/tasks/feature-detail records are document-embedded
**Testing**: `bash scripts/bash/run-tests.sh` (single entry; `SPECKIT_PYTHON` ladder for this worktree); four new contract modules with red-first evidence; existing suites run by name-level diff against the recorded baseline names
**Target Platform**: any repository initialized from this framework (templates are project-neutral); tests run on Linux CI
**Project Type**: framework source change — templates + skill prose + contract tests + fixtures
**Performance Goals**: N/A (no runtime path)
**Constraints**: scanner total and violations fixed at the measured baseline (EP-003); zero new blocking-pattern hits; existing pinned literals preserved; mirrors byte-identical per pair
**Scale/Scope**: 4 owner files + 4 mirrors + 4 test modules + 1 fixture tree

## Constitution Check

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | This plan derives every obligation from requirements.md FR-001…FR-012; implementation rides plan → tasks → implement |
| II | Feature-Centric Development | ✅ Pass | Feature 117 registered (Draft → Planned at this stage); bound detail updated; the registry row is named as a standard lifecycle member (§ Expected Artifact Set) |
| III | Intent-Driven Development | ✅ Pass | Each template addition traces to an FR and an ai-harness evidence anchor (research.md D-1…D-8) |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial (justified) — see Complexity Tracking | Per Principle VII's template-only gate: this feature ships no executable runtime code (Technical Context: "no runtime path"), so "tests" verify template content, canonical paths and structure instead of runtime behavior; red-first is still honored by the four contract modules and the SC-003 two-phase record |
| V | AI Agent Integration Standards | ✅ Pass | No agent config, roster or tier change |
| VI | Continuous Quality & Observability | ✅ Pass | Baseline readings recorded (research.md D-6); scanner total and mirror drift re-measured at implement |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | Plan lands status Planned only; the plan-stage gate semantics are unchanged (C-405) |
| VIII | Code as the Single Source of Truth | ✅ Pass | Contract tests read the real template/skill files from disk; no doc claims substitute for them |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | Template/skill prose + contract tests only; no grep engine, gate or store (C-110) |
| X | Documentation Naming & Location Conventions | ✅ Pass | All additions live in existing registered files; fixtures use the existing `tests/fixtures/` convention |
| XI | Dogfooding (Self-Application) | ✅ Pass | The mechanism fixes the template layer (not one instance); this plan voluntarily applies the sweep to its own change set |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses run-tests.sh, validate-requirements.py, pre-analyze-check.py, scan-confirmation-gates.py, sync-mirrors.py |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | Task Understanding (facts at plan time) and Change Validation (expected set) are strengthened |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | Review derivation stays with acceptance-hardening § Review Composition; section strings owned by requirements § Shared Strings; no second enumeration (C-205, C-208) |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | New template text explains each obligation in plain language; the feature-detail projection is pointer-shaped |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | The SC-005/FR-005 closed-set inconsistency was repaired upstream and disclosed (requirements § Clarifications QA-10) |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | No new top-level directory; the fixture tree lands under the existing `tests/fixtures/` area |
| XVIII | Grounded Naming | ✅ Pass | Section names come from the recommendation text and the existing `[ARTIFACT_EXPECTED_SET]` vocabulary (STR-001…STR-004) |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | Each declaration lands where its reader looks: review reads § Project Structure; feature readers get the pointer projection |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | Contract tests are small, file-level and run through the parallel runner; no suite-wide corpus scan is added |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | No new scripts; existing scripts are consumed via their declared interfaces |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | The stage runs under the driver's anchor/reload protocol; the plan carries the task and rule anchors via its header stamp and stability clauses |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | AI-written implementation is reviewed by AI against the merged history; no review ledger is added |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | No new command or skill surface; create-plan stays `internal`, `/speckit.plan` stays `external` |

**Gates Status**: ⚠ One justified Partial (row IV, per Principle VII's template-only gate; recorded in Complexity Tracking); no Fail rows.

**Re-check after Phase 1**: 2026-11-30 — re-checked against the landed design artifacts (data-model.md, contracts/, quickstart.md, feature-ref.md): no row changed verdict; 23 remain Pass and row IV remains Partial (justified). Phase 1 introduced no executable runtime code, so the template-only judgment continues to hold; the design adds no abstraction, store or runtime path that any other row would flag.

## Decision Tensions

N/A — 四类承重触发均不成立，逐项理由如下。
- **不可逆**：生产面改动是模板/技能文本加法及其镜像，SC-003/SC-004 的契约测试与 fixture 是位于该生产面之外的验证载体；每一处都可由单次 `git revert` 完整回退，没有数据迁移、格式升级或对外接口破坏。
- **跨团队**：模板新增段是给后续 plan 产物的说明性义务，不改变任何既有消费面（review 派生规则、plan 门禁、任务行格式）的语义；开发者与代理读取的字面量集合只增不减。
- **高爆炸半径**：FR-011/FR-012 的稳定边界把影响限制在四处 owner 及其镜像，扫描器 total 与模式不变、任务行格式不变、既有 plan 门 verdict 不变（C-405…C-410 逐条给出读数）。
- **与宪法原则相关**：本特性执行既有原则（IV 测试先行、XIV 单一真源、XVI 快速失败），不新增、不改写任何宪法 MUST 条款；宪法文件本身不在差异集中。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/117-plan-fact-impact/
├── plan.md              # This file
├── research.md          # Phase 0 output (baseline readings + design decisions)
├── data-model.md        # Phase 1 output (11 entities, V-1…V-4, I-1…I-15)
├── quickstart.md        # Phase 1 output (7 scenarios + teardown)
├── contracts/           # Phase 1 output (4 contracts, 43 clauses)
├── feature-ref.md       # Phase 1 output (FR/SC mapping)
├── tasks.md             # Phase 2 output (/speckit.tasks — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement)
```

### Source Code (repository root)

```text
templates/plan-template.md                  # + [[STR-001]] after Project Structure; + [[STR-002]] inside it
templates/tasks-template.md                 # + [[STR-003]] after Completion Gate
templates/feature-details-template.md       # + [[STR-004]] after Key Changes
skills/internal/create-plan/SKILL.md        # + Step 4.6 (two mandatory obligations, checkpoint readings)
tests/contract/test_plan_fact_impact_contract.py            # new — sweep section + seeded fixture
tests/contract/test_expected_artifact_set_contract.py       # new — declaration, tasks coverage, plan/lifecycle fixtures
tests/contract/test_planned_delivery_projection_contract.py # new — projection + two detail fixtures
tests/contract/test_plan_stage_workflow_contract.py         # new — skill steps + stability text
tests/fixtures/plan-fact-impact/                            # new — seeded tree + plan/tasks/detail/lifecycle fixtures
```

### Expected Artifact Set

*Declaration form: `standard`. This declaration is the input the review artifact segment reads from § Project Structure; the derivation rule stays owned by `shared/workflow/acceptance-hardening.md` § Review Composition, and this table is not a second enumeration. It carries the standard spec-stage product (owner of the seven-member roster: `.specify/skills/internal/review-feature-quality/SKILL.md` § Segment A) plus this feature's `research.md` and `feature-ref.md`, its deliveries, its sweep-hit pinned tests (none — see below) and the lifecycle target. Each member is a whole file; the owning task rows are recorded by tasks.md § Plan-Derived Coverage (`[[STR-003]]`). The declared membership is frozen at the pre-change baseline — T001 records the fingerprint and the sorted member list into `notes/pre-change-measurements.md` (serialization owner: data-model.md I-13) — so expanding it after the baseline requires a recorded waiver (owner: data-model.md E-11) alongside the containment reading.*

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/117-plan-fact-impact/requirements.md` | standard-spec-stage | modify | 标准 review 产物成员（requirements 阶段产出，本修复轮修订） |
| `.specify/specs/117-plan-fact-impact/plan.md` | standard-spec-stage | modify | 本文件 |
| `.specify/specs/117-plan-fact-impact/research.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/data-model.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/contracts/fact-impact-sweep.contract.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/contracts/expected-artifact-set.contract.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/contracts/planned-delivery-projection.contract.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/contracts/plan-stage-workflow.contract.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/quickstart.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/feature-ref.md` | standard-spec-stage | create | — |
| `.specify/specs/117-plan-fact-impact/tasks.md` | standard-spec-stage | create | 由 `/speckit.tasks` 产出 |
| `.specify/specs/117-plan-fact-impact/verification.md` | standard-spec-stage | create | 由 `/speckit.implement` 派生 |
| `templates/plan-template.md` | feature-delivery | modify | — |
| `templates/tasks-template.md` | feature-delivery | modify | — |
| `templates/feature-details-template.md` | feature-delivery | modify | — |
| `skills/internal/create-plan/SKILL.md` | feature-delivery | modify | — |
| `.specify/templates/plan-template.md` | feature-delivery | modify | 镜像（`sync-mirrors.py` 投影，永不手改） |
| `.specify/templates/tasks-template.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/templates/feature-details-template.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/internal/create-plan/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_plan_fact_impact_contract.py` | feature-delivery | create | — |
| `tests/contract/test_expected_artifact_set_contract.py` | feature-delivery | create | — |
| `tests/contract/test_planned_delivery_projection_contract.py` | feature-delivery | create | — |
| `tests/contract/test_plan_stage_workflow_contract.py` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/fixture_support.py` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/plans/standard-set.plan.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md` | feature-delivery | create | 缩减集 tasks 侧读数（C-213） |
| `tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md` | feature-delivery | create | — |
| `tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md` | feature-delivery | create | lifecycle tasks 侧注册行（C-214） |
| `tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md` | feature-delivery | create | — |
| `.specify/features.md` | lifecycle-target | modify | 注册规则 owner：`shared/workflow/feature-integration.md` § Feature Binding Rules |
| `.specify/features/117-plan-fact-impact.md` | lifecycle-target | modify | 同上 |

Pinned-test members: **none** — the sweep below records zero `affected` entries; the sweep-hit test files are all `coincidental`. If implementation later finds an affected pinned test, this declaration MUST be revised in the same change with a recorded waiver (data-model.md E-11), and the new file becomes a `pinned-test` member.

Lifecycle target (E-7): **present** — the `.specify/features.md` registry row plus the bound detail file; registration rule owner `shared/workflow/feature-integration.md` § Feature Binding Rules; contract-pinned by `tests/contract/test_spec_feature_binding_integrity.py` (binding-integrity clause) and `tests/contract/test_registry_completeness.py` (completeness clause c3).

### Mirror Obligations

Baseline measured 2026-11-30 before any edit: `sync-mirrors.py --check` reports zero drift on every pair (`test-evidence/plan-baseline-mirrors.txt`). The criterion below is **no NEW drift**, judged against that baseline, never a pre-written absolute.

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `templates/plan-template.md` | `.specify/templates/plan-template.md` | `diff -q` on the pair after `sync-mirrors.py --write --only templates`; no NEW drift vs the zero-drift baseline |
| `templates/tasks-template.md` | `.specify/templates/tasks-template.md` | same pair check |
| `templates/feature-details-template.md` | `.specify/templates/feature-details-template.md` | same pair check |
| `skills/internal/create-plan/SKILL.md` | `.specify/skills/internal/create-plan/SKILL.md` | `diff -q` after `sync-mirrors.py --write --only skills`; no NEW drift |

No command-template copies are touched (the four owners are not under `templates/commands/`).

## Fact Impact Sweep

*Voluntary application (A-06 keeps the mandate non-retroactive): this plan predates the template section it designs, so it records its own sweep in the section shape it proposes. It is also the input for the zero `pinned-test` members above.*

**Scope**: `tests/` — the whole test tree A-04 declares — with each fact's recorded scope carrying the filter its command actually applies (`--include=*.py --include=*.md --include=*.sh`); data files of other types inside the tree are not searched by these commands and are not claimed as covered (E-1/C-102). **Reading**: `hits` (coincidental hits below; no affected entries).

### F1 — token class: the section literal `## Fact Impact Sweep`

- **pattern**: `Fact Impact Sweep`
- **scope**: `tests/`（过滤条件：命令的 `--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "Fact Impact Sweep" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading (command exit code 1, no output; `test-evidence/plan-sweep-zero-hit-readings.txt`)

### F2 — token class: the declaration literal `### Expected Artifact Set`

- **pattern**: `Expected Artifact Set`
- **scope**: `tests/`（过滤条件：命令的 `--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "Expected Artifact Set" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading (exit code 1; same evidence file)

### F3 — token class: the tasks literal `## Plan-Derived Coverage`

- **pattern**: `Plan-Derived Coverage`
- **scope**: `tests/`（过滤条件：命令的 `--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "Plan-Derived Coverage" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading (exit code 1; same evidence file)

### F4 — token class: the projection literal `## Planned Delivery`

- **pattern**: `Planned Delivery`
- **scope**: `tests/`（过滤条件：命令的 `--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "Planned Delivery" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading (exit code 1; same evidence file)

### F5 — structural class: the four owners' section structure and pinned literals

- **pattern**: each owner path / skill name
- **scope**: `tests/`（过滤条件：命令的 `--include=*.py`）
- **commands**:
  - `grep -rl "templates/plan-template.md" tests/ --include=*.py`
  - `grep -rl "templates/tasks-template.md" tests/ --include=*.py`
  - `grep -rl "templates/feature-details-template.md" tests/ --include=*.py`
  - `grep -rl "skills/internal/create-plan" tests/ --include=*.py`
  - `grep -rl "create-plan" tests/ --include=*.py`
- **hits**: 33 hit lines across 28 unique files (`test-evidence/plan-sweep-owner-path-hits.txt`), enumerated and classified below.

| # | Hit (file) | Owner(s) referenced | Class | Reason |
|---|-----------|---------------------|-------|--------|
| 1 | `tests/contract/test_acceptance_schema_ownership.py` | plan, feature-details | coincidental | Reads the owner column sets and the state-machine pointer; the additions introduce no owner column set and no domain literal, and asserted lines stay byte-unchanged |
| 2 | `tests/contract/test_decision_tension_contract.py` | plan | coincidental | Pins the H2 adjacency Constitution Check → Decision Tensions → Project Structure; the new H2 sits after Project Structure, so the sequence is untouched |
| 3 | `tests/contract/test_document_structure_gate.py` | plan | coincidental | Reads § Document Structure only; the new surfaces land outside that section |
| 4 | `tests/contract/test_user_facing_comprehension_doc.py` | plan | coincidental | Its zero-change window closed at that feature's end SHA; this edit falls outside it, and its gate-total pin is baseline-red (27 vs 30) irrespective of this feature |
| 5 | `tests/fixtures/migrate-097/builders.py` | plan | coincidental | Uses the path as a migration target inside synthetic repos; the real file is never read |
| 6 | `tests/integration/test_migrate_us1_converge.py` | plan | coincidental | Migration scenario target path in a temp repo |
| 7 | `tests/integration/test_migrate_us3_crossversion.py` | plan | coincidental | Migration scenario target path in a temp repo |
| 8 | `tests/unit/test_migrate_planner.py` | plan | coincidental | Planner fixture target path; no content assertion on the real file |
| 9 | `tests/contract/test_acceptance_state_machine.py` | tasks, feature-details | coincidental | Pins the state machine and `[blockedBy:`; the new sections touch neither, and the state-machine body's terminating H2 is unchanged |
| 10 | `tests/contract/test_green_point_claim.py` | tasks | coincidental | Pins the `[green: <contract>#<clause>]` surface and validator; preserved verbatim |
| 11 | `tests/contract/test_neutrality_budget.py` | tasks, feature-details | coincidental | Neutrality and gate-budget scan; the additions are project-neutral and add zero blocking-pattern hits; its total pins are baseline-red (27 vs 30) |
| 12 | `tests/contract/test_validate_tasks_green_semantics.py` | tasks | coincidental | Pins template literal forms and validator semantics; untouched |
| 13 | `tests/contract/test_code_review_skill_contract.py` | feature-details | coincidental | References the state-machine owner in prose; asserts nothing about the new section |
| 14 | `tests/contract/test_expression_compatibility.py` | feature-details, create-plan | coincidental | Its frozen-hash manifest (`.specify/archive/specs/069a-flow-classification-docs-gates/notes/pre-change-file-hashes.txt`) is absent (pre-existing debt, baseline-red), so its banner-only allowance cannot be evaluated; the material skill edit changes no evaluable assertion, and the allowance re-pin belongs to the debt repair (research.md R-1) |
| 15 | `tests/contract/test_gate_wiring_081.py` | feature-details | coincidental | Gate wiring rows reference the owner; unaffected |
| 16 | `tests/contract/test_review_p1_review_loop.py` | feature-details | coincidental | Review-flow row references the owner; unaffected |
| 17 | `tests/contract/test_seal_boundaries.py` | feature-details | coincidental | Seal boundary rows reference the owner; unaffected |
| 18 | `tests/contract/test_sealed_status_domain.py` | feature-details | coincidental | Status domain lives in the state machine; untouched |
| 19 | `tests/contract/test_status_gate_owner.py` | feature-details | coincidental | Status gate owner pointer; untouched |
| 20 | `tests/contract/test_stage_class_wiring.py` | feature-details | coincidental | Stage-class criteria reference the owner; untouched |
| 21 | `tests/contract/test_migration_distribution.py` | create-plan | coincidental | Skill roster contains the name; the roster is unchanged |
| 22 | `tests/contract/test_run_skills_wiring.py` | create-plan | coincidental | Skill wiring roster; unchanged |
| 23 | `tests/contract/test_skill_layer_visibility_guards.py` | create-plan | coincidental | Skill layer roster; its flat-discovery pin is baseline-red and independent of content edits |
| 24 | `tests/contract/test_objective_analysis_gate.py` | create-plan | coincidental | Requires the same-author delegation text; the additions keep it in place |
| 25 | `tests/contract/test_self_improvement_conformance.py` | create-plan | coincidental | Exclusion roster (feature-artifact creator); unchanged |
| 26 | `tests/contract/test_surface_interface_contract.py` | create-plan | coincidental | Frontmatter classification lookup; frontmatter unchanged |
| 27 | `tests/unit/test_surface_interface_check.py` | create-plan | coincidental | Classification lookup; frontmatter unchanged |
| 28 | `tests/contract/test_validate_tasks_parallel_safety.py` | plan, create-plan | coincidental | Pins two plan-template literals and three skill phrases; all five are preserved by the additive edits |

**Affected entries**: 0. No pinned test currently asserts a fact this feature changes.

**Mirror obligation note**: the four mirrored owners are checked by `sync-mirrors.py`; no test pins the mirror copies' section structure beyond byte equality, so the mirror facts need no separate sweep entry.

## Phase 0: Research Review

Findings and decisions are recorded in `research.md` (D-1…D-8, open risks R-1…R-3), together with the baseline readings that this plan's stability clauses cite: the scanner total and violation count recorded in `test-evidence/plan-baseline-scanner.txt` (EP-003); mirror drift zero; zero-hit readings for the four new literals; 33 owner-reference hits across 28 test files; 6 pre-existing failing names in the touched test subset.

## Execution Premises

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | The review artifact segment derives its denominator from the feature's `plan.md` § Project Structure, so the declaration lands as an input of the existing rule | `shared/workflow/acceptance-hardening.md` § Review Composition ("the expected set is the union of … what that feature's plan.md § Project Structure declares it owns") | verified | — |
| EP-002 | The tasks generator reads `templates/tasks-template.md` as its structure source, so a new template section reaches tasks generation without editing the create-tasks skill | `skills/internal/create-tasks/SKILL.md` Workflow step 3 ("Use `.specify/templates/tasks-template.md` as structure") | verified | — |
| EP-003 | The confirmation-gate scanner's live total is 30 with 0 violations on the pre-change tree | `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` → `test-evidence/plan-baseline-scanner.txt` | verified | — |
| EP-004 | All mirror pairs are byte-identical before the change (zero drift) | `python3 scripts/python/sync-mirrors.py --check` → `test-evidence/plan-baseline-mirrors.txt` | verified | — |
| EP-005 | Templates are scanned for project-specific names, so the new prose must stay generic | `tests/contract/test_neutrality_budget.py` neutrality legs (`REPO_PROPER_NAMES`, `REAL_ARTIFACT_EXAMPLES`) | verified | — |
| EP-006 | Existing pinned literals in the plan template and the create-plan skill must survive the edits | `tests/contract/test_validate_tasks_parallel_safety.py` (`TPL_RUN_AND_PASTE`, `TPL_REGEX_SCOPE`, `EXEC_VERIFY_SCOPE`, `TEARDOWN_DUTY`, `DISCLAIMER_PREMISES`) | verified | — |
| EP-007 | The recorded failing names are pre-existing and unrelated to this feature | `run-tests.sh --names-out`: full suite 223 names (environment-sensitive; Feature 114's 2026-11-28 readings 229/236/220) → `test-evidence/plan-full-failed-names.txt`; touched subset 6 → `plan-baseline-failed-names.txt`; the suite transcript contains no failure naming this feature's spec or detail artifacts | verified | — |
| EP-008 | This repository declares a standard lifecycle target (feature registry row + bound detail) | `shared/workflow/feature-integration.md` § Feature Binding Rules; `tests/contract/test_spec_feature_binding_integrity.py` (binding-integrity clause); `tests/contract/test_registry_completeness.py` (completeness clause c3) | verified | — |

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `114`: `.specify/features/114-driver-stability-hardening.md`, `.specify/specs/114-driver-stability-hardening/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | Feature 114's detail carries no `## Deferred` section and its `verification.md` has no blocked/deferred/partial status row and no `deferred_tasks=` list; the extraction set is empty. The two deferred recommendations this feature absorbs live in 114's introspection coverage rows 37/38 (an evidence record, not a deferred-task row). |

## Complexity Tracking

> Principle IV 的 Partial 判定依 Principle VII 的 template-only 门正当化。无其他违规。

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Principle IV (Test-First & Contract-Driven) judged **Partial** rather than Pass | This feature ships zero executable runtime code: the deliverable is three template sections and one skill step on the production surface, plus four contract test modules and a fixture tree as verification carriers outside it; no production-surface script, store or runtime path changes (FR-011, A-01). Principle VII's template-only gate prescribes exactly this judgment — "features with no executable runtime code judge Test-First as Partial (justified) — 'tests' verify template content, canonical paths, and structure instead". Red-first is still honored: the four contract modules are authored red before the template/skill text lands, and SC-003 requires the two-phase record. | Forcing runtime-style TDD onto Markdown template prose would fabricate assertions about static text and contradict Principle IX (no over-engineering); the structural contract tests are the faithful minimum. |

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (2026-11-30):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Research | `research.md` | 8 decisions (D-1…D-8), 3 open risks (R-1…R-3), 5 baseline readings |
| Data model | `data-model.md` | 11 entities (E-1…E-11), 4 validation rules (V-1…V-4), 15 invariants (I-1…I-15, incl. the I-13 fingerprint serialization and the E-11 waiver records I-14/I-15) |
| Contracts | `contracts/` | 4 files, 43 clauses: `fact-impact-sweep.contract.md` C-101…C-112 (12); `expected-artifact-set.contract.md` C-201…C-214 (14); `planned-delivery-projection.contract.md` C-301…C-307 (7); `plan-stage-workflow.contract.md` C-401…C-410 (10) |
| Quickstart | `quickstart.md` | 7 scenarios (0–6) + teardown; Scenario 0 executed with real pasted output |
| Feature reference | `feature-ref.md` | FR 12/12 mapped; SC 6/6 mapped; 0 unmapped clauses |

Execution-verify disposition: `quickstart.md` Scenario 0's commands were executed at plan time with their real output pasted; the walkthrough examples for not-yet-landed artifacts carry per-scenario premise lists and are pinned, after implementation, by the contract test each scenario names. The counts above are measured from the files as written. Clause count: 43 line-anchored bold markers (`^\*\*C-\d{3}\*\*`), 12 + 14 + 7 + 10 per file. The traceability tables mention ids inside range cells without the bold marker; those mentions are not clauses (measured: 47 distinct id mentions across the four files versus 43 markers). FR/SC coverage measured from `feature-ref.md`: 12 FR rows, 6 SC rows, 12 distinct FR ids.