# Pre-change Measurements — 140-legacy-cleanup-boundaries (implement pkg1)

## T001 — E2 baseline full-suite slot (implement-start; only `--full` in implement)

- command: `SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --full --names-out .specify/specs/140-legacy-cleanup-boundaries/baseline-failed.txt`
- started_at: `2026-12-25T11:45:13Z`; finished_at: `2026-12-25T11:48:30Z`
- exit_code: `1`
- readings: parallel pass `289 failed, 12003 passed, 4 skipped, 2883 warnings in 149.58s`; serial pass `2 failed, 16 passed, 12296 deselected, 15 warnings in 20.01s`
- combined: `passed=12019`, `failed=291`, `skipped=4`
- failed-names path: `.specify/specs/140-legacy-cleanup-boundaries/baseline-failed.txt` (`291` entries, sha256 `2c9800a1f8ae871e70b9eab8f9ebd4857f1902b8e45a8a8d3dfc6788ed63ee00`)
- full raw capture: `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/e2-baseline-run.txt`
- no second `--full` during implement; closure slot belongs to driver/integrator after review.

## T002 — implement-start pre-change measurements (read-only; 2026-12-25)

- implement-start HEAD (dynamic `git rev-parse HEAD` at execution time): `7db93c5ac47363cfe678ca68d304f549d6929c8c`
- branch: `140-legacy-cleanup-boundaries`
- base: `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`
- `git status --porcelain` dirty baseline at implement start (pre-write, before T001 evidence files): `0` lines (empty); after T001/T002 writes the package-only untracked set is `baseline-failed.txt`, `test-evidence/e2-baseline-run.txt`, `notes/`
- Python: `Python 3.11.11` (`/usr/bin/python3 --version`)
- requirements.md: `413` lines; FR definitions `24` (`grep -cE '^- \*\*FR-[0-9]{3}\*\*:'`); SC definitions `10` (`grep -cE '^- \*\*SC-[0-9]{3}\*\*:'`; naive `grep -c '^- \*\*SC-[0-9]'` = `20`, trap from 10 `SC-NNN Source` rows)
- contract clauses: `36` (`legacy-candidate-boundaries` 13 + `legacy-disposal-and-prune` 14 + `legacy-guards-and-sync` 9; `clause_extract.py` rc 0; `md-bold-closed`, contiguous C-01…C-36)
- Expected Artifact Set: `18` members (`awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' plan.md | grep -c '^| \`'` → 18)
- Fact Impact Sweep: `3` affected unique paths (`tests/contract/test_legacy_asset_cleanup_contract.py`, `tests/fixtures/ai_tools_support.py`, `docs/reference/commands/migrate.md`) / `8` affected fact classes (F-1…F-6, F-11, F-12; re-derived from `plan.md` § Fact Impact Sweep)
- anchor line numbers: `src/specify_cli/__init__.py` `6762` lines; `tests/contract/test_legacy_asset_cleanup_contract.py` `691` lines; `tests/fixtures/ai_tools_support.py` `396` lines; `docs/reference/commands/migrate.md` `98` lines
- existing `tests/contract/test_legacy_asset_cleanup_contract.py` node inventory (`10` nodes):
  - `test_four_legacy_kinds_are_enumerated_sorted_and_key_independent`
  - `test_preserved_candidates_use_closed_reasons_and_sorted_shape`
  - `test_plan_functions_are_pure_and_support_key_independence`
  - `test_cleanup_removes_four_legacy_kinds_without_deleting_dirs_or_user_files`
  - `test_cleanup_reports_preserved_candidates_and_cleans_stale_manifest_entries`
  - `test_existing_obsolete_kinds_keep_their_scope_and_semantics`
  - `test_migrate_decisions_share_init_source_without_detected_surfaces`
  - `test_migrate_dry_run_zero_write_and_apply_archive_first_with_notes`
  - `test_manifest_traversal_key_is_rejected_by_plan_and_cleanup`
  - `test_migrate_rejects_manifest_traversal_key_and_keeps_legal_archive`
- read-only `python3 .specify/scripts/python/sync-mirrors.py --check`: rc `0` (`ok shared/ == .specify/shared/ (153 files, byte-identical)`)
- read-only `python3 scripts/python/regen-command-copies.py --check`: rc `0` (`OK: all per-tool command copies match the source templates.`)
- `python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/.tmp/qs-140-valid`: rc `0`, verdict `ignored`
