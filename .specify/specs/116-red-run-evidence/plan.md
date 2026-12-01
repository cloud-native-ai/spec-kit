# Implementation Plan: Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）

**Branch**: `116-red-run-evidence` | **Date**: 2026-11-30 | **Spec**: `.specify/specs/116-red-run-evidence/requirements.md`
**Requirement → Feature**: `116-red-run-evidence` → Feature 116 Red-Run Evidence（红跑证据一等公民）
**Input**: Specification from `.specify/specs/116-red-run-evidence/requirements.md` (11 FR / 6 SC; STR-001…STR-005; Assumptions A-01…A-07; clarify ruling 2026-11-30), the project constitution v1.21.0, and the measurement set in § Phase 0 below.

## Summary

Make a failed-first test run a first-class, machine-checkable record. The plan adds one definition to the single owner already designated by REC-114-02 — `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — for the **red-run record**: the command actually executed (verbatim), the observed exit code, the failing list (count plus runner-reported names), and the path of the raw capture (STR-001…STR-005). Each red-first observation contributes its own labeled block; a claim is established only by resolving to the block whose label names the same test set, and a missing or invalid block makes the claim `unsupported`, never silently accepted. The record is carried by `templates/verification-log-template.md` (blocks present exactly when a feature claims red-first), gated by one conditional Completion Gate row in `templates/tasks-template.md`, produced where the red run happens by `create-tasks` (obligation) and `implement-feature` (red observation), and audited by `review-feature-quality`'s existing Acceptance honesty dimension through a pointer. The change is purely additive: the smoke record, the six-value status set, the five-field measurement ladder, the four `Planned → Implemented` conditions, the `Blocked` transitions and the closure checker's judgement semantics stay untouched; no store, scanner, scheduler, engine or script is added.

## Technical Context

**Language/Version**: Markdown for the owner subsection, the carrier block, the gate row and the three skill edits; Python `>=3.8` standard library only for the new structural contract tests (no new third-party import; `pyproject.toml` `requires-python` unchanged).
**Primary Dependencies**: none new — reuses `scripts/python/sync-mirrors.py` (mirror parity), `scripts/bash/run-tests.sh` (the only test entry), `scripts/python/validate-decision-tensions.py` and `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` (stage validators); `scripts/python/run-determination.py` keeps its parameter set and behavior unchanged.
**Storage**: no store, no runtime directory. Read-only fixtures under `tests/fixtures/red-run-evidence/` (one verification.md sample per validity state); the owner document is the only definition point.
**Testing**: `bash scripts/bash/run-tests.sh` (pytest, parallel default, targeted selections forwarded). This worktree resolves pytest through `SPECKIT_PYTHON=/usr/local/bin/python3`; measured 2026-11-30: `tests/contract/test_acceptance_state_machine.py` 17 passed through the runner (evidence `test-evidence/plan-existing-smoke-guard.txt`).
**Target Platform**: the framework repository (framework sources plus `.specify/` client-runtime mirrors); downstream projects receive the obligation through the existing publish → install → `specify init` / refresh flow.
**Project Type**: documentation / prompt framework — no application runtime, no service load, no UI.
**Performance Goals**: N/A for service load; the gate check is one pass over one file (a block-scan `awk` plus line-pattern counts) with no network and no write, and the contract tests are structural assertions over small fixtures.
**Constraints**: additive only — the smoke record's field set and uniqueness/exit rules, the six-value status set, the five-field measurement ladder, the `Planned → Implemented` four conditions and the `Blocked` transitions MUST keep their semantics (FR-008); the red-run fields exist in exactly one definition point and every other surface reaches it by pointer (FR-009); the record repeats as one labeled block per red-first observation, and the block label grammar is defined once at that same owner; no new engine, script, store or scheduler (A-05, Out of Scope).
**Scale/Scope**: 1 owner subsection (five fields plus the block label grammar), 1 carrier block form, 1 gate row, 3 skill edits (create-tasks, implement-feature, review-feature-quality), 1 new contract-test module + 19 fixtures, 6 files mirrored byte-identically into `.specify/`.

**Execution record (concurrency)**: `requested=1`; `effective=not_evaluated`; `effective_reason=dependency-edge`. The stage's representable units were enumerated before the shape was chosen: U1 research/measurements (one Explore delegation — a read-only delegation, not a concurrency carrier), U2 `plan.md`, U3 `data-model.md`, U4 the three contracts, U5 `quickstart.md` + `feature-ref.md`, U6 Feature Integration edits, U7 gates and validators, U8 the same-author audit. Each successor consumes its predecessor's landed output — contracts reference the data model, the quickstart exercises the contracts, the registry edit follows the design set, the audit follows the landed artifacts — so the chain is serial under the condition-bound code `dependency-edge` from `shared/declarations/facts/serial-reason.yaml`; the evidence form is the predecessor unit id plus its completion pointer (the files written and `test-evidence/plan-audit.md`). No per-unit dispatch intervals were recorded, so `effective` is the literal `not_evaluated`, never a number (`shared/declarations/facts/effective-concurrency.yaml`).

## Plan Assumptions

Plan-stage adjudications under the unattended assignment (recorded, not asked):

- **PA1 — Same-author scoring is delegated**: the Constitution Check and the Post-Generation Quality Gate score artifacts this run authored in a `requirements → plan` chain without a break, so detection is delegated to fresh-context read-only subagents in three disjoint scopes (Constitution Check / artifact and pipeline hygiene / decision-tension semantics) per `.specify/shared/workflow/objective-analysis-gate.md`; the dispatches carry the fast-fail injection clause and require an explicit anomaly line on return. Findings, propagation surfaces and dispositions land in `test-evidence/plan-audit.md`; that record also discloses that the first dispatch batch omitted the injection clause. The audit is detection only; this author validates and fixes.
- **PA2 — One labeled block per red-first observation**: the five field names are the bare STR-001…STR-005 literals fixed by the requirement; the record repeats once per observation, each block introduced by the label line `## Red-run record — <test-set label>`, and each claim resolves to the block whose label names the same test set. This reading is forced by the requirement's own material: FR-001 requires the command actually executed, verbatim, and FR-006 requires every claim to resolve — staged red-first work (the measured 113 practice, M-16: eight observation slots, each a distinct test set with its own command) cannot merge into one verbatim command without the splicing FR-001 forbids. The alternative (a single feature-level union record) is the antithesis recorded in § Decision Tensions T-001; the earlier single-record draft of this plan was falsified by T-001's discriminating evidence before implementation.
- **PA3 — The gate check uses existing commands only**: the GATE row's check is `grep`/`test` over `verification.md` — project-existing, repeatable, offline (FR-006) — plus the implement gate function's required RUN→READ step for the values a `grep` cannot judge (names/count agreement, temporal provenance). No new validator script is added (A-05).
- **PA4 — Engine behavior stays untouched**: `run-determination.py --red-first-refs` keeps readability-only validation; a non-compliant referenced file is `unsupported` under the new schema, never by engine logic (requirements Edge Cases; M-08).
- **PA5 — Review is the audit carrier; seal and status flips are transitive**: `review-feature-quality`'s existing Acceptance honesty P0 ("a red-first claim with no recorded red run") gains the owner pointer; the owner's claim rule binds every status flip and seal read, and seal's existing condition "zero unhandled P0 from the current review" carries the audit result. No seal-skill or feature-integration edit is needed.
- **PA6 — No `templates/commands/*` edit**: the emission condition (Tests Mode ON, excluding declared migration/regression exceptions) already lives in the `create-tasks` executable core; the command template delegates to that skill. Editing command templates would fan out to six per-tool copy trees with no behavioral gain.
- **PA7 — Tests Mode is ON, and this feature dogfoods the schema**: the new structural contract tests are red-first, so this feature's own `verification.md` MUST carry a valid red-run record captured at implement (capture-time duty per FR-003; dogfooding requirement per SC-006); the raw capture and the block's evidence path live under this spec's `test-evidence/`, and `notes/red-first-evidence.md` carries the same-moment evidence entry.
- **PA8 — The claim-surface closed set is exactly the four requirement classes**: the `red-first` matches outside them are the auto-generated run-determination Wrap-up parameter lines plus three non-class matches — a substring false positive ("vendored-first"), one driver-internal preserved-behavior note (`decomposition-model.md:359`, no field set, no validity rule) and one review-checklist mention inside class (iv)'s carrier (M-03, re-measured); none is a claim surface or a second schema definition, so no edit lands there. The review-checklist mention (`skills/internal/review-feature-quality/references/artifact-and-implementation-review.md:75`) is bound by **governance, not text propagation**: its owner is the SKILL.md § Acceptance honesty clause, which carries the owner pointer (C-18) and reaches the reference by path; the line is a methodology mention under FR-009's definition/mention boundary (no anchored key/label form, no value domain, no validity leg), so it is neither a claim surface outside the set nor a second definition — no seventh file and no seventh mirror pair exists.
- **PA9 — No `docs/` change**: no FR names a docs surface; the owner, carrier, gate row and skills are framework-distributed material, and `docs/` is this repo's non-shipped development documentation.

