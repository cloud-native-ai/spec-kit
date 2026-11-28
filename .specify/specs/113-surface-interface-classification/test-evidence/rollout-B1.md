# Rollout B1 — commands family — 2026-11-28

**Batch family**: commands · **Commits**: `1d44863b3` (markers) + the command half of `d2c53e5c3` (response blocks, guard, copies, docs)
**Batch state**: `verified`

## 1. Opening runtime inventory (family-restricted)

`surface-interface-check.py --action inventory` @ pre-change (`test-evidence/rollout-B1-inventory.txt`):
- commands: **33**, classified: **0**; the full tree held 94 surfaces (61 skills already declared).
- `check` @ open: exit 1, 33 × `missing-classification` on the command templates (the recorded B0 state).

## 2. Change list

| Path group | Change |
|------------|--------|
| `templates/commands/*.md` (33) | `classification: external` frontmatter line; `## Default Response` block (three fields) |
| `templates/commands/skills.md` | `### Run intent addressing guard` (human-chat channel, lookup consult, total four-branch decision, zero half actions) |
| `.claude/commands/`, `.github/prompts/`, `.qoder/commands/`, `.opencode/command/` (4 × 33) | regenerated via `regen-command-copies.py`; marker line carries `[classification=external]`; `.qoder` keeps its one-key description frontmatter, the other three stay frontmatter-less |
| `docs/reference/commands/*.md` (31) | one `**接口面向 (Facing)**` projection line each (humanize's line lands with B2's session-summary wording) |

## 3. Closing reading

`check`: exit 0, zero findings; `inventory`: coverage `surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0` (`test-evidence/rollout-B1-classification.txt`).

## 4. Tests run (names and results, through `scripts/bash/run-tests.sh`)

- `tests/unit/test_surface_interface_check.py` + `tests/contract/test_surface_interface_contract.py` — `26 passed`.
- `tests/contract/test_command_family.py`, `test_command_family_101.py`, `test_migration_distribution.py`, `test_flow_class_ledger.py` — `40 passed`.
- `tests/contract/test_qoder_command_frontmatter.py` — the derived token test passes; the only failure is the pre-existing `test_every_template_has_short_description` (baseline row).
- `tests/contract/test_stage_class_wiring.py` — green after the disclosed pin re-measurement (the additive surface declaration lives outside the 077 card).

## 5. Mirror / copy drift (C-607 — no NEW drift)

- `sync-mirrors.py --check` EXIT=0 (all pairs byte-identical; no `.specify/templates/commands/` mirror exists — retired).
- `regen-command-copies.py --check` rc 0; the only copy delta is the marker-line token plus the appended block both sourced from the template.

## 6. Substitutions

None in this batch beyond the two feature-wide records (substitution 1 recorded in `rollout-B0.md`; substitution 2 in `rollout-B2.md`).

## 7. Revert statement (C-609)

Each change is additive text (frontmatter line, appended block, doc line) or a generator output whose source is those templates: `git revert` of the batch commits restores the previous bytes; no data migration and no store rebuild.