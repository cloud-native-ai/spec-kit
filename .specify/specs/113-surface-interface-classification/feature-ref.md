# Feature Reference — Surface Interface Classification（表面接口分类）

**Requirement → Feature**: `113-surface-interface-classification` → **Feature 113** Surface Interface Classification（表面接口分类）
**Status**: Planned (advanced by this plan from Draft; ceiling `Planned`)
**Spec**: `.specify/specs/113-surface-interface-classification/requirements.md` (18 FR / 6 SC; A-01…A-08; three clarify rulings)
**Plan**: `.specify/specs/113-surface-interface-classification/plan.md`
**Owner**: `shared/definitions/surface-interface-definitions.md` (new) — one owner page; no second data file

## 1. Binding

Feature 113 is a standalone feature, not a slice of an existing feature. The clarify ruling (2026-11-28) found no existing feature covering command/skill surface facing as a whole: 069 owns the `flow_class` axis, 089 owns the script flag contract and the `classification` marker carrier, 062/080 are humanize slices, 051 is readability discipline and 083 is meta-skill governance. The registry row and the detail file `.specify/features/113-surface-interface-classification.md` are the tracking carriers; this plan advances both to `Planned` and lands no `Implemented` transition.

## 2. Delivery surfaces

| Surface | Path | Form | FR |
|---------|------|------|-----|
| Owner page | `shared/definitions/surface-interface-definitions.md` | new: principle, closed vocabulary and equivalence, criterion, response contract, programmatic contract, fail-closed addressing, migration rules, boundaries | FR-001, FR-002, FR-005…FR-010, FR-013, FR-017, FR-018 |
| Marker carrier | `shared/definitions/script-interface-definitions.md` | §1.5 provenance test becomes distribution-layer path; marker key/grammar item added | FR-002 |
| Checker | `scripts/python/surface-interface-check.py` | new read-only stdlib engine: `check` / `inventory` / `lookup` | FR-003, FR-004, FR-008, FR-011, FR-018 |
| Checker consumer | `scripts/python/script-interface-check.py` | marker limb removed from the Declared Exceptions recompute and `--emit-rule` | FR-002 |
| Command templates | `templates/commands/*.md` (33) | `classification: external` marker + `## Default Response` block; `skills.md` run-intent guard | FR-003, FR-005…FR-009, FR-014, FR-015 |
| External skills | `skills/external/*/SKILL.md` (18) | `## Default Response` blocks; humanize-conclusion mode/report edits and the runtime owner-pointer update | FR-005…FR-010, FR-013 |
| Internal skills | `skills/internal/*/SKILL.md` (43) | `## Programmatic Contract` blocks with `human_entry`; `run-skills` machine-only declaration | FR-008 |
| Authoring schema | `templates/skills-template.md`, `skills/external/create-skills/SKILL.md` | required `classification` field in the scaffold and creation validation; guards `test_surface_interface_contract.py::test_skills_template_requires_classification`, `::test_create_skills_skeleton_requires_classification` | FR-014 |
| Generator | `src/specify_cli/__init__.py` | `generate_commands` copies the classification into each per-tool copy's marker line | FR-003 |
| Governance pointers | `templates/constitution-template.md`, `.specify/constitution.md`, `templates/instructions-template.md`, `.specify/instructions.md`, `shared/definitions/framework-map.md`, `templates/skills.md` / `.specify/skills.md` | pointer-shaped principle and ambient section; owner/checker row; skill-guide pointer | FR-001, FR-015, FR-016 |
| Documentation | `docs/concepts/surface-interface.md` (new), `docs/reference/commands/*.md` (31 facing lines), `docs/reference/skills/specification.md` | presentation projections with a drift guard; no usage block taught as the human default | FR-015 |
| Fixtures / guards | `tests/fixtures/surface-classification/`, `tests/unit/test_surface_interface_check.py`, `tests/contract/test_surface_interface_contract.py`, `test_surface_interface_declarations.py`, `test_humanize_session_summary.py`, plus the updated pins (`test_humanize_command_surface.py`, `test_script_interface_contract.py`, `test_qoder_command_frontmatter.py`, constitution count guards) | red-first fixtures and reverse samples | FR-003, FR-004, FR-010, FR-012, FR-014 |