## Phase 0: Research Review

No standalone `research.md` — findings inlined below. All measurements were taken on 2026-11-30 in this worktree and saved under `test-evidence/plan-measurements.txt` unless noted.

| ID | Measurement | Result | Consequence for this plan |
|----|-------------|--------|---------------------------|
| M-01 | `flow-class-check.py --action lookup --unit-id spec:116-red-run-evidence` | `flow_class: execution`, source `declaration`, exit 0 | The stage runs the execution-class gate set unchanged; `## Document Structure` is not required and is omitted (template class condition). |
| M-02 | `red_run_` occurrences across `shared/ templates/ skills/ scripts/ src/` | 5 hits, all false positives (`_shared_run`, `_measured_run`); zero schema field definitions | The field literals are new; the SC-003 duplicate scan counts the **FR-009 unit** — anchored `^red_run_[a-z_]+=` key lines and `^## Red-run record — ` label lines, outside the owner/mirror/carrier — so prose mentions and the five false positives are not counted. |
| M-03 | `red-first` files across framework source — command `grep -rl -- 'red-first' shared/ templates/ skills/`（scope = the three distributable source trees; `scripts/` and `src/` are outside it — the three `scripts/python/` files carry the engine parameter's definition/reference and `src/` has no hit; re-measured 2026-12-01, capture `test-evidence/repair2-m03-scope.txt`） | 90 files: 87 carry the auto-generated `--red-first-refs` Wrap-up parameter line; the 3 others are `draw-diagram/references/delivery-contract.md:113` (a substring false positive — "vendored-first"), `sdd-loop-driver/references/decomposition-model.md:359` (a verification-record shape statement with no field set and no validity rule), and `review-feature-quality/references/artifact-and-implementation-review.md:75` (a review-checklist mention inside class (iv)'s carrier). | The claim-surface closed set stays the four requirement classes: none of the three is a claim surface outside the set or a second schema definition (no anchored key/label form, no validity rule); the review clause (M-11) and its reference are class (iv)'s carriers — the SKILL.md clause carries the pointer and the reference is reached from it by path (governance binding, not text propagation — PA8); no edit lands outside the six declared files. |
| M-04 | § Verification Vocabulary structure (`grep` headings 99–177) | Six-value set, five ladder fields, smoke record, four `blocked` literals; no red-run content | The new subsection lands after the smoke record, inside the existing owner section; no other owner section moves. |
| M-05 | `templates/tasks-template.md` GATE rows | GATE-1…GATE-4 present, no red-run row | The gate row is a new GATE-5, conditional; GATE-4 text is not touched. |
| M-06 | `templates/verification-log-template.md` smoke keys | `smoke_command`, `smoke_exit_code`, `smoke_evidence_path`, `smoke_comparison` at lines 125–128 | The red-run block lands beside the smoke block in the same key=value shape. |
| M-07 | `^red_run_` in the carrier template | 0 | The carrier adds the five keys; it is a declared projection, not a second owner. |
| M-08 | `run-determination.py` `--red-first-refs` validation | `read_refs_text` raises only on unreadable paths (line 576); no content parsing | The schema's validity rule is not an engine duty; engine unchanged. |
| M-09 | `create-tasks` red-first landing point | `notes/red-first-evidence.md` bullet at line 374 | Rewrite the bullet to the owner pointer + capture-time duty; keep the gate-quote rule. |
| M-10 | `implement-feature` TDD and Test-runs anchors | TDD paragraph line 136; runner-only entry line 181 | The red-observation duty lands in the TDD paragraph; the runner-only entry is untouched. |
| M-11 | `review-feature-quality` Acceptance honesty | Line 106: "a red-first claim with no recorded red run" is a P0 | Extend the clause with the owner pointer instead of adding a new dimension. |
| M-12 | `cmp` on the six edited source/mirror pairs | All pairs byte-identical | Baseline drift is zero; the plan's criterion is no NEW drift. |
| M-13 | Existing acceptance guards (`tests/contract/`) | `test_acceptance_state_machine.py`, `test_closure_acceptance_check.py`, `test_acceptance_schema_ownership.py`, `test_acceptance_premises.py`, `test_acceptance_review_composition.py`, `test_measurement_instruments.py` present | SC-004's zero-new-failure duty re-runs these existing guards; no new parity test duplicates them. |
| M-14 | Mirror baseline (`sync-mirrors.py --check --only shared --only templates --only skills/internal`) | rc 0; `templates/` 23 files, `skills/internal/` 140 files, `shared/` 134 files byte-identical (evidence `test-evidence/plan-mirror-baseline.txt`) | Mirror Obligations state "no NEW drift", never an absolute exit code. |
| M-15 | Runner probe (`test_acceptance_state_machine.py -q`) | 17 passed, exit 0, 6.29 s (evidence `test-evidence/plan-existing-smoke-guard.txt`) | The single test entry works with `SPECKIT_PYTHON=/usr/local/bin/python3`; EP-007 verified. |
| M-16 | `.specify/specs/113-surface-interface-classification/notes/red-first-evidence.md` — red-first observations | Eight `### RF-` observation slots, each a distinct test set with its own verbatim command (all dated 2026-11-28); a ninth `###` heading carries fixture samples, not an observation; no single command covers the eight sets | Staged red-first practice cannot merge into one verbatim command without the splicing FR-001 forbids; the record must repeat as one labeled block per observation (T-001, PA2). |

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.21.0 — one row per principle in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | Every design surface traces to an FR: owner definition ← FR-001/FR-002/FR-003/FR-010 (`red-run-record.contract.md` C-01…C-10); carrier/gate/skills ← FR-004/FR-005/FR-006/FR-011 (`claim-surfaces.contract.md` C-11…C-18); additive parity and distribution ← FR-008/FR-009 (`additivity-distribution.contract.md` C-19…C-26) |
| II | Feature-Centric Development | ✅ Pass | Feature 116 advances Draft → Planned on both carriers (registry row + detail); no other feature status changes; the binding was decided at clarify and is registered |
| III | Intent-Driven Development | ✅ Pass | What/why precede how: the requirement's 11 FR / 6 SC and A-01…A-07 drive the design; PA1…PA9 disclose every plan-stage adjudication; the tension record names the rejected alternative |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial — see Complexity Tracking | Template-only feature (no executable runtime code): the "tests" are structural contract tests asserting template content, canonical paths and structure — exactly the form § VII's template-only clause names; each contract clause names its planned test or its stage evidence (C-19…C-21 ride existing guards, C-22/C-23 a path-scoped empty diff); this feature's own red-first claim requires its own labeled block (SC-006, PA7); Complexity Tracking records the justified partial |
| V | AI Agent Integration Standards | ✅ Pass | No provider, config, tier or command-copy change; the edited skills keep their declared surfaces and markers |
| VI | Continuous Quality & Observability | ✅ Pass | Guards are designed to go red on mutated fixtures (mutation drill in SC-001); no symptom suppression, no `.bak` copies; the fix lands on the producing mechanisms (owner, carrier, gate, skills) rather than on one artifact instance |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | Standalone binding decided at clarify (reuse-first honoured); the status ceiling is `Planned` (no `Implemented`); deferrals stay owned by `tasks.md`; the plan set is produced from the validated spec; index + detail updated |
| VIII | Code as the Single Source of Truth | ✅ Pass | Measurements come from code and executed engines: owner structure, template keys, gate rows, engine validation site, mirror state, runner probe (M-01…M-15) |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | One owner subsection, one carrier block, one gate row, three pointer edits and structural tests; no engine, store, scanner, scheduler or new script (A-05) |
| X | Documentation Naming & Location Conventions | ✅ Pass | No new document name; the subsection follows the sibling heading form "The smoke record — …"; reserved filenames are untouched; the template files keep their mandated names |
| XI | Dogfooding (Self-Application) | ✅ Pass | Two hats named: framework sources (`shared/`, `templates/`, `skills/`) carry the mechanism and mirror into `.specify/`; the producing mechanism (owner/carrier/gate/skill) is fixed, not one artifact instance; this feature's own red-first claim is proven by its own record (SC-006) |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses the mirror engine, the single test runner and the existing stage validators; the gate check uses existing `grep`/`test`; no new tool or script |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | Named against the anchor `shared/guidelines/better-harness.md` (§ 证据纪律): strengthens Change Validation (a claimed red state is now resolvable) and Learning Capture (the capture is preserved at the moment it exists); claims rest on measured evidence; no scoring or tracking surface is added |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | The five fields are defined once in § Verification Vocabulary; the carrier is a declared projection; the gate row carries check keys; skills and prose surfaces reach by pointer (path + `§ Verification Vocabulary`); the SC-003 scan asserts zero second definitions |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | The owner prose defines each field in one line; the gate row names its check and its owner; no new human-facing surface is introduced |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | No anomaly is suppressed: an invalid or missing record is named `unsupported` and blocks, never repaired silently; plan-stage corrections are disclosed in the audit record |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | The only new directory is `tests/fixtures/red-run-evidence/`, following the declared per-feature fixtures convention; no new top-level or runtime directory; no temp root added |
| XVIII | Grounded Naming | ✅ Pass | Field names are the requirement's Shared Strings verbatim (STR-001…STR-005); the subsection name imitates the closest sibling ("The smoke record — …"); file names follow the `tests/fixtures/<feature>/` convention |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | A reader reaching `verification.md` sees whether a red-run record exists and what each field carries; the owner pointer is explicit at every claim surface |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | New tests run through the single entry with the runner's default parallel form and targeted selections; fixtures are tiny files; no new full-suite step |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | No script is added or modified; the reused engines keep their existing `--help`/`--version` and exit contracts |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | The stage anchor and rules were reloaded before each core step; direction verdicts are recorded `on-track` in the stage record |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | The change is AI-written; the review stage applies the AI review flow on the merged history; this plan adds no review ledger or approval gate |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | No command or skill is added; the three edited skills keep their existing `classification: internal` markers and programmatic contracts unchanged |

