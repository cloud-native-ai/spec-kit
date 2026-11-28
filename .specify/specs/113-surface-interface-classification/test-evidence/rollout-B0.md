# Rollout B0 — foundation batch — 2026-11-28

**Batch**: B0 (foundation) · **Family**: owner page, marker schema, checker, generator projection, §1.5 migration
**Branch**: `113-surface-interface-classification` · **Artifact commit**: `099062cd7` (base `9aff7a563`)
**Batch state**: `verified` (foundation clauses C-101…C-110, C-201…C-210 green; C-501…C-508 green)

## 1. Opening runtime inventory (family-restricted, taken from the current tree)

`python3 scripts/python/surface-interface-check.py --action inventory --format json --repo .`

- mode `framework-source`; roots `templates/commands`, `skills/external`, `skills/internal`
- coverage: **94 surfaces** = 33 commands + 61 skills (18 external + 43 internal)
- classification at batch open: **61 declared** (18 external + 43 internal) + **33 expected
  missing** (the command templates, closed by B1); gaps = 33
- `check` at batch open: exit 1, `red_kind=missing-classification`, 33 named findings — the
  expected pre-B1 state (capture: `test-evidence/foundational-green.txt` § 2)

## 2. Change list (every file created or edited by B0)

| Path | Change |
|------|--------|
| `shared/definitions/surface-interface-definitions.md` | NEW owner page (principle, closed vocabulary + once-only equivalence, criterion, tree modes, human response contract, programmatic contract, rename/dangling, batches + completion criterion, docs projection form, boundaries) |
| `shared/definitions/script-interface-definitions.md` | §1.5 third-party test → distribution-layer path alone; `## Declared Exceptions` recompute list drops the marker limb; owner charter gains the marker key/grammar item pointing at the owner page for meaning |
| `scripts/python/surface-interface-check.py` | NEW read-only stdlib checker: `--action check/inventory/lookup`, `--repo`, `--format`, shared `guard_argv`, eight closed finding kinds, exits 0/1/2 |
| `scripts/python/script-interface-check.py` | `_skill_declares_external()` + marker constants removed; local `EXCEPTION_LIMBS` → three limbs; recompute + `--emit-rule` follow |
| `scripts/python/script_interface_cli.py` | shared `EXCEPTION_LIMBS` → three limbs |
| `src/specify_cli/__init__.py` | `generate_commands()` reads the template frontmatter `classification:` and appends `[classification=<value>]` to every copy's AUTO-GENERATED marker line; omitted when the key is absent |
| `tests/unit/test_surface_interface_check.py` | NEW: 15 red-first checker tests (C-201…C-210, C-103…C-109, C-508) |
| `tests/contract/test_surface_interface_contract.py` | NEW: 11 contract guards (C-101/102/107/108/110/112/210/501/504/507 + FR-014 template guards) |
| `tests/contract/test_marker_migration_equivalence.py` | NEW: C-505 zero-divergence measurement over all 61 skills |
| `tests/contract/test_script_interface_contract.py` | classification-limb pin → distribution-path-only recompute; four-limb tuple pin → three limbs; new `test_1_5_path_only` (C-502) and `test_emit_rule_without_marker_limb` (C-503) |
| `tests/contract/test_qoder_command_frontmatter.py` | derived token assertion (vacuous until B1; real once templates carry markers) |
| `tests/fixtures/surface-classification/**` | NEW per-feature fixture tree: 12 case directories (control + one reverse sample per finding kind + client mode + humanize + internal addressing) |
| `.specify/shared/definitions/` mirrors (2 files incl. the new owner page), `.specify/scripts/python/` mirrors (3 files) | mirrored by `sync-mirrors.py --write` |

## 3. Marker-migration substitution record (FR-012 substitution 1 / C-506)

| Field | Value |
|-------|-------|
| Old behaviour | §1.5's third-party test = `path under skills/external/<name>/` **AND** `SKILL.md` declares `classification: external`; the `## Declared Exceptions` recompute carried a `skill-declares-external` limb; `--emit-rule` published four limbs |
| New behaviour | the distribution-layer path alone decides provenance; the marker carries only the surface's facing (owner: `shared/definitions/surface-interface-definitions.md`); the recompute and `--emit-rule` carry three limbs |
| Why | the marker's single meaning is facing (requirements FR-002 + clarify ruling 2026-11-28); provenance MUST NOT be inferred from facing |
| Tests updated | `tests/contract/test_script_interface_contract.py` — limb pin rewritten to distribution-path-only, tuple pin 4→3, `test_1_5_path_only`, `test_emit_rule_without_marker_limb` |
| Zero-regression measurement | read-only comparison over all 61 skills: old verdict (path ∧ marker) vs new verdict (path) → `skills=61 divergences=0`, `old_third_party=18 new_third_party=18` (`test_marker_migration_equivalence.py`; capture in `notes/red-first-evidence.md` RF-03) |
| Machine contract change | only `exception_limbs` 4→3 (see §4); flags, exit codes and payload keys are otherwise unchanged |
| Downstream re-initialization path (C-508) | a client installation receives the new semantics only by re-initializing through `specify init`; a client command copy without a `classification` token is a `missing-classification` finding until the regenerated copies carry it (pinned by `test_client_missing_token_is_finding`) |
| Approval carrier | this feature's run authorization (unattended dispatch), recorded per FR-012 and `feature-ref.md` § 6 |

