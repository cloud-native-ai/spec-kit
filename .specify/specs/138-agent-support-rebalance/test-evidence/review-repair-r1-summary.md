# review-repair-r1 summary — 138-agent-support-rebalance

**Date**: 2026-12-24
**Scope**: review round 1 code segment — 1 BLOCKING + 2 IMPORTANT repaired; 1 SUGGESTION left untouched; process findings untouched.
**Evidence**: `test-evidence/review-repair-r1-suite.txt`

## Fixes

### 1. BLOCKING — manifest-driven legacy path traversal (`src/specify_cli/__init__.py`)
- Added single validation pair: `_manifest_key_rejection_reason` (rejects non-string, empty, NUL, backslash separator variants, absolute/drive paths, empty/`.` segments, any `..` segment) and `_workspace_target_rejection` / `_workspace_confined_target` (also resolves the parent and requires it inside the workspace root).
- `_is_legacy_rendered_agent_path` now refuses unsafe keys before the prefix match; `_enumerate_legacy_asset_decisions` joins the manifest key only through `_workspace_confined_target` (unsafe key is never a removal/preservation candidate); `_prune_stale_legacy_render_manifest` drops unsafe/stale entries; `cleanup_obsolete_framework_assets` re-validates every decision path before unlink/rmtree and reports rejected entries non-blockingly; `_migrate_obsolete_decisions`/`_migrate_obsolete_items` filter non-confined decision paths; `_rejected_legacy_manifest_entries` feeds deterministic `refuse` items (`invalid-manifest-path` reason) into the migrate plan/receipt; `_migrate_archive_target` rejects unsafe keys/run ids and verifies the resolved destination stays strictly inside `.specify/archive/migrate/<run_id>`; `_migrate_archive_object` re-validates the source stays inside the workspace; `_migrate_execute_item` converts a rejected archive path into a named failed item (`execution failed: ...`) instead of an uncaught error.
- Legal manifest keys keep their cleanup/migrate behaviour (same-source decisions, archive-first apply).
- Tests: `tests/contract/test_legacy_asset_cleanup_contract.py::test_manifest_traversal_key_is_rejected_by_plan_and_cleanup`, `::test_migrate_rejects_manifest_traversal_key_and_keeps_legal_archive`; `tests/unit/test_migrate_planner.py::test_archive_target_rejects_unsafe_paths_and_keeps_legal_shape`.

### 2. IMPORTANT — DSH description selection order (`src/specify_cli/__init__.py`)
- `frontmatter_description = _frontmatter_scalar(fm, "short-description") or _frontmatter_scalar(fm, "description")`; raises only when both are absent (FR-008 / SC-004 / CL-01).
- Test: `tests/contract/test_deepseek_harness_contract.py::test_dsh_short_description_only_template_renders` (existing missing-both rejection test retained).

### 3. IMPORTANT — surface-interface-check DSH bundle enumeration + marker location (`scripts/python/surface-interface-check.py`)
- Added `TOOL_BUNDLE_DIRS = ((".dsh/skills", "SKILL.md"),)` and enumerates `speckit-*/SKILL.md` bundles as `/speckit.<stem>` command copies with `.dsh/skills` in the client-install roots.
- `_marker_window` locates the generated marker after a leading YAML frontmatter block (DSH marker sits on line 6 after the three required fields), preserving the first-five-lines window for flat copies; no classification frontmatter is written into DSH `SKILL.md` (FR-008).
- Mirror synced by `scripts/python/sync-mirrors.py --write` (`.specify/scripts/python/surface-interface-check.py`).
- Tests: `tests/contract/test_surface_interface_contract.py::test_client_mode_enumerates_dsh_bundles_and_marker_after_frontmatter`, `::test_dsh_bundle_copy_disagreement_and_missing_token_are_detected`.

## Verification readings
- Targeted suite (12 modules, `--workers 4`): 153 collected, 152 passed, 1 failed — `tests/contract/test_surface_interface_declarations.py::test_docs_projection_drift`, already present in `baseline-failed.txt` line 186; `comm -13` new failures = 0.
- `sync-mirrors.py --check` rc 0; `regen-command-copies.py --check` rc 0.
- Untouched: requirements.md, tasks.md, plan.md, review.md, code-review.md, journal.md, lifecycle carriers (remain `Implemented`), main repo / other lines; no `.bak`/`.orig`.