**Gates Status**: ⚠ 1 partial — Principle IV (Test-First & Contract-Driven Implementation) is `Partial (justified)` under § VII's template-only clause; see the Complexity Tracking row. No Fail row.

**Re-check after Phase 1**: 2026-11-30 — refreshed against the landed design artifacts (`data-model.md` with 6 entities / 13 invariants, `contracts/` ×3 with 26 clauses, `quickstart.md` with 6 scenarios, `feature-ref.md`, § Phase 1 summary) and the delegated audit cycle (three detection scopes plus two final reviewers of the revised tension, all recorded in `test-evidence/plan-audit.md`). No row changed status; row IV stays `⚠ Partial (justified)` — the template-only clause applies and its Complexity Tracking row is carried above; rows VII and XIII carry corrected evidence wording; no Fail row exists.

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root; a plan artifact lives under `.specify/specs/<key>/`, so a plan-directory-relative link would resolve to a path that does not exist. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 每次红跑观测一块带标签记录，而非整特性一条合并记录

- **decision**: `verification.md` 按红跑观测分块承载 red-run 记录——每块以标签行 `## Red-run record — <测试集合标签>` 起始，块内恰含五个裸键字段（STR-001…STR-005）各一次；一条声称只解析到标签覆盖同一测试集合的块。
- **antithesis**: 整特性单条合并记录（一条命令覆盖该特性全部 red-first 测试集合，单块五键，无块结构）；当特性只有一次红跑观测（单阶段、单一测试路径）时它更优——门禁只需一次固定键计数即可判完整，标签解析与块边界都不存在，声称解析退化为指向唯一记录。
- **binding_constraints**:
  - pole_a: 记录的命令与失败清单必须是同一次真实执行的原样捕获——不得为凑成一条记录而拼接多次运行的输出，也不得对已变化的树补跑合并。
  - pole_b: 完整性必须由对五个固定键名的单次扁平计数判定——块标签行与块边界不得进入门禁判定，门禁命令不得需要结构性解析。
