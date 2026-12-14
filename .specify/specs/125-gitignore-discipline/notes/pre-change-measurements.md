# Pre-change measurements — 125-gitignore-discipline (T001)

**Date**: 2026-12-14
**Stage**: implement / pkg1 / Setup (T001)
**Tree**: HEAD 64960108e (worktree `125-gitignore-discipline`, pre-edit)
**Premise-drift reading**: captured referent SHA `64960108e` vs task-row premise SHA
`9f1e77d8a` (tasks.md Basis: plan commit) — delta = analyze repair commits `763cdc3f9` /
`7b9d62e72` + analyze records `6a0c789f5` + checkpoint `64960108e`; all counts re-derived
below match the task-row premises unchanged.

Failure-name baseline path, the `--names-out` capture flag and the name-level `comm -13`
comparison form are owned by `.specify/skills/internal/implement-feature/SKILL.md`
§ Test runs (pointer, not restated).

## 1. Constitution principle counts

```text
$ grep -cE '^### [IVXL]+\. ' .specify/constitution.md
25
$ grep -cE '^### [IVXL]+\. ' templates/constitution-template.md
24
```

## 2. Instructions top-level section counts

```text
$ grep -c '^## ' .specify/instructions.md
43
$ grep -c '^## ' templates/instructions-template.md
42
```

## 3. Pinned literals in the four affected test files

```text
$ grep -n 'TEMPLATE_COUNT = \|LIVE_COUNT = \|COMMAND_COUNT = ' tests/contract/test_constitution_double_landing.py
77:TEMPLATE_COUNT = 24     # stale-pin update (2026-12-10, Feature 123): 23 -> 24 (Principle XXV Commission Fidelity)
86:LIVE_COUNT = 25         # stale-pin update (2026-12-10, Feature 123): 24 -> 25 (Principle XXV Commission Fidelity)
94:COMMAND_COUNT = 17      # stale-pin update (2026-12-10, Feature 123): 16 -> 17 (Principle XXV Commission Fidelity)

$ grep -n 'len(entries) == 11\|1\.22\.0\|TPL_EXPECTED = 42\|LIVE_EXPECTED = 43\|len(rows) == 25\|len(before) == 24' tests/contract/test_fast_fail_discipline.py
785:    TPL_EXPECTED = 42  # 2026-12-04 pinning methodology: +1 ambient section
786:    LIVE_EXPECTED = 43  # the reconcile carries that same section into the live file
1117:    assert m.group(1) == "1.22.0", f"C-5: live version is {m.group(1)}; expected 1.22.0"
1307:    assert len(entries) == 11, f"C-15: the watchlist holds {len(entries)} entries; expected 11"
1357:    assert len(rows) == 25, f"C-18: the enumeration yields {len(rows)} gate rows; expected 25"
1367:    assert len(before) == 24, f"C-18: without this principle the enumeration yields {len(before)}; expected 24  # stale-pin (2026-12-10, Feature 123: 23 -> 24)"

$ grep -n 'tpl.group(1) == "42"\|live.group(1) == "43"\|TPL_EXPECTED = 42\|LIVE_EXPECTED = 43' tests/contract/test_pinning_distribution.py
194:    assert tpl.group(1) == "42", f"TPL_EXPECTED is {tpl.group(1)}, expected 42"
195:    assert live.group(1) == "43", f"LIVE_EXPECTED is {live.group(1)}, expected 43"
534:    reverted = source.replace("TPL_EXPECTED = 42", "TPL_EXPECTED = 41").replace(
535:        "LIVE_EXPECTED = 43", "LIVE_EXPECTED = 42")

$ grep -n 'len(names) == 14' tests/contract/test_script_interface_contract.py
367:    assert len(names) == 14, (

$ grep -n 'DOUBLE_LANDING_WATCHLIST' -A 12 tests/contract/test_constitution_double_landing.py | head -16
51:DOUBLE_LANDING_WATCHLIST = (
52-    "User-Facing Comprehension (No Jargon, With Context)",
53-    "One Source of Truth (Authority & Reference Discipline)",
54-    "Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest)",
55-    "Directory Governance (Named, Documented, Ignored When Temporary)",
56-    "Grounded Naming",
57-    "Self-Explanatory Structure (不言自明)",
58-    "Efficient Test Execution (Concurrent by Default)",
59-    "Script Interface Contract (Declared, Zero-Side-Effect)",  # 089 T017: 7 -> 8
60-    "Re-Anchoring (不忘初心 · 温故而知新)",  # 090: 8 -> 9
61-    "AI-Generated Code Review Policy",  # 2026-11-12: 9 -> 10
62-    "Surface Interface Classification (表面接口分类)",  # Feature 113: 10 -> 11
63-)
```

## 4. Mirror baseline

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (139 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (139 files, byte-identical)
# rc 0
```

## 5. Installed/template gitignore identity

```text
$ cmp .specify/.gitignore templates/gitignore-specify-template
# (no output; rc 0 — byte-identical, 34 lines)
```
