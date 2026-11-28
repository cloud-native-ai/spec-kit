# Rollout B4 — templates and docs family — 2026-11-28

**Batch family**: templates-docs · **Commits**: `d5ca65e10` (governance + authoring schema) + the docs half of `d2c53e5c3` and the docs-guard work of US5
**Batch state**: `verified`

## 1. Opening runtime inventory (family-restricted)

This family carries **no surfaces** (no command template, no `SKILL.md`). Its runtime reading
is the file list below, taken from the tree at batch start; the surface inventory is unchanged
from B1–B3 (`94 surfaces = 33 commands + 18 external + 43 internal`).

## 2. Change list

| Path | Change |
|------|--------|
| `templates/constitution-template.md` | new `### XXIII. Surface Interface Classification (表面接口分类)` pointer principle |
| `.specify/constitution.md` | new `### XXIV.` principle; Sync Impact Report (1.20.0 → 1.21.0); version line |
| `skills/internal/manage-constitution/SKILL.md` | MUST-include entry (15 → 16) |
| `templates/instructions-template.md` + `.specify/instructions.md` | ambient `## Surface Interface Classification (表面接口分类)` pointer section |
| `templates/skills-template.md` | required `classification` field + owner pointer |
| `skills/external/create-skills/SKILL.md` | skeleton field + missing/invalid validation |
| `shared/definitions/framework-map.md` | owner-page + checker row |
| `templates/skills.md` + `.specify/skills.md` | one-line classification pointer (dual copies byte-identical) |
| `.specify/glossary.md` | 「技能分类标注」meaning source → owner page (facing); retired dependency reading recorded |
| `docs/concepts/surface-interface.md` | NEW pointer page |
| `docs/reference/skills/specification.md` | machine-facing nature + human-entry rule paragraph |
| `tests/contract/test_constitution_double_landing.py`, `test_fast_fail_discipline.py` | count pins (template 23 / live 24 / mandates 16; watchlist 11; version 1.21.0; enumeration 24/23; sections 41/42) |
| `tests/contract/test_surface_interface_declarations.py` | +2 docs guards (C-111, C-409) |

## 3. Tests run

- `tests/contract/test_surface_interface_contract.py`, `test_constitution_double_landing.py`, `test_fast_fail_discipline.py`, `test_instructions_section_propagation.py` — `137 passed`; the only failures are the three pre-existing `fast_fail` baseline rows.
- `tests/contract/test_surface_interface_declarations.py` — 12/12 (docs drift over 31 docs + internal presentation).
- `tests/contract/test_document_structure_gate.py`, `test_doc_consistency_checker.py` — `55 passed`.
- `scan-confirmation-gates.py --summary` — byte-equal to the recorded baseline (30 blocking / 0 violations).

## 4. Mirror / copy drift

`sync-mirrors.py --check` EXIT=0 (templates, shared, skills pairs all byte-identical);
`regen-command-copies.py --check` rc 0.

## 5. Governance flow records

- Constitution landing: this repo's own flow applied (`/speckit.constitution` procedure in an
  unattended run) — template + live + generator mandate + count guards in one change; Sync
  Impact Report names the principle.
- Instructions landing: template + live edited together; C-1 propagation green; the section is
  summary-plus-pointer.
- Authoring schema: `templates/skills-template.md` + `create-skills` (guards green).
- Docs presentation: projection lines + drift guard (green).

## 6. Substitutions

None new; references substitution 1 (`rollout-B0.md`) and 2 (`rollout-B2.md`).

## 7. Revert statement

Every edit is an additive or substituted text block in a named file (or a mirror projection
of it); `git revert` of the batch commits restores the previous bytes. No store, no migration.