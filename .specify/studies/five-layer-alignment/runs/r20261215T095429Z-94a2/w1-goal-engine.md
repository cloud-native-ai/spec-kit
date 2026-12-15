# W1 Goal-Engine Batch Report — D4-F011, D4-F012, D4-F013

- Batch: `w1-goal-engine` (lane: `/speckit.goal`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`)
- Findings: **D4-F011** (P2, validate resolves anchors only), **D4-F012** (P2, binding cannot read Goal layer), **D4-F013** (P2, global `--json` position-dependent)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: goal-engine owner-flow executor (subagent, depth 1, single bounded unit); this seat dispatched nothing.

## Status: completed

## Per-finding resolution

### D4-F011 — Goal-layer schema validation path

- Changed `scripts/python/goal-utils.py` (+ mirror `.specify/scripts/python/goal-utils.py`):
  - Added `validate_action_goal(path, repo_root=None)` — validates one action-level Goal against the Goal schema using the existing owners/constants, no second schema: reuses `parse_action_goal` for the anchor-pointer-key and lifecycle-status guard; checks `created`/`updated`, required sections `## Guidance` / `## Completion Conditions` / `## History`, non-empty Guidance, at least one Completion Condition (engine's explicit `None provided.` marker accepted, mirroring `validate_goal`), and `read_binding` + `_validate_binding_values` for the binding record.
  - Added `_is_goal_layer_definition(repo_root, path)` and `_resolve_validate_target(repo_root, target, scope)`; `_resolve(..., layer="anchor")` now takes an optional layer (default `anchor` keeps anchor resolution byte-equivalent).
  - Main `validate` branch routes to `validate_action_goal` when the resolved scope is `goals` (`validate <slug> --scope goals`) or when the target addresses `<repo>/.specify/goals/<slug>/goal.md` (path form, even without `--scope`); otherwise it calls `validate_goal` unchanged.
- Verification (canonical + mirror):
  - `python3 .specify/scripts/python/goal-utils.py validate 088-speckit-visualization --scope goals --json` → exit **0**; `{"valid": true, "problems": [], "path": ".../.specify/goals/088-speckit-visualization/goal.md"}`.
  - `python3 .specify/scripts/python/goal-utils.py validate .specify/goals/088-speckit-visualization/goal.md --json` → exit **0**; same valid Goal payload with path `.specify/goals/088-speckit-visualization/goal.md`.
  - All three stored goals (`088-speckit-visualization`, `091-auto-git-closeout`, `draw-diagram-interactive`) validate `--scope goals` exit **0** (read loop: `validate=0 binding=0` for each).
  - Anchor validate unchanged: `python3 .specify/scripts/python/goal-utils.py validate draw-two-layer-structure --json` → exit **0**, `valid: true`, path `.specify/anchoring/draw-two-layer-structure/anchor.md`.
- Tests added (`tests/contract/test_goal_definition.py`):
  - `test_cli_validate_accepts_goal_layer_by_scope_and_by_path` — pins `--scope goals`, path form, and anchor unchanged.
  - `test_cli_validate_reports_goal_schema_problems` — pins exit 4 with problems for missing `## Guidance` and missing binding.

### D4-F012 — `binding` reads a Goal-layer binding record on `--scope goals`

- Changed `scripts/python/goal-utils.py` (+ mirror):
  - `_path_for_kind(repo_root, kind, slug, layer=None)` — `kind == "goal"` now resolves `definition_path(repo_root, slug, layer or "anchor")`; default (no layer) stays anchor, `kind == "teams"` unchanged.
  - `binding_payload(repo_root, kind, slug, layer=None)` passes the layer through and reports `"archive_layer": layer or kind` (anchor call remains `"goal"`, team remains `"teams"`, Goal-layer read is `"goals"`).
  - Main `binding` branch selects `layer="goals"` only when `args.kind == "goal"` and `scope_obj.scope == "goals"`; `bind` (write) behavior and anchor/team calls are untouched.
- Verification:
  - `python3 .specify/scripts/python/goal-utils.py binding goal 088-speckit-visualization --scope goals --json` → exit **0**; `{kind: goal, slug: 088-speckit-visualization, owner: human, owner_id: human, origin: 088-speckit-visualization, path: .specify/goals/088-speckit-visualization/goal.md, archive_layer: goals, lifecycle: active}`.
  - All three stored goals `binding goal <slug> --scope goals --json` exit **0**.
  - Anchor/team unchanged: `binding goal draw-two-layer-structure --json` → exit **0**, path `.specify/anchoring/draw-two-layer-structure/anchor.md`, `archive_layer: "goal"`; existing team binding assertions pass in the contract batch.
- Test added (`tests/contract/test_binding_model.py`):
  - `test_binding_reads_the_goal_layer_with_scope_goals` — pins exit 0 + `.specify/goals/beta/goal.md` + owner/lifecycle, anchor/team behavior unchanged, and that no-scope `kind goal` still addresses the anchor layer (exit 3 naming the anchor path).

### D4-F013 — position-independent common options (`--json`, `--repo-root`, `--scope`, `--spec-dir`)

- Changed `scripts/python/goal-utils.py` (+ mirror):
  - Replaced the single shared parent with `_shared_options(parser, suppress=...)`: top-level `common` carries normal defaults; every subparser's parent `sub_common` carries `argparse.SUPPRESS` defaults, so a pre-action value is no longer clobbered by a subparser default while a post-action value still wins as usual. All 26 subparser declarations now use `parents=[sub_common]`; top parser keeps `common`.
  - `_sig_guard(argv, declared=[...])` and its declared-option list are unchanged.
  - Updated two existing pin tests whose recorded expectation was the repaired defect (disclosed under In-Passing Disclosures): `tests/contract/test_run_checks.py::test_c11_json_is_accepted_on_either_side_of_the_action_and_goes_through__emit` now asserts both orders emit the same JSON; `tests/contract/test_script_interface_contract.py::test_t084_an_option_before_the_subcommand_is_never_silently_ignored` now asserts `goal-utils.py` carries the position-independent shape (and no longer the old defect literal).
- Verification:
  - `python3 .specify/scripts/python/goal-utils.py --json goal-list` and `python3 .specify/scripts/python/goal-utils.py goal-list --json` → both exit **0**, identical JSON (`goals` array with the same 3 rows).
  - Script-interface surface intact: `--version` → exit **0** (`goal-utils.py 0.0.22`); `--help` → exit **0**; undeclared option at both positions `--bogus goal-list` / `goal-list --bogus` → exit **2** each.
- Tests added (`tests/contract/test_goal_definition.py`):
  - `test_common_flags_are_position_independent` — pins 4 flag orderings (`--json` before/after, `--repo-root` before/after) producing identical JSON.
  - `test_undeclared_option_is_still_exit_2_at_both_positions` — pins the script-interface guard at both positions.

## Red → green evidence

- Pre-change CLI reproduction (live tree, `.specify/scripts/python/goal-utils.py`): `validate 088-speckit-visualization --scope goals --json` → exit **4** naming `.specify/anchoring/088-speckit-visualization/anchor.md`; `validate .specify/goals/088-speckit-visualization/goal.md --scope goals --json` → exit **4** demanding `## Objective` / `## Success Criteria`; `binding goal 088-speckit-visualization --scope goals --json` → exit **3** naming the anchor definition; `--json goal-list` → plain text (done=3/4/1 lines), `goal-list --json` → JSON.
- RED (new tests before engine edits): `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_goal_definition.py tests/contract/test_binding_model.py -q -k "goal_layer or position_independent or undeclared_option or schema_problems"` → **exit 1**, `4 failed, 1 passed` (the undeclared-option guard already passed).
- GREEN (same command after engine edits): → **exit 0**, `5 passed`.

## Test commands and exits

- New/changed contract tests (RED→GREEN above): `5 passed`, exit **0** after fix.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_goal_definition.py tests/contract/test_binding_model.py tests/contract/test_goal_command_surface.py tests/contract/test_scope_resolution.py tests/contract/test_temp_goal_contract.py tests/contract/test_command_family.py tests/contract/test_parallel_lines.py -q` → **81 passed, 1 failed**, exit **1**; the single failure is the listed pre-existing baseline `test_binding_model.py::test_the_three_management_skills_cite_owners_and_restate_no_arguments` (not fixed).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_run_checks.py tests/contract/test_goal_targets_engine.py tests/contract/test_goal_targets_check.py tests/unit/test_goal_utils.py tests/unit/test_goal_scope_engine.py -q` → **188 passed, 1 failed**, exit **1**; sole failure is the listed pre-existing baseline `test_run_checks.py::test_c1_the_action_exists_and_the_roster_grew_by_exactly_one` (not fixed). C-11 passes with the updated pin.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_script_interface_contract.py -q -k "t084 or t082"` → **3 passed**, exit **0**; script-interface guard and T084 pins pass.
- Broader related batch: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_criterion_subject.py tests/contract/test_archive_migration.py tests/contract/test_goal_store_write_boundary.py tests/contract/test_no_spec_local_writes.py tests/contract/test_goal_writeset.py tests/contract/test_goal_migration.py tests/contract/test_anchor_command_surface.py tests/contract/test_goal_command_template.py tests/contract/test_binding_rename.py -q` → **85 passed, 1 skipped, 4 failed**, exit **1**: 1 listed baseline (`test_criterion_subject::test_c19_the_gate_budget_survives_the_new_section`) + 3 out-of-scope pre-existing failures disclosed in Anomaly lines below.
- Mirror sync: `python3 scripts/python/sync-mirrors.py --write --only scripts/python/goal-utils.py` → exit **0** (1 file synced); `python3 scripts/python/sync-mirrors.py --check --only scripts/python/goal-utils.py` → exit **0** (`ok scripts/ == .specify/scripts/ (1 files, byte-identical)`).

## Changed paths

- `scripts/python/goal-utils.py` (canonical engine)
- `.specify/scripts/python/goal-utils.py` (synced mirror via `sync-mirrors.py --write --only`)
- `tests/contract/test_goal_definition.py` (D4-F011 + D4-F013 contract tests)
- `tests/contract/test_binding_model.py` (D4-F012 contract test)
- `tests/contract/test_run_checks.py` (C-11 pin updated to the repaired position-independent behavior)
- `tests/contract/test_script_interface_contract.py` (T084 source-shape pin updated to the repaired behavior)
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w1-goal-engine.md` (this report)

## In-passing disclosures

- `tests/contract/test_run_checks.py` C-11 and `tests/contract/test_script_interface_contract.py` T084 previously pinned the measured `--json`-before-action defect; D4-F013 explicitly retires that behavior, so both pins were updated to pin the repaired behavior (single reading consistent with the finding and with `docs/reference/commands/goal.md:65`, which already documents both orders as accepted). This is a correction, local and reversible, within this batch's test surface.

## Residual / blockers

- No residual or blocker for D4-F011, D4-F012 or D4-F013; all three acceptance measures pass.
- Out-of-scope pre-existing test failures observed in the broader batch (files untouched by this batch, git-status clean, mtimes predate this run) are listed as ANOMALY lines below; not fixed per batch hard rules.
- The listed known pre-existing baseline failures remain untouched (only the ones hit by the batches run are recorded above).

## Anomaly lines

ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_goal_store_write_boundary.py::test_the_only_definition_writers_are_the_engine_and_the_derived_writer` and `::test_engine_is_the_only_file_naming_a_definition_file_target` fail because `scripts/python/decision-batch.py` + mirror are flagged as an unexpected definition writer; mtime 2026-11-27, not modified by this batch, left untouched.
ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_goal_migration.py::TestLiveSurfacesAreMigrated::test_no_live_face_file_retains_the_old_path` lists 8 offenders under `.specify/specs/094-goal-team-parallel/test-evidence/*.out` and `.specify/state/raw-*.jsonl` (mtimes 2026-11-20…25); none is a file changed by this batch, left untouched.

ALIGNMENT-REMEDIATION-DONE