## 3. Mirror and generated-copy map

| Source | Copies | Verify |
|--------|--------|--------|
| `shared/definitions/surface-interface-definitions.md` (new), `script-interface-definitions.md`, `framework-map.md` | same relative paths under `.specify/shared/definitions/` | `sync-mirrors.py --check` — no NEW drift vs baseline (rc 0 measured 2026-11-28) |
| `skills/external/*/SKILL.md`, `skills/internal/*/SKILL.md` | external flat under `.specify/skills/<name>/`; internal under `.specify/skills/internal/<name>/` | same mirror check — no NEW drift |
| `scripts/python/surface-interface-check.py` (new), `script-interface-check.py` | `.specify/scripts/python/` (strict pair) | same mirror check — no NEW drift; both copies answer `--help` / `--version` |
| `templates/commands/*.md` (33) | `.claude/commands/speckit.<stem>.md`, `.github/prompts/speckit.<stem>.prompt.md`, `.qoder/commands/speckit.<stem>.md`, `.opencode/command/speckit.<stem>.md` via `regen-command-copies.py`; no `.specify/templates/commands/` mirror (retired) | `regen-command-copies.py --check` rc 0 after regeneration; the only copy change is the classification token in the marker line |
| `templates/skills-template.md`, `templates/instructions-template.md`, `templates/constitution-template.md` | `.specify/templates/` | mirror check — no NEW drift |
| `src/specify_cli/__init__.py` | none | generator tests plus `regen-command-copies.py --check` |
| `docs/*` | none — `docs/` is development documentation, never shipped | docs drift guard in `test_surface_interface_declarations.py` |
| test files | none — tests are not distributed | no mirror duty |

## 4. Requirement → design coverage

| FR | Contract clause / plan location |
|----|--------------------------------|
| FR-001 | surface-classification C-112; rollout C-610; plan § Project Structure (owner page + pointers) |
| FR-002 | surface-classification C-101, C-102; marker-migration C-501…C-508 |
| FR-003 | surface-classification C-103, C-106, C-107, C-108; checker C-202, C-205, C-208, C-210 |
| FR-004 | surface-classification C-103, C-104, C-105; checker C-201…C-204, C-209 |
| FR-005 | human-facing C-301, C-302, C-305, C-307 |
| FR-006 | human-facing C-303, C-304; C-311 |
| FR-007 | human-facing C-307, C-308, C-309 |
| FR-008 | machine-facing C-401…C-407; checker C-206 |
| FR-009 | human-facing C-305, C-306 |
| FR-010 | human-facing C-311, C-312 |
| FR-011 | surface-classification C-108; checker C-204, C-210; rollout C-601, C-602, C-604, C-608 |
| FR-012 | marker-migration C-505, C-506, C-508; machine-facing C-408; rollout C-603, C-605, C-606, C-609 |
| FR-013 | human-facing C-301, C-310 |
| FR-014 | rollout C-610; plan § Source Code (`skills-template.md`, `create-skills`); surface-classification C-104 |
| FR-015 | surface-classification C-111; machine-facing C-409; rollout C-610; plan D-012 |
| FR-016 | surface-classification C-112; machine-facing C-410; rollout C-610 |
| FR-017 | surface-classification C-110; C-102 |
| FR-018 | surface-classification C-109; checker C-203; machine-facing C-403 |

## 5. Success criteria → evidence map

