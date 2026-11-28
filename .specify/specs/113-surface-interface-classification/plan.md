# Implementation Plan: Surface Interface Classification（表面接口分类）

**Branch**: `113-surface-interface-classification` | **Date**: 2026-11-28 | **Spec**: `.specify/specs/113-surface-interface-classification/requirements.md`
**Requirement → Feature**: `113-surface-interface-classification` → Feature 113 Surface Interface Classification（表面接口分类）
**Input**: Specification from `.specify/specs/113-surface-interface-classification/requirements.md` (18 FR / 6 SC; Assumptions A-01…A-08; three clarify rulings recorded 2026-11-28), the project constitution v1.20.0, and the measured carriers in `research.md`.

## Summary

Fix the principle “human entries speak natural language, machine entries speak programmatic contracts” in one owner page, give every command and skill exactly one closed-binary classification (`external` / `internal`), add a deterministic read-only checker that derives the single surface inventory at runtime and names missing, duplicate, conflicting or dangling declarations, and roll the change through the four existing surface families (commands, external skills, internal skills, templates and docs) in batches with zero-regression evidence. The reused `SKILL.md` `classification` marker becomes single-meaning for facing; its old provenance consumer in `script-interface-definitions.md` §1.5 migrates to the distribution-layer path as a recorded substitution. The triggering defect — `/speckit.humanize` answering a no-argument call with a usage block — becomes the first instance: a no-arg call summarizes the current session in the existing five-section report shape, with no executor dispatch, no write and no fabricated facts. The feature adds no command, no skill, no network behavior, no second dispatch mechanism and no second classification data file.

## Technical Context

**Language/Version**: Python `>=3.8` standard library only for the new checker (`scripts/python/surface-interface-check.py`); the command-copy generator change stays inside the existing CPython CLI (`src/specify_cli/__init__.py`); Markdown for the owner page, contracts, docs and surface declarations.
**Primary Dependencies**: none new — the checker consumes the CPython stdlib and the shared `script_interface_cli.guard_argv` convention; the work also reuses `sync-mirrors.py`, `regen-command-copies.py`, `run-tests.sh`, `pre-analyze-check.py`, `validate-decision-tensions.py` and `workspace-guard.py`.
**Storage**: no store. Fixtures are tracked under `tests/fixtures/surface-classification/`; the checker writes nothing; no runtime directory and no `.specify/.gitignore` change.
**Testing**: `bash scripts/bash/run-tests.sh` (pytest, parallel default, targeted selections forwarded). This worktree's default interpreter ladder finds no pytest; `SPECKIT_PYTHON=/usr/local/bin/python3` (3.11.11 / pytest 8.4.2) was measured collecting successfully (research M-029). Red-first fixtures live under `tests/fixtures/surface-classification/`.
**Target Platform**: the framework repository (framework sources plus client-runtime mirrors); downstream installations receive the owner page, the checker, the generator metadata line and the surface declarations through the existing publish → install → `specify init` flow.
**Project Type**: CLI / documentation framework — no application runtime, no scheduler, no UI, no service load.
**Performance Goals**: N/A for service load; the checker is a single-pass enumeration of the authoritative tree (94 units in framework-source mode) with no network and no write; the inventory view is derived per run, never cached.
**Constraints**: one owner page and one derived inventory (no second hand-written list, no second classification data file); the `classification` marker carries one meaning (facing); no new attribute is introduced; the marker key and grammar remain at `shared/definitions/script-interface-definitions.md`; command/skill counts stay 33 / 61 and the flow-class 94-unit ledger is unchanged; the new principle lands through the constitution flow and the ambient section through the instructions flow; docs are this repo's development documentation, never shipped; zero regression on existing machine contracts except the two recorded substitutions (marker provenance migration; humanize empty-call behavior explicitly required by FR-010); the pinned governance counts move in the same change that lands the principle.
**Scale/Scope**: 1 owner page, 1 checker, 1 generator change, 33 command templates + 4 generated copy trees, 61 skill declarations (18 external response blocks, 43 internal contract blocks), 31 existing command docs, 6 design contracts, 4 rollout batches over foundation step B0, red-first fixtures and guards.

