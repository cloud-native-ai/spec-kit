# W1 Archive-Merge Batch Report — D3-F011

- Batch: `w1-archive-merge` (lane `/speckit.sanitize`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`)
- Finding: **D3-F011** (P0, specs, blind guard / archive split)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Adjudication executed (recorded 2026-12-15): canonical spec archive root = `.specify/archive/specs/`; merge `.specify/archive/spec/*` into it archive-not-delete with a receipt; update `framework-map` + `sanitize-utils` to `archive/specs`; fix the blind guard so a singular `archive/spec` can never hide.

## Status: completed

## Per-finding resolution (D3-F011)

### 1. Archive-root merge (archive-not-delete, history preserved)
- Moved all 8 spec directories from `.specify/archive/spec/` into `.specify/archive/specs/` with `git mv` (66 files, 66 staged renames; no name collisions, no content changes).
  - `002-mcp-tool-call`, `004-speckit-tools-command`, `005-tool-skill-ids`, `011-ai-tools-support`, `014-agent-framework-refactor`, `015-role-based-agents`, `019-tier2-hermes-iflow`, `026-agent-team-management`.
- Removed the empty `.specify/archive/spec/` directory; it no longer exists (`.specify/archive/specs/` now holds 19 spec directories + `CONSOLIDATION-LEDGER.md` + the new receipt).
- Added dated receipt `.specify/archive/specs/MERGE-RECEIPT-2026-12-15.md` (new file; source -> destination table, date, reason, before/after counts, rollback note). Existing dated `CONSOLIDATION-LEDGER.md` rows untouched.
- Verification:
  - `test ! -e .specify/archive/spec` → exit 0 ("absent").
  - `find .specify/archive/specs -mindepth 1 -maxdepth 1 -type d | wc -l` → `19`.
  - `git status --short -- .specify/archive` → 66 `R ` rename entries + `?? .specify/archive/specs/MERGE-RECEIPT-2026-12-15.md`; no `M` entries under `.specify/archive`.

### 2. Live declarations point at the canonical root (+ mirrors)
- `shared/definitions/framework-map.md:34` — "Spec archive" row path `.specify/archive/spec/` → `.specify/archive/specs/`.
- `scripts/python/sanitize-utils.py:98` — `MATERIAL_ROOTS` entry `("archive-spec", ".specify/archive/spec")` → `("archive-spec", ".specify/archive/specs")`.
- Mirrors synced from canonical sources and verified byte-identical:
  - `python3 scripts/python/sync-mirrors.py --write --only shared/definitions/framework-map.md --only scripts/python/sanitize-utils.py` → exit 0 (2 files synced).
  - `python3 scripts/python/sync-mirrors.py --check --only shared/definitions/framework-map.md --only scripts/python/sanitize-utils.py` → exit 0 (`ok ... (1 files, byte-identical)` ×2).
  - `.specify/shared/definitions/framework-map.md:34` and `.specify/scripts/python/sanitize-utils.py:98` both read `.specify/archive/specs`.
- Grep for remaining old-root references in live-definition trees (`shared/ skills/ templates/ agents/ scripts/ src/ docs/ tests/`, excluding `archive/specs`, `docs/reference/history/`, `docs/notes/`): **0 matches** (exit 1 = no matches).
- Remaining old-root mentions are dated records only and were left untouched: `.specify/specs/045-sanitize-command/{plan,verification,review,data-model}.md`, `.specify/specs/097-speckit-migrate-command/research.md`, `.specify/specs/100-seal-slice-archive/{plan,research}.md`, `.specify/specs/101-anchor-goal-realignment/test-evidence/protected-paths-entry.txt`, `.specify/session/spec-audit-2026-08-15.md`, `docs/reference/history/01-agent-system-evolution.md`, `docs/notes/dot-specify-mechanism-reconciliation.md`, plus `.specify/studies/**` and `.specify/teams/.work/**` work areas.

### 3. Blind guard fixed (singular archive root can no longer hide)
- `tests/contract/test_seal_boundaries.py:607-641`:
  - Extracted `_spec_tree_dirs(root)` which collects **both** `spec` and `specs` directory names (still excluding `.git`, `.specify/.tmp`, `tests/`).
  - `test_there_is_one_live_spec_tree_and_one_archive` now asserts the scan equals `[".specify/archive/specs", ".specify/specs"]`, so a singular `.specify/archive/spec` (or any third spec tree) fails.
  - Added mutation-drill test `test_a_singular_archive_spec_root_is_caught(tmp_path)`: clean fixture passes; adding `.specify/archive/spec` makes the scan return the 3-tree list, failing the guard's expected pair.
- In-passing correction (disclosed): `tests/contract/test_seal_boundaries.py:151` `DETAIL_ONLY_ROWS` `{"002","004","005","010","011","014","015","019","026"}` → `{"010"}`. After the adjudicated merge the 8 moved specs are archived trees (no longer "registry rows without a spec tree"); computed audit diff after the move: `archived` exact = 17 dirs + 2 slice dirs, `unregistered_archived == ["054","066"]` (unchanged), `detail_only == ["010"]`, `orphan_slices == []`. Single reading consistent with the merge, local/reversible, inside the allowed guard file.
- Red→green evidence (mutation drill, inline Python on a temp fixture under `.specify/.tmp/w1-archive`):
  - RED — old `rglob("specs")` scan on fixture with `.specify/specs`, `.specify/archive/specs`, `.specify/archive/spec`: `['.specify/archive/specs', '.specify/specs']` (`old_misses_singular: True`).
  - GREEN — new `spec`+`specs` scan on same fixture: `['.specify/archive/spec', '.specify/archive/specs', '.specify/specs']` (`new_catches_singular: True`).
  - Focused guard run: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_seal_boundaries.py -q -k "one_live_spec_tree or singular_archive_spec"` → **exit 0, 2 passed**.

### 4. Live references to the old root fixed
- `docs/reference/teams/overview.md:71,79` — link text/targets `.specify/archive/spec/026-agent-team-management/data-model.md` → `.specify/archive/specs/026-agent-team-management/data-model.md`.
- `tests/contract/test_spec_feature_binding_integrity.py:6` docstring and `:28` `ARCHIVE_DIR` → `.specify/archive/specs`.
- `tests/unit/test_sanitize_checks_refs.py:123,130` — frozen-history fixture path `.specify/archive/spec/002-old` → `.specify/archive/specs/002-old`, assertion key `archive/specs`; added `test_archive_spec_material_root_is_canonical_specs` (`:133-136`) pinning `MATERIAL_ROOTS["archive-spec"] == ".specify/archive/specs"` and `is_material_target` for a path under it.
- Focused sanitize run: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_sanitize_checks_refs.py -q -k "archive_spec_material_root or frozen_history"` → **exit 0, 2 passed**.
- Adjacent framework-map guard: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_framework_map_archive_row.py -q` → **exit 0, 1 passed**.

## Targeted test readings (canonical runner)

- Pre-change baseline — `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_seal_boundaries.py tests/contract/test_spec_feature_binding_integrity.py tests/unit/test_sanitize_checks_refs.py -q` → **exit 1**, `3 failed, 29 passed`. Pre-existing failures (unrelated to D3-F011):
  1. `test_seal_boundaries.py::test_the_directory_registry_difference_is_fully_classified` — `unregistered_live ['067','104','121'] != ['067','075','080']` (registry/pin drift).
  2. `test_seal_boundaries.py::test_registries_and_ledgers_are_single_files` — extra `features.md` copies from `.venv/lib/python3.11/site-packages/specify_cli/memory/features.md` and `seed/features.md` (environment/checkout artifact).
  3. `test_seal_boundaries.py::test_the_audit_report_is_complete_and_optionally_recorded` — `KeyError: '104'` downstream of failure 1.
- Post-change — same command → **exit 1**, `3 failed, 31 passed`. Same 3 failure names and same assertion readings as baseline; the two added tests pass (`29 → 31` passed).
- Post-move guard passes on the live tree: `test_there_is_one_live_spec_tree_and_one_archive` + `test_a_singular_archive_spec_root_is_caught` → exit 0, 2 passed (above).
- Focused sanitize root tests → exit 0, 2 passed; framework-map row contract → exit 0, 1 passed (above).

## Residual / blockers

- **Residual R-1 (out of scope, disclosed)** — `tests/integration/test_101_protected_paths.py::test_every_baseline_protected_path_is_unchanged_and_present`:
  - Baseline (pre-change): exit 1, `1 failed, 2 passed` — 2 pre-existing changed paths (`.specify/specs/043-init-commit-stamp/contracts/source-stamp-resolution.contract.md`, `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt`).
  - Post-move: exit 1, `1 failed, 2 passed` — now reports `deleted` 66 baseline rows (all under the old `.specify/archive/spec/**` paths; `changed` still 2). These 66 paths are the files moved by this batch.
  - Cause: the T002 protected-path baseline (`.specify/specs/101-anchor-goal-realignment/test-evidence/protected-paths-entry.txt`, 4550 rows) pins the pre-merge archive paths. That file is dated test-evidence explicitly left untouched by this batch's scope, and `tests/integration/test_101_protected_paths.py` is outside this batch's allowed edit files.
  - Owner / reopening condition: owner of the 101 protected-path baseline guard (feature 101 / `SDD feature` lane) to re-pin or exempt the adjudicated archive-root merge; reopen when the T002 baseline or guard is updated to recognize the canonical `.specify/archive/specs/` root. Not blocking D3-F011 acceptance (acceptance scope explicitly excludes dated test-evidence).

## Anomaly line

ANOMALY: `tests/integration/test_101_protected_paths.py::test_every_baseline_protected_path_is_unchanged_and_present` (already failing pre-change on 2 changed paths) now also sees 66 deleted baseline paths because its dated T002 `protected-paths-entry.txt` pins the pre-merge `.specify/archive/spec/**` paths; the entry is dated test-evidence and the test is outside this batch's allowed edit scope, so it was left untouched and recorded as Residual R-1 with owner/reopening condition.

ALIGNMENT-REMEDIATION-DONE