| SC | Path | Evidence planned |
|----|------|------------------|
| SC-001 classification coverage 100% | supporting | `surface-interface-check.py --action check` zero findings on the authoritative tree; coverage block counts 94 surfaces in framework-source mode; red fixtures prove named failures |
| SC-002 no bare usage default on external surfaces | final | declaration guard over the runtime-enumerated external surfaces (33 commands + 18 external skills at plan time) asserting no default response is a bare usage/flag matrix; humanize fixture runs S-4/S-5; both limbs are machine assertions through the single test entry — no sampled manual judgement (requirements A-09) |
| SC-003 humanize no-arg five-section summary, empty and unattended honesty | final | `test_humanize_session_summary.py` (populated/empty/unattended fixtures); quickstart S-4/S-5 |
| SC-004 internal contracts and fail-closed addressing | supporting | declaration guard for 43 internal skills; `test_surface_interface_contract.py::test_skills_run_intent_guard`; quickstart S-6 |
| SC-005 zero regression | supporting | batch machine-contract diff (empty except the two substitutions); mirror/copy no-new-drift; test name comparison; quickstart S-1/S-7 |
| SC-006 single owner and template enforcement, checker can go red | supporting | owner/pointer guards; `test_surface_interface_contract.py::test_marker_carrier_split`, `::test_no_second_data_file`, `::test_skills_template_requires_classification`, `::test_create_skills_skeleton_requires_classification`; red fixture for the checker; quickstart S-3 |

## 6. Intentional substitutions

| # | What changed | Why | Recorded evidence |
|---|--------------|-----|-------------------|
| 1 | `script-interface-definitions.md` §1.5's third-party test drops the `classification` limb (path-only) and `script-interface-check.py` drops `_skill_declares_external()` / the marker limb in `--emit-rule` | the marker now carries only facing (FR-002; clarify ruling) | equivalence over 61 skills: old 18 = new 18, divergences 0 (`test-evidence/plan-equivalence.txt`); tests updated: `test_script_interface_contract.py` (marker-limb / `--emit-rule`); flags, exits and schemas otherwise unchanged |
| 2 | `/speckit.humanize` with no parameters becomes a session summary instead of the empty-call `no-input` refusal | FR-010 requires the summary; the options-only refusal remains | `test_humanize_command_surface.py` IP-05 updated (four→five rows), IP-07 anchors preserved; `test_humanize_session_summary.py` added; machine grammar (options, exits, output semantics) unchanged; zero-regression measured by the preserved IP-07/IP-08/IP-09 anchors and the options-only refusal test |

**批准载体（analyze U-02 回写，2026-11-28；定义见 requirements FR-012）**：上表两条替代由本特性的运行授权（无人值守派发）批准；批准记录随替代记录落盘——替代 1 进 `test-evidence/rollout-B0.md`（含下游再初始化路径，C-508），替代 2 进批次 B2 证据（T045）。

## 7. Batch map

| Batch | Family | Scope | Evidence |
|-------|--------|-------|----------|
| B0 | foundation | owner page, marker schema, checker, generator projection, §1.5 migration | checker green on the source tree except the expected command markers before B1; equivalence run |
| B1 | commands | 33 markers + 33 response blocks, `/speckit.skills` guard, copies regenerated, 31 docs facing lines | inventory, change list, copy diff, declaration guard |
| B2 | external skills | 18 response blocks, humanize mode/report changes and the runtime owner-pointer update, humanize doc line | inventory, change list, humanize tests, docs drift guard |
| B3 | internal skills | 43 contract blocks with `human_entry`, `run-skills` declaration | inventory, change list, declaration guard, fail-closed fixture |
| B4 | templates and docs | skills authoring schema, framework map, skills.md pointer, concept page, constitution/instructions pointers | template guard, docs guard, governance flow records |

## 8. Dependencies and boundaries

- Depends on 089 (marker carrier and script-interface checker) and 062/080 (humanize mode routing and report shape). The inherited-blockers dispositions are `not-applicable` with reasons in `plan.md`.
- Does not change the `flow_class` axis, the probe `kind` axis, tool records, the 33/61 count baselines or the flow-class 94-unit ledger.
- No new command, skill, network behavior, dispatch mechanism, runtime store or `.gitignore` rule.