# Quickstart — Surface Interface Classification（表面接口分类）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**Stage**: plan (Phase 1) · **Date**: 2026-11-28

This quickstart lists eight verification scenarios. Each command example is in one of two states, stated next to it:

- **executed** — run against the real tree during this plan; the full output is saved under `test-evidence/`.
- **disclaimed** — the artifact it exercises is an implementation output of this feature and does not exist yet. The example names the contract test that will pin it and the premises it rests on, so `/speckit.tasks` and `/speckit.implement` re-measure those premises instead of inheriting them.

All commands run from the repository root. No scenario writes repository state; teardown is therefore "none" for every scenario, and the fixtures are read-only trees under `tests/fixtures/surface-classification/`.

## S-1 — Baseline health of the existing engines (executed)

```bash
python3 scripts/python/sync-mirrors.py --check
```

Last two lines (full capture `test-evidence/plan-baseline-mirrors.txt`):

```text
ok    shared/ == .specify/shared/ (133 files, byte-identical)
EXIT=0
```

```bash
python3 scripts/python/regen-command-copies.py --check
```

```text
OK: all per-tool command copies match the source templates.
EXIT=0
```

```bash
python3 scripts/python/flow-class-check.py --action check --repo . --format text
```

```text
flow-class check: 94 unit(s) scanned, 0 finding(s) [matched=94 inventory_units=94, clean]
coverage: ledger_rows=94 matched=94 inventory_units=94 gaps=0 parse_errors=0 floor=39
EXIT=0
```

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q
```

```text
4 tests collected in 0.12s
EXIT=0
```

Premises measured here: `scripts/` and `shared/` are clean mirror pairs; all per-tool command copies match their templates; the flow-class ledger still covers 94 units; `SPECKIT_PYTHON=/usr/local/bin/python3` is a pytest-bearing interpreter in this worktree (the default ladder finds none — see `plan.md` EP-010).

## S-2 — Inventory and coverage (disclaimed)

```bash
python3 scripts/python/surface-interface-check.py --action inventory --format json --repo .
python3 scripts/python/surface-interface-check.py --action check --format text --repo .
```

Expected after B0 and the four batches: the inventory reports `mode=framework-source` with 94 surfaces (33 commands, 18 external skills, 43 internal skills) and `check` exits `0` with zero findings.

Disclaimer for these two examples: the engine is an implementation output of this feature. Premises: the three source roots exist; every command template and `SKILL.md` carries one valid marker; no new command or skill is added. Pinned by `tests/unit/test_surface_interface_check.py::test_inventory_view_fields`, `::test_check_enumerates_source_tree` and `tests/contract/test_surface_interface_contract.py::test_no_second_data_file`.

Before the command batch lands, the same `check` is predicted to exit `1` and name the 33 command templates as `missing-classification`; this is a prediction pinned by the missing-marker fixture in S-3, and the batch evidence replaces it with a post-B0 capture.

## S-3 — Red fixtures for every finding kind (disclaimed)

```bash
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/missing --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/duplicate --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/invalid --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/layer-conflict --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/command-entry --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/dangling --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/truncated --format text
python3 scripts/python/surface-interface-check.py --action check --repo tests/fixtures/surface-classification/client-disagreement --format text
```

Expected: each fixture exits `1` and names its surface and the matching finding kind — `missing-classification`, `duplicate-classification`, `invalid-classification`, `layer-conflict`, `command-entry-conflict`, `dangling-classification`, `inventory-truncated` (at exit `1`, not `2`) and `copy-disagreement` (client-install mode with two tool trees); the control fixture exits `0`.

Disclaimer: fixture paths and engine actions are implementation outputs. Premises: each fixture is a minimal tree with the same shape as the authoritative roots; the control fixture is complete; the `dangling` fixture places its marker inside a declaration root but outside the enumerated surface set (a marker under `tests/` would not be dangling — the scope excludes it). Pinned by `tests/unit/test_surface_interface_check.py::test_missing_duplicate_invalid_named`, `::test_layer_conflict_no_silent_pick`, `::test_command_entry_conflict`, `::test_dangling_marker`, `::test_exit_codes_and_truncation` and `::test_client_mode_agreement`.

## S-4 — Humanize no-arg on a populated session (disclaimed)

```text
/speckit.humanize
```

Expected: a five-section report (Conclusion / Key Changes / Evidence / Risks & Limits / Next Steps) summarizing the current session, every fact anchored in a session turn, file or command, with no executor dispatch and no file write.

Disclaimer: the session-summary branch is an implementation output. Premises: mode-routing row 5 exists for “no content, no instruction, no options”, keyed on the declared `options_present` input, and the `mode` domain admits `session-summary` (human-facing C-311; runtime owner `references/run-mode.md`); `report-shape.md` owns the five sections; the current session contains reportable work. Pinned by `tests/contract/test_humanize_session_summary.py::test_five_sections_from_session` and `::test_zero_dispatch_zero_write`.

## S-5 — Humanize no-arg on an empty session (disclaimed)

```text
/speckit.humanize
```

Expected in a fresh session: the Conclusion states explicitly that there is no reportable content, the Evidence section stays honest (no invented anchors) and nothing is written.

Disclaimer: same implementation output as S-4. Premises: a fresh session fixture with zero turns and zero artifacts; the empty-state rule is declared in the owner page. Pinned by `tests/contract/test_humanize_session_summary.py::test_empty_session_no_fabrication`.

## S-6 — Human addressing of an internal surface (disclaimed)

```text
/speckit.skills run create-plan
```

Expected: fail-closed, naming the human entry `/speckit.plan`, with no dispatch, no write and no slot acquisition. A machine invocation of `run-skills` through its programmatic contract continues to return the existing result.

Disclaimer: the run-intent guard and the `human_entry` declarations are implementation outputs. Premises: `create-plan`'s internal contract block declares `human_entry: /speckit.plan`; `lookup` returns the declared value; the carrier declares its invocation channel (`human-chat` for a run intent, `programmatic` for command/script delegation) and its decision is total over the lookup result domain (machine-facing C-407). Pinned by `tests/contract/test_surface_interface_contract.py::test_skills_run_intent_guard` and `::test_fail_closed_no_half_actions` with the internal-addressing fixture under `tests/fixtures/surface-classification/`.

## S-7 — §1.5 provenance equivalence on the current tree (executed)

This read-only comparison implements the old test (path ∧ marker `external`) and the new test (path) over the 61 skills.

```bash
python3 - <<'EOF'
import pathlib, re
rows=[]
for p in sorted(pathlib.Path('skills').glob('*/*/SKILL.md')):
    text=p.read_text(encoding='utf-8')
    m=re.search(r'^classification:\s*(\S+)\s*$', text, re.M)
    val=m.group(1) if m else None
    path_ext=p.parts[1]=='external'
    old=path_ext and val=='external'
    new=path_ext
    rows.append((str(p), val, old, new, old!=new))