## 4. Machine-contract diff (C-605)

| Surface | Before (HEAD `9aff7a563`) | After (`099062cd7`) | Delta |
|---------|--------------------------|--------------------|-------|
| `script-interface-check.py --emit-rule` → `rule.exception_limbs` | `["path-exists","under-external-skill","skill-declares-external","four-columns-present"]` | `["path-exists","under-external-skill","four-columns-present"]` | **only** the retired limb (recorded substitution 1) |
| `script-interface-check.py` flags/exits/payload keys | — | — | unchanged |
| `script-interface-cli` `EXCEPTION_LIMBS` | four limbs | three limbs | same recorded substitution |
| `generate_commands()` output when a template has no `classification` key | marker line as today | byte-identical (token omitted) | none |

No other machine-contract difference exists in this batch.

## 5. Tests run (C-606 — through `scripts/bash/run-tests.sh` only)

| Command | Result |
|---------|--------|
| `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_surface_interface_check.py tests/contract/test_surface_interface_contract.py -q` | `24 passed, 2 failed` — the 2 failures are the RF-04 authoring-schema slots (`T006 → T022`), red by design until US1/T019 |
| `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_script_interface_contract.py tests/contract/test_marker_migration_equivalence.py -q` | `94 passed, 1 failed, 1 skipped` — the failure is `test_c26_generator_skill_carries_the_mandate_entry`, a **pre-existing** baseline failure (see §7) |

Green names this batch claims: `test_cli_surface_and_guard`, `test_check_enumerates_source_tree`,
`test_missing_duplicate_invalid_named`, `test_command_entry_conflict`,
`test_layer_conflict_no_silent_pick`, `test_mode_detection_and_truncation`,
`test_dangling_marker`, `test_exit_codes_and_truncation`, `test_inventory_view_fields`,
`test_lookup_returns_human_entry`, `test_read_only_and_help`, `test_client_mode_agreement`,
`test_text_json_parity`, `test_client_missing_token_is_finding`, `test_finding_kinds_closed`,
`test_vocabulary_closed_and_equivalence_once`, `test_marker_carrier_split`,
`test_no_second_data_file`, `test_declared_not_inferred`, `test_axes_and_network_boundaries`,
`test_marker_single_meaning`, `test_no_second_attribute_or_file`, `test_engine_literals_pinned`,
`test_copy_projection_inherits`, `test_1_5_path_only`, `test_emit_rule_without_marker_limb`,
`test_c30_a_row_recomputes_on_the_distribution_path_alone`,
`test_c30_the_recomputation_limbs_are_published_by_the_rule`,
`test_zero_divergence_on_current_tree`, plus the unchanged pins of `test_script_interface_contract.py`.

Red-first evidence for this batch: `notes/red-first-evidence.md` slots RF-01, RF-02, RF-03
(each carries the command, the real red output and the exit status; RF-03's red was captured
against the pre-change consumer in a HEAD worktree).

## 6. Mirror and copy status (C-607 — no NEW drift)

- `sync-mirrors.py --check`: rc 0, all six pairs byte-identical (`shared/` now 134 files = 133 + the new owner page; `scripts/` now 137 files = 136 + the new engine).
- `regen-command-copies.py --check`: rc 0; templates carry no markers yet, so every copy is unchanged.
- Both engine copies answer `--help` / `--version` (source and `.specify/` mirror).

## 7. Baseline note (pre-existing failures, never folded into this batch)

The implementation baseline (HEAD worktree `9aff7a563`, targeted set) carries **10 pre-existing
failures**, recorded verbatim in `test-evidence/regression.txt`:
`test_qoder_command_frontmatter.py::test_every_template_has_short_description`,
`test_humanize_command_surface.py::{test_c06_registry_rows_resolve,test_wc13_stage_class_pin_remeasured,test_wc07_skill_body_budget,test_wc10_feature_062_status_held,test_wc11_feature_row_name_description}`,
`test_fast_fail_discipline.py::{test_x22_cross_discipline_change_recorded,test_i10_channel_two_factory_presets_byte_equal,test_g9_total_equals_frozen_baseline}`,
`test_script_interface_contract.py::test_c26_generator_skill_carries_the_mandate_entry`.
B0 introduces **no new failing name** and fixes none of them (they are outside this feature's scope).

## 8. Rollback statement (C-609)

Every B0 edit is a plain source edit whose reverse is a `git revert` of `099062cd7`: the owner
page and the checker are additive new files; the definitions-page edit, the two engine edits and
the generator edit are text substitutions. No data migration, no rebuilt store, no second branch.

## 9. Pointer

Pre-change readings for this batch: `notes/pre-change-measurements.md` (P1…P19, base
`ff5b2cc2c`). Pre-change gate baseline: `test-evidence/scan-confirmation-gates-baseline.txt`
(`blocking confirmation gates: 30`, `violations: 0`).