- **discriminating_evidence**: 打开 `.specify/specs/113-surface-interface-classification/notes/red-first-evidence.md`，列出其全部红跑观测槽位（文件内逐个编号）各自的逐字命令及其记录时点；二值判定：这些命令与记录时点能否在不拼接、不补跑的前提下合并为一条逐字命令——能合并且不改变任一捕获，则本决策被证伪；不能合并，则合并记录形态被证伪、本决策成立。
- **expected_sacrifice**: SC-002 Source ↓ 夹具矩阵按块形态计测：逐块完整性与标签解析要求夹具覆盖单块、双块、逐块缺键、重复键与孤儿键等状态，并逐例断言判定结论与点名消息——代价在该源的逐例断言结果上计收。
- **revision_trigger**: 连续两个声称 red-first 的特性实际只发生一次红跑观测、且其声称从未引用块标签（review 或 analyze 点名 ≥1 次）→ 重开，回退整特性单记录形态并同步删减块语法；或出现只接受扁平单记录的外部消费者 → 重开评估。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/116-red-run-evidence/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # No standalone research.md — findings inlined in § Phase 0 above.
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (3 contracts)
├── feature-ref.md       # Phase 1 output
├── notes/               # red-first evidence entries + pre-change measurements + quickstart run log
├── test-evidence/       # Gate captures, measurements, the plan audit and the analyze records
├── coverage-baseline.txt # Clause-coverage baseline frozen at tasks generation
├── baseline-failed.txt  # Failure-name baseline (owner: /speckit.implement `**Test runs**`)
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/workflow/acceptance-hardening.md                # Owner extension: § Verification Vocabulary gains "The red-run record — five fields, one labeled block per red-first observation" (fields + block label grammar + validity/claim/capture rules)
templates/verification-log-template.md                 # Declared carrier: the red_run_* block, present exactly when the feature claims red-first
templates/tasks-template.md                            # § Completion Gate gains the conditional GATE-5 red-run row
skills/internal/create-tasks/SKILL.md                  # Tests-Mode emission duty + the notes/red-first-evidence.md landing point rewritten to the owner pointer
skills/internal/implement-feature/SKILL.md             # TDD section records the red observation at the moment of the run
skills/internal/review-feature-quality/SKILL.md        # Acceptance honesty P0 clause gains the owner pointer
tests/contract/test_red_run_record.py                  # NEW structural guard: owner definition, fixture matrix, pointer/duplicate scan
tests/fixtures/red-run-evidence/                       # NEW read-only fixture set: one verification.md per validity state + one no-claim sample
```

**Structure Decision**: extends the existing acceptance-hardening ownership layering (one owner in `shared/workflow/` → declared carrier in `templates/` → gate row in `templates/tasks-template.md` → producing skills in `skills/internal/` → structural guard in `tests/contract/`) rather than creating a new layer. No new top-level directory, runtime directory, store or script is added; within the spec tree the standard `notes/` evidence directory is created and `test-evidence/` is used (it already exists), and the only new repository test directory is the per-feature fixture set, following the declared `tests/fixtures/<feature>/` convention.

### Mirror Obligations

Baseline measured before the edit (2026-11-30): `sync-mirrors.py --check --only shared --only templates --only skills/internal` rc 0 — `templates/` 23 files, `skills/internal/` 140 files, `shared/` 134 files byte-identical (`test-evidence/plan-mirror-baseline.txt`). The criterion below is **no NEW drift on the pairs this spec touches**, never a pre-written absolute verdict.

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` | `python3 scripts/python/sync-mirrors.py --check --only shared` — no NEW drift vs the measured baseline; `cmp` on the pair |
| `templates/verification-log-template.md`, `templates/tasks-template.md` | `.specify/templates/verification-log-template.md`, `.specify/templates/tasks-template.md` | same mirror check `--only templates` — no NEW drift; `cmp` on each pair |
| `skills/internal/create-tasks/SKILL.md`, `skills/internal/implement-feature/SKILL.md`, `skills/internal/review-feature-quality/SKILL.md` | `.specify/skills/internal/<name>/SKILL.md` (nested runtime layer) | same mirror check `--only skills/internal` — no NEW drift; `cmp` on each pair |
| `tests/contract/test_red_run_record.py`, `tests/fixtures/red-run-evidence/` | none — tests and fixtures are not distributed | no mirror duty |
| `templates/commands/*` | none — not edited (PA6); no per-tool copy regeneration is triggered | `python3 scripts/python/regen-command-copies.py --check` rc 0 measured before the edit (`test-evidence/plan-regen-copies-baseline.txt`); the criterion is that it stays rc 0 |

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | § Verification Vocabulary is the sole owner of the verification vocabulary and currently defines no red-run record, so the new subsection is additive there and nowhere else | M-04 (headings 99–177; no red-run content); M-02 (`red_run_` schema hits = 0); owner header block names the section as owned | verified | — |
| EP-002 | `templates/verification-log-template.md` is byte-identical to its mirror and carries no `red_run_` key, so the carrier block is a pure addition | M-06, M-07, M-12 | verified | — |
| EP-003 | `templates/tasks-template.md` § Completion Gate carries GATE-1…GATE-4 and no red-run row, so GATE-5 is additive and GATE-4's text is untouched | M-05 | verified | — |
| EP-004 | The four claim-surface carriers exist at the named paths with the anchors this plan edits, and each is mirror-identical | M-09, M-10, M-11, M-12 | verified | — |
| EP-005 | `run-determination.py --red-first-refs` validates readability only, so the schema's validity rule requires no engine change | M-08 (`scripts/python/run-determination.py:571–578`) | verified | — |
| EP-006 | The mirror baseline for the three touched pairs is zero-drift, so "no NEW drift" is a measurable criterion | M-14 (`test-evidence/plan-mirror-baseline.txt`) | verified | — |
| EP-007 | The single test entry runs with `SPECKIT_PYTHON=/usr/local/bin/python3` in this worktree and the existing acceptance guards are green | M-15 (`test-evidence/plan-existing-smoke-guard.txt`, 17 passed) | verified | — |
| EP-008 | CPython `>=3.8` stdlib plus the existing pytest suffices for the new structural tests with zero new dependencies | `pyproject.toml` `requires-python`; M-15; no new import in the planned guard | verified | — |
| EP-009 | The requirement's claim-surface closed set excludes the `red-first` matches outside it — the 87 Wrap-up parameter lines plus the three non-class matches (substring false positive; the `decomposition-model.md:359` driver note with no field set/validity rule; review-checklist mention inside class (iv)'s carrier) — so no edit is owed there | M-03 (re-measured 2026-12-01: `grep -rl -- 'red-first' shared/ templates/ skills/` → 90 files, classification per row; the round-1 capture's 93 includes the three `scripts/python/` engine-side files; capture `test-evidence/repair2-m03-scope.txt`) | verified | — |
| EP-010 | The Schema Uniqueness guard's subject (the three column-declaration tables) is unaffected by a two-column Field/Content table added inside § Verification Vocabulary, because the smoke record already uses that same table shape there | `acceptance-hardening.md` § Schema Uniqueness (subject = the three column-declaration tables); M-04 | verified | — |

## Inherited Blockers

Dependency set: none.

Basis: this feature's obligations are defined by its own requirements; the trigger evidence (Feature 114 review-r1 § F2 / REC-114-02, Feature 113 review F2/F15 as the recurrence note) is cited as rationale, not consumed as a dependency artifact, and Feature 114 keeps its `Ready for Review` status untouched. No verification row, deferred task or premise is inherited.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| IV. Test-First & Contract-Driven Implementation — `⚠ Partial (justified)` (template-only) | The feature ships no executable runtime code: the deliverables are one Markdown owner subsection, one carrier block form, one gate row and three skill pointer edits; the only executable output is the structural contract test module, which verifies template content, canonical paths and structure — the exact class constitution § VII's NON-NEGOTIABLE **Template-only features** clause names ("tests" verify template content, canonical paths, and structure instead). | A `✅ Pass` verdict is rejected: the clause mandates `Partial (justified)` for template-only features, and sibling template-only plans (031/032/051/052/060/062) record the same Partial route. Declaring runtime Test-First would posit an application this feature does not ship, and an all-pass verdict would misreport the workflow gate. |

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts read from the written files, 2026-11-30):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 6 entities (E-1…E-6), 13 invariants (I-01…I-13), 11 validation rules |
| Contracts | [`contracts/`](./contracts/) | 3 files, 26 clauses: `red-run-record.contract.md` (10: C-01…C-10), `claim-surfaces.contract.md` (8: C-11…C-18), `additivity-distribution.contract.md` (8: C-19…C-26) |
| Quickstart | [`quickstart.md`](./quickstart.md) | 6 scenarios: S-1 and S-2 executed with captures under `test-evidence/`; S-3…S-6 disclaimed per example with premises and planned-test pins |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | Feature 116 binding, delivery surfaces, mirror map, FR-001…FR-011 → clause map, SC-001…SC-006 → evidence map |
| Research | (inlined in § Phase 0) | 15 measurements M-01…M-15; no standalone `research.md` |

Count provenance (each command was run and its output read; pattern scope stated): entities `grep -cE '^## E-[0-9]'` and scenarios `grep -cE '^## S-[0-9]'` count heading prefixes only; invariants `grep -cE '^\| I-[0-9]{2} \|'` and EP rows `grep -cE '^\| EP-[0-9]{3} \|'` count row prefixes only; clause counts `grep -cE '^- \*\*C-[0-9]{2}\*\*'` (per contract) count clause bullets only, and cannot match in-prose mentions; the validation-rule count is a section-scoped `awk` row count excluding the table header (11 data rows).