div=[r for r in rows if r[4]]
print(f"skills={len(rows)} divergences={len(div)}")
print(f"old_third_party={sum(1 for r in rows if r[2])} new_third_party={sum(1 for r in rows if r[3])}")
for r in div: print("DIVERGENT", r[:4])
EOF
```

Output (full capture `test-evidence/plan-equivalence.txt`):

```text
skills=61 divergences=0
old_third_party=18 new_third_party=18
```

Premises: the skill tree is the only place the marker is read by the migrated consumer; every skill file is UTF-8 and carries its marker in the frontmatter; the measurement does not read the command tree (commands have no provenance role).

## S-8 — Declaration and documentation guards (executed gap measurement + disclaimed test)

The documentation gap this feature discloses is measurable now:

```bash
python3 - <<'EOF'
import pathlib
cmds={p.stem for p in pathlib.Path('templates/commands').glob('*.md')}
docs={p.stem for p in pathlib.Path('docs/reference/commands').glob('*.md')}
print('missing docs:', sorted(cmds-docs))
EOF
```

```text
missing docs: ['measure', 'status']
```

The declaration guard itself is an implementation output:

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q
```

Expected after the batches: green, asserting that all 51 external surfaces (33 commands + 18 external skills) declare the three response fields, all 43 internal surfaces declare the contract block with a resolvable `human_entry`, and each existing command doc's facing line equals its source marker.

Disclaimer for the test example: the test file is an implementation output. Premises: 31 existing command docs (the two missing docs are the pre-existing gap recorded in `plan.md` PA9); the docs drift guard reads the checker inventory. Pinned by the test file itself (it is the guard).