**Execution record (concurrency)**: `requested=1`; `effective=not_evaluated`; `effective_reason=dependency-edge`. The stage's units were enumerated before the shape was chosen: U1 research (measured baselines and design points), U2 `plan.md` design decisions, U3 `data-model.md`, U4 the six contracts, U5 `quickstart.md` + `feature-ref.md`, U6 Feature Integration edits, U7 gate runs, U8 same-author audit. Each successor is blocked by its predecessor — contracts reference the data model, the quickstart exercises the contracts, the registry edit follows the design set, the audit follows the landed artifacts — so the chain is serial under the condition-bound reason code `dependency-edge` from `shared/declarations/facts/serial-reason.yaml` (evidence form: predecessor unit id plus its completion verdict pointer; the pointers are the files written and the `test-evidence/plan-stage-2026-11-28.md` record). One native Explore delegation served U1 as a single read-only delegation, which is not a concurrency carrier under `shared/definitions/subagent-definitions.md` § Three Execution Modes and is not counted as one. No per-unit dispatch intervals were recorded, so `effective` is the literal `not_evaluated`, never a number.

## Plan Assumptions

Plan-stage adjudications under the unattended assignment (not user questions):

- **PA1 — Same-author scoring is delegated**: the Constitution Check and the Post-Generation Quality Gate score artifacts this run authored. A fresh-context read-only subagent audits the landed set in two disjoint scopes (plan/research/data-model; contracts/quickstart/feature-ref) under `.specify/shared/workflow/objective-analysis-gate.md`; the findings, their propagation surfaces and the dispositions are recorded in `test-evidence/plan-audit.md`. The audit is detection only; the author validates and fixes.
- **PA2 — §1.5 provenance signal is the distribution layer**: the third-party test becomes “the script sits under `skills/external/<name>/`” alone (research D-008). This is the unique reading that satisfies both binding constraints — the marker carries only facing (clarify ruling) and the provenance test must not read facing (FR-002) — so no plan-level antithesis exists to record.
- **PA3 — The command namespace is the human-entry layer**: every `templates/commands/*.md` surface is `external` by convention; an `internal` command is a `command-entry-conflict` finding. Internal surfaces are skills and scripts, never chat commands.
- **PA4 — Humanize no-arg becomes a session summary**: the mode table gains a fifth top-down row keyed on the declared `options_present` input (`session-summary`) while options-only invocations keep the existing `no-input` refusal (research D-006). The old empty-call refusal is a human-facing behavior explicitly replaced by FR-010 and recorded as an FR-012 substitution.
- **PA5 — A new checker, not an extension**: the classification axis has its own owner and its own findings; extending `flow-class-check.py` would merge two independent axes, and extending `script-interface-check.py` would mix flag-contract probes with declaration enumeration. The new engine follows the sibling conventions (argparse, actions, `--format`, exits 0/1/2).
- **PA6 — Existing skill markers are accepted as facing declarations**: all 61 markers are valid under the facing reading and align with their layers (measured 0 mismatches); the plan does not reclassify any skill. A future mismatch is a checker finding, not a silent pick.
- **PA7 — Projection inheritance is a generator obligation**: per-tool command copies carry the classification as a metadata token in their existing AUTO-GENERATED first line; `.qoder` frontmatter and the other tools' formats stay unchanged. Mirrors and copies are never enumerated in framework-source mode.
- **PA8 — Tests mode is ON**: red-first fixtures and contract/unit tests are written before implementation; executions go through the single runner. The default ladder's missing pytest is an environment fact, not a waiver; `SPECKIT_PYTHON` is the measured workaround.
- **PA9 — Two command docs are a pre-existing gap**: `docs/reference/commands/status.md` and `measure.md` are absent (research M-032). FR-015 governs existing user documentation; adding those two docs is outside this plan and is disclosed rather than silently repaired.
- **PA10 — Constitution landing goes through its own flow**: the new pointer principle is added by `/speckit.constitution` (template + live + `manage-constitution` MUST-include list + count guards), per requirements A-05. This plan supplies the pointer text and the affected count pins; it does not hand-edit the constitution.
- **PA11 — Requirements premise cells corrected upstream**: the § Runtime Stack `Premises` cells carried prose instead of `EP-NNN` ids (duty ① of `shared/workflow/acceptance-hardening.md` § Execution Premises). The plan replaces those cells with the EP ids defined below, extends RS-006's `FR` cell to FR-011/FR-018, and adds RS-008 for the humanize runtime surface (FR-010, EP-007); no FR/SC/STR id changes and the requirements validator is re-run once. The change is disclosed in the plan-stage record.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.20.0 — one row per principle in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | Every design surface traces to FRs: classification vocabulary/marker ← FR-002/FR-003/FR-017 (surface-classification C-101…C-112); inventory/checker ← FR-003/FR-004/FR-011/FR-018 (checker C-201…C-210); human response ← FR-005…FR-007/FR-009/FR-010/FR-013 (human-facing C-301…C-312); machine contract ← FR-008 (machine-facing C-401…C-410); migration ← FR-002/FR-012 (marker-migration C-501…C-508); batches/zero regression ← FR-011/FR-012 (rollout C-601…C-610); governance/docs/templates ← FR-001/FR-014/FR-015/FR-016 (surface-classification + feature-ref § 4) |
| II | Feature-Centric Development | ✅ Pass | Feature 113 advances Draft → Planned in both carriers (index row + detail); no other feature status changes; the bound Feature was created at clarify and is registered |
| III | Intent-Driven Development | ✅ Pass | What/why precede how: `research.md` records 38 measurements and 14 resolved design points; contracts state normative interfaces; PA1…PA11 disclose adjudications |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | Red-first fixtures are named per contract (research D-013); every contract clause maps to a planned test in its traceability table; acceptance scenarios become the quickstart scenarios, and US5 acceptance scenario 2's completion legs are machine-executed (classification check + the SC-002 declaration-guard/fixture pair, carried by quickstart S-2/S-4/S-5/S-8); the tests mode is ON (PA8) |
| V | AI Agent Integration Standards | ✅ Pass | No provider/config/tier change; command copies regenerate through the canonical generator and keep their tool formats |
| VI | Continuous Quality & Observability | ✅ Pass | The checker names every defect and never silently picks a side; fail-closed addressing; no `.bak` copies; guards are designed to go red on doctored fixtures |
| VII | Specification-Plan-Task-Implementation Workflow (Workflow Gates — NON-NEGOTIABLE) | ✅ Pass | The Workflow Gates block is honored: standalone binding decided at clarify (reuse-first), the status ceiling is `Planned` with no regression, deferrals are owned by `tasks.md`, and the plan set is produced from the validated spec; Feature Index and detail updated |
| VIII | Code as the Single Source of Truth | ✅ Pass | Measurements come from code and executed engines: inventory, consumers, copy formats, generator function, mirror/copy baselines, flow-class inventory, test-entry behavior (research M-001…M-038) |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | One on-demand stdlib checker; no scheduler, UI, dashboard, registry or second data file; the standard declaration forms avoid 94 copies of boilerplate; no new runtime service |
| X | Documentation Naming & Location Conventions | ✅ Pass | `docs/concepts/surface-interface.md` and the existing `docs/reference/commands/<stem>.md` names follow the path-is-semantic rule; no reserved filename is reused; the owner page follows the `shared/definitions/*-definitions.md` sibling convention |
| XI | Dogfooding (Self-Application) | ✅ Pass | Two hats named: the owner page, checker, generator and surface declarations land in framework sources and ride mirror/init; the Feature detail update is the client-runtime side; the generator change is a mechanism fix, not an instance patch |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses the mirror/copy generators, the single test entry, the shared script guard, the pre-analyze and tension validators; the one new engine is a distinct capability with no existing Tool record |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | Strengthens Task Understanding (a surface's consumer and default response are declared) and Change Validation (the checker fails by name); claims rest on measured evidence; no score or tracking surface is added |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | The principle and vocabulary live only in the new owner page; the marker key/grammar stay at `script-interface-definitions.md`; the inventory is derived, never written; docs lines are drift-checked projections; the flow-class axis stays separate |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | The human response contract fixes observable-fact grounding, plain-language default responses, explicit empty and unattended honesty, and anchors; the declaration block is per surface |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | Conflicts are named, never silently resolved; an unreadable or truncated tree is a non-green state; a missing human entry is stated as `none`; the plan-stage corrections (PA11) are disclosed |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | No new top-level or runtime directory; `tests/fixtures/surface-classification/` follows the declared per-feature fixtures convention; no temp root is added |
| XVIII | Grounded Naming | ✅ Pass | Names come from the spec's Shared Strings (`external`, `internal`, `human-facing`, `machine-facing`); `surface-interface-check.py` follows the `script-interface-check.py` / `flow-class-check.py` siblings; the owner page follows the `*-definitions.md` family |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | The inventory view exposes surface, kind, classification, source and path; declarations name their triggers; `human_entry` names the human path; names and paths are projections of the owner page |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | New tests run through the single entry with the runner's default parallel form and targeted selections; no second runner and no new full-suite step |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | The new checker answers `-h`/`--help`/`--version` via the shared guard, rejects undeclared options non-zero, and is read-only; `script-interface-check.py`'s interface keeps its flags and exits |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | The stage anchor and rules were reloaded before each core step; direction verdicts are recorded `on-track` in the plan-stage record |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | The change is AI-written; the review stage applies the AI review flow on the merged history; this plan adds no review ledger or approval gate |

**Gates Status**: ✅ All 23 gates pass — no Fail or Partial row; Complexity Tracking is N/A.

**Re-check after Phase 1**: 2026-11-28 — refreshed against the landed design artifacts (`data-model.md` with 11 entities and 26 invariants, `contracts/` ×6 with 62 clauses, `quickstart.md` with 8 scenarios, `feature-ref.md`, and § Phase 1 summary). No row changed status; the evidence named above is carried by those artifacts.

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root; a plan artifact lives under `.specify/specs/<key>/`, so a plan-directory-relative link would resolve to a path that does not exist. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

N/A

本计划无 plan 级承重决策：下列四类触发均不成立，逐类说明如下。

- 不可逆：本计划的全部改动是版本控制中的增量文本、只读检查器与生成器新增的一行元数据；回滚即 revert 本特性提交，没有数据迁移、没有既有记录 schema 变更，也没有需要重建的运行期状态。
- 跨团队：`shared/definitions/script-interface-definitions.md` §1.5 的测试确属他人依赖的对外契约；该变更方向由 requirements FR-002 与 clarify 裁定固定，本计划选择的 path-only 机制同时满足两条绑定约束（标记只承载面向；来源判定不读面向），按 `shared/guidelines/decision-tension.md` § 可采纳判据第 3 条属「双赢解 / 普通取舍」而非留档张力；其对外影响以 FR-012 替代记录与 61 个技能上新旧判定 0 分歧的零回归证据承担。
- 高爆炸半径：检查器按需只读运行，生成器只新增一行分类元数据，声明块是追加文本；一次失败只影响本特性的文件与其测试，不触及运行时服务、网络或客户端已安装状态。
- 与宪法原则相关：本计划未取舍任何现有 MUST 条，23 条原则逐条 Pass；新增的指针原则经 `/speckit.constitution` 流程按其自身治理规则落地，不修改既有条款的读法。

The requirements-stage ruling on marker semantics (requirements § Clarifications, Session 2026-11-28, second question) is a load-bearing decision inherited by pointer: it lives in the requirements file, is not restated here, and its consequence for the old provenance consumer is bound by FR-002 with the zero-regression evidence required by FR-012. This plan decides only the technical mechanism (the distribution-layer path) and records that choice as PA2.

## Project Structure

### Documentation (this spec)

```text
.specify/specs/113-surface-interface-classification/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output: measurements and resolved design points
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (6 contracts)
├── feature-ref.md       # Phase 1 output
├── test-evidence/       # Gate captures, baselines, audit and stage records
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/surface-interface-definitions.md   # NEW owner page: principle, vocabulary, response/programmatic contracts, migration rules
shared/definitions/script-interface-definitions.md    # §1.5 provenance test becomes distribution-layer path; marker carrier item
shared/definitions/framework-map.md                   # owner-page and checker row
templates/commands/*.md                               # 33 classification markers + 33 default-response blocks; skills.md run-intent guard
templates/instructions-template.md                    # ambient summary-plus-pointer section
templates/constitution-template.md                    # pointer principle (landed via /speckit.constitution)
templates/skills-template.md                          # required classification field in the skill scaffold
skills/external/*/SKILL.md                            # 18 default-response blocks; humanize-conclusion mode/report edits and runtime owner-pointer update
skills/internal/*/SKILL.md                            # 43 programmatic-contract blocks with human_entry
skills/external/create-skills/SKILL.md                # skeleton and validation require classification
scripts/python/surface-interface-check.py              # NEW read-only checker: check / inventory / lookup
scripts/python/script-interface-check.py              # marker limb removed from the exception recompute
src/specify_cli/__init__.py                           # generate_commands carries classification into every copy's marker line
docs/concepts/surface-interface.md                    # NEW concept page: pointer to the owner page
docs/reference/commands/*.md                          # one facing presentation line per existing doc (31 files)
docs/reference/skills/specification.md                # classification pointer update
tests/fixtures/surface-classification/                # red-first fixtures and reverse samples
tests/unit/test_surface_interface_check.py            # checker behavior: enumeration, findings, exits, read-only
tests/contract/test_surface_interface_contract.py     # owner/marker/checker/distribution guards
tests/contract/test_surface_interface_declarations.py # declaration presence and docs drift guards
tests/contract/test_humanize_session_summary.py       # session-summary behavior and honesty
tests/contract/test_humanize_command_surface.py       # IP-05 four-to-five rows; IP-07 anchors preserved
tests/contract/test_script_interface_contract.py      # marker-limb and --emit-rule pins updated
tests/contract/test_qoder_command_frontmatter.py      # generated copy header shape updated
tests/contract/test_constitution_double_landing.py    # governance count pins
tests/contract/test_fast_fail_discipline.py           # governance count pins
```

**Structure Decision**: extends the existing framework layering (definitions → templates/commands → skills → scripts → tests) rather than creating a new layer. The owner page is new but sits in the existing definitions tree; the checker is a new sibling engine; the generator change is inside the existing CLI; surface declarations are additive blocks in existing files; the only new non-spec directory is the per-feature fixture directory `tests/fixtures/surface-classification/`, following the declared `tests/fixtures/` convention. No new top-level directory, runtime directory or store root is added.

### Mirror Obligations

Baseline measured before the edit (2026-11-28): `sync-mirrors.py --check` rc 0 (all pairs clean; `scripts/` 136 files, `shared/` 133 files byte-identical) and `regen-command-copies.py --check` rc 0. The criterion below is **no NEW drift on the pairs this spec touches**, never a pre-written absolute verdict.

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/surface-interface-definitions.md` (new), `shared/definitions/script-interface-definitions.md`, `shared/definitions/framework-map.md` | same relative paths under `.specify/shared/definitions/` | `python3 scripts/python/sync-mirrors.py --check` — no NEW drift vs the measured baseline |
| `skills/external/*/SKILL.md`, `skills/internal/*/SKILL.md` (edited/new blocks) | external flat under `.specify/skills/<name>/`, internal under `.specify/skills/internal/<name>/` | same mirror check — no NEW drift; humanize edits propagate to both layers |
| `scripts/python/surface-interface-check.py` (new), `scripts/python/script-interface-check.py` (edited) | `.specify/scripts/python/` (strict pair) | same mirror check — no NEW drift; the new engine answers `--help` / `--version` from both copies |
| `templates/commands/*.md` (33 edited), `templates/skills-template.md`, `templates/instructions-template.md`, `templates/constitution-template.md` | `.specify/templates/` for the three template files (commands pair is retired); per-tool copies `.claude/commands/speckit.<stem>.md`, `.github/prompts/speckit.<stem>.prompt.md`, `.qoder/commands/speckit.<stem>.md`, `.opencode/command/speckit.<stem>.md` via `regen-command-copies.py` | mirror check for templates; `python3 scripts/python/regen-command-copies.py --check` rc 0 after regeneration, with the only copy change being the classification token in the marker line |
| `src/specify_cli/__init__.py` | none — the CLI package is not mirrored into `.specify/` | generator behavior pinned by its tests and by `regen-command-copies.py --check` |
| `docs/concepts/surface-interface.md`, `docs/reference/commands/*.md`, `docs/reference/skills/specification.md` | none — `docs/` is this project's development documentation, never shipped | docs drift guard (`test_surface_interface_declarations.py`) compares each doc line with its source classification |
| test files under `tests/` | none — tests are not distributed | no mirror duty |

## Execution Premises

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | The existing CPython `>=3.8` stdlib stack can carry the new checker and the CLI generator edit with zero new third-party imports | `pyproject.toml` `requires-python`; research D-004 and the generator read (`src/specify_cli/__init__.py:1734-1939`); zero new imports in the design | verified | — |
| EP-002 | The single test entry can run the new tests when given a pytest-bearing interpreter; targeted selections are forwarded unchanged | `scripts/bash/run-tests.sh` ladder; measured collect with `SPECKIT_PYTHON=/usr/local/bin/python3` (4 tests, 0.12 s, 2026-11-28, research M-029) | verified | — |
| EP-003 | `classification` is the only existing per-skill classification carrier and `script-interface-check.py` is its only provenance consumer, so the §1.5 migration is contained | Repo-wide grep (research M-011…M-014); `_skill_declares_external()` read; `--emit-rule` exception limbs read | verified | — |
| EP-004 | The mirror and per-tool copy toolchain projects the new and edited files, and the generator can carry a classification metadata token into every copy without changing any tool's frontmatter format | `MIRROR_PAIRS`; `regen-command-copies.py --check` rc 0; generator marker line at `src/specify_cli/__init__.py:1919-1939`; baseline measured 2026-11-28 | verified | — |
| EP-005 | All 61 existing skill declarations are valid under the facing reading and layer-aligned, so no reclassification is needed; the 33 commands need only the new marker | Measured 18 external / 43 internal, 0 missing, 0 invalid, 0 layer mismatches (research M-003) | verified | — |
| EP-006 | The flow-class 94-unit ledger and the frozen 33 / 61 baselines stay unchanged because this feature adds no command or skill | `flow-class-check.py --action check` → 94 units / 0 findings (2026-11-28); `test_migration_distribution.py` pins 33 / 61; the plan's surface list contains no new command or skill | verified | — |
| EP-007 | Humanize's no-arg behavior is owned by one mode-routing row and pinned by one contract test, so the FR-010 change has a single carrier and a single pin to update | `references/run-mode.md` § Mode Routing row 4; `test_humanize_command_surface.py` IP-07 (research M-018/M-019) | verified | — |
| EP-008 | The constitution and instructions pointers land through their existing flows, and the pinned governance counts are the only test surfaces that must move with the new principle | `manage-constitution` MUST-include list; `generate-instructions.sh`; 1.20.0 Sync Impact Report pins template 22 / live 23 / skill 15 / watchlist 10 (research M-031) | verified | — |
| EP-009 | The framework-source and client-install trees are distinguishable by directory presence, and client command copies can carry the classification token in their generated marker line | Repo layout vs `.specify/skills.md` client layout; copy heads (research M-006/M-008); generator design (research D-003) | verified | — |
| EP-010 | The default interpreter ladder finds a pytest-bearing interpreter in the current worktree | Measured: `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`; `.venv/bin/python` isolates system site-packages (`include-system-site-packages = false`), so its `-m pytest` reports no module even though `/usr/bin/python3` itself carries pytest 8.4.2 | falsified | fallback |
| EP-011 | The docs tree can carry the new concept page and the per-command facing lines without a machine index update; the two missing command docs are a pre-existing gap | `docs/reference/commands/` 31 files, no index; `docs/reference/skills/` 13 topic docs; missing `status`/`measure` measured (research M-032); `docs/` is not shipped (M-034) | verified | — |

EP-010 is a known-bad environment fact recorded with its decision (`fallback`): plan-stage test-entry evidence uses `SPECKIT_PYTHON=/usr/local/bin/python3`; implementation runs that cannot obtain a pytest interpreter record the runner error verbatim and do not claim a green suite. The runner's default ladder itself is unchanged.

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `089`: `.specify/features/089-script-interface-contract.md`, `.specify/specs/089-script-interface-contract/verification.md`
- `062`: `.specify/features/062-humanize-command.md`, `.specify/specs/062-humanize-command/verification.md`
- `080`: `.specify/specs/080-humanize-run-output/verification.md`

**Basis for inclusion and exclusion**: 089 owns the `classification` marker carrier and the script-interface checker this feature migrates; 062/080 own the humanize mode routing and report shape this feature's no-arg instance changes. Feature 069 (flow-class) is a design precedent, not a runtime dependency — its armature is read as precedent but no record of it is consumed — and Feature 111/112 do not touch these surfaces.

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | 089:deferred_tasks | not-applicable | — | — | The deferred items are 089's own registry/status flip (T081) and its closure full-suite comparison (T086); this plan consumes 089's definitions and checker interface, not those completion measurements. |
| 2 | 079:SC-001_status | not-applicable | — | — | The partial is 080's native-dispatch evidence leg for run mode; the no-arg session summary dispatches no executor, so no dispatch evidence is inherited. |
| 3 | 079:SC-004_status | not-applicable | — | — | The partial is 080's denied-confirmation leg; the session summary performs no action that needs confirmation, so the gap does not transfer. |

The `080-humanize-run-output/verification.md` file's own first line carries the historical `079` numbering; the extracted locators therefore use `079:…`, and the join keys above reproduce them verbatim.

## Complexity Tracking

N/A — no Constitution Check row is Fail or Partial.

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts read from the written files):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 11 entities, 26 invariants, 6 state domains |
| Contracts | [`contracts/`](./contracts/) | 6 files, 62 clauses: `surface-classification.contract.md` (12), `surface-interface-checker.contract.md` (10), `human-facing-response.contract.md` (12), `machine-facing-contract.contract.md` (10), `marker-migration.contract.md` (8), `rollout-zero-regression.contract.md` (10) |
| Quickstart | [`quickstart.md`](./quickstart.md) | 8 scenarios (baseline health, inventory/coverage, red fixtures, populated session summary, empty session, internal addressing, §1.5 equivalence, docs/declaration guards) |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | Feature 113 binding, delivery surfaces, mirror map, FR-001…FR-018 → clause map, SC-001…SC-006 → evidence map |
| Research | [`research.md`](./research.md) | 38 baseline measurements + 14 resolved design points |