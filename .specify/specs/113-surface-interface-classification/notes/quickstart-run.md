# Quickstart run — 2026-11-28

All eight scenarios from `quickstart.md` executed as written, in order, from the repository
root. The four `executed` inspections were re-run against the landed tree; the four
`disclaimed` scenarios now run against the landed artifacts (their pinned tests are the
machine-executable face of each prompt-level step). Teardown is "none" for every scenario:
no scenario writes repository state, and the fixtures are read-only trees.

## S-1 — Baseline health of the existing engines (executed) — re-run

```bash
python3 .specify/scripts/python/sync-mirrors.py --check
```
```text
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (440 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (137 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)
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
Teardown: none.

## S-2 — Inventory and coverage (disclaimed → landed)

```bash
python3 scripts/python/surface-interface-check.py --action inventory --format json --repo .
python3 scripts/python/surface-interface-check.py --action check --format text --repo .
```
```text
mode=framework-source surfaces=94 commands=33 skills=61
result: findings=0 red_kind=none
EXIT=0
```
The inventory reports 94 surfaces (33 commands, 18 external skills, 43 internal skills);
`check` exits 0 with zero findings. Pins: `test_inventory_view_fields`,
`test_check_enumerates_source_tree`, `test_no_second_data_file` — all PASS.
Teardown: none.

## S-3 — Red fixtures for every finding kind (disclaimed → landed)

```text
missing:              rc=1  finding: missing-classification | /speckit.alpha | templates/commands/alpha.md
duplicate:            rc=1  finding: duplicate-classification | /speckit.alpha | templates/commands/alpha.md
invalid:              rc=1  finding: invalid-classification | /speckit.alpha | templates/commands/alpha.md
layer-conflict:       rc=1  finding: layer-conflict | skill:beta | skills/external/beta/SKILL.md
command-entry:        rc=1  finding: command-entry-conflict | /speckit.alpha | templates/commands/alpha.md
dangling:             rc=1  finding: dangling-classification | skills/external/beta/references/old-surface.md
truncated:            rc=1  finding: inventory-truncated | templates/commands | templates/commands
client-disagreement:  rc=1  finding: copy-disagreement | /speckit.plan | .claude/commands/speckit.plan.md
control:              rc=0
```
Each fixture exits 1 and names its surface and the matching finding kind; `truncated` is exit 1
(not 2); the control fixture exits 0. Pins: `test_missing_duplicate_invalid_named`,
`test_layer_conflict_no_silent_pick`, `test_command_entry_conflict`, `test_dangling_marker`,
`test_exit_codes_and_truncation`, `test_client_mode_agreement` — all PASS.
Teardown: none.

## S-4 — Humanize no-arg on a populated session (disclaimed → landed)

```
/speckit.humanize
```
The landed branch declares the behavior; the fixture executor asserts it mechanically:
```text
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_humanize_session_summary.py -q -k "five_sections or empty_session or unattended or zero_dispatch"
4 passed
```
- five sections in the fixed order; every fact line carries a resolvable anchor
  (`(turn N)` / `(path: …)` / `(command: …)`);
- zero executor dispatch, zero file writes, `dispatches: 0`;
- `references/run-mode.md` § Mode Routing row 5 (no content, no instruction, no options) and
  § Session Summary carry the rules.
Teardown: none (the branch writes nothing).

## S-5 — Humanize no-arg on an empty session (disclaimed → landed)

```
/speckit.humanize
```
The empty fixture asserts: Conclusion states 「没有可汇总的内容」, Evidence is `none`, no anchor
is invented (`test_empty_session_no_fabrication` PASS). Teardown: none.

## S-6 — Human addressing of an internal surface (disclaimed → landed)

```
/speckit.skills run create-plan
```
```text
lookup skill:create-plan → classification=internal, human_entry=/speckit.plan (exit 0)
guard: human-chat channel declared; fail-closed names /speckit.plan; zero dispatch/write/slot
programmatic channel: run-skills' contract and resolution order unchanged
```
Pins: `test_skills_run_intent_guard`, `test_fail_closed_no_half_actions` — PASS.
Teardown: none.

## S-7 — §1.5 provenance equivalence on the current tree (executed) — re-run

```text
skills=61 divergences=0
old_third_party=18 new_third_party=18
```
Pins: `test_zero_divergence_on_current_tree`, `test_1_5_path_only`,
`test_emit_rule_without_marker_limb` — PASS. Teardown: none.

## S-8 — Declaration and documentation guards (executed gap + disclaimed test → landed)

```text
missing docs: ['measure', 'status']
```
The gap is the disclosed pre-existing one (plan PA9) and is not repaired by this feature.
```text
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q
12 passed
```
51 external response blocks, 43 internal contract blocks with resolvable `human_entry`, and
31/31 command docs projecting their source marker. Teardown